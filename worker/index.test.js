import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import worker from "./index.js";

const WORKER = "https://whoistrs-worker.example.workers.dev";
const BACKEND_URL = "https://backend.example.com";

// In-memory stand-in for the WHOISTRS_KV namespace. Honours expirationTtl so
// session expiry and the rate-limit window can be tested with fake timers.
function fakeKV() {
  const store = new Map();
  return {
    store,
    async get(key) {
      const entry = store.get(key);
      if (!entry) return null;
      if (entry.expiresAt !== null && Date.now() >= entry.expiresAt) {
        store.delete(key);
        return null;
      }
      return entry.value;
    },
    async put(key, value, options = {}) {
      const ttl = options.expirationTtl;
      store.set(key, {
        value,
        expiresAt: ttl ? Date.now() + ttl * 1000 : null,
      });
    },
  };
}

function post(path, body, headers = {}) {
  return new Request(`${WORKER}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...headers },
    body: typeof body === "string" ? body : JSON.stringify(body),
  });
}

async function signIn(env, email = "recruiter@acme.co.uk") {
  const res = await worker.fetch(post("/auth", { email }), env);
  return (await res.json()).token;
}

function ask(token, question = "What has Tania built?", ip = "203.0.113.7") {
  return post(
    "/query",
    { question },
    { "X-Session-Token": token, "CF-Connecting-IP": ip },
  );
}

let env;
let backend;

beforeEach(() => {
  env = { WHOISTRS_KV: fakeKV(), BACKEND_URL };
  backend = vi.fn(async () =>
    Response.json({ answer: "Tania built ForgeStack.", sources: ["cv.md"] }),
  );
  vi.stubGlobal("fetch", backend);
});

afterEach(() => {
  vi.unstubAllGlobals();
  vi.useRealTimers();
});

describe("POST /auth (work-email gate)", () => {
  it("issues a session token for a work email and stores it for 24 hours", async () => {
    const res = await worker.fetch(post("/auth", { email: " Recruiter@Acme.co.uk " }), env);

    expect(res.status).toBe(200);
    const { token } = await res.json();
    expect(token).toMatch(/^[0-9a-f-]{36}$/);

    const stored = env.WHOISTRS_KV.store.get(`session:${token}`);
    expect(JSON.parse(stored.value)).toMatchObject({
      email: "recruiter@acme.co.uk",
      domain: "acme.co.uk",
    });
    expect(stored.expiresAt - Date.now()).toBeGreaterThan(86_390_000);
  });

  it.each(["someone@gmail.com", "someone@outlook.com", "someone@icloud.com", "SOMEONE@GMAIL.COM"])(
    "rejects personal email %s",
    async (email) => {
      const res = await worker.fetch(post("/auth", { email }), env);

      expect(res.status).toBe(400);
      expect((await res.json()).error).toMatch(/work email/);
      expect(env.WHOISTRS_KV.store.size).toBe(0);
    },
  );

  it.each(["", "not-an-email", "@acme.com", "someone@localhost", 42])(
    "rejects malformed email %j",
    async (email) => {
      const res = await worker.fetch(post("/auth", { email }), env);

      expect(res.status).toBe(400);
      expect((await res.json()).error).toBe("Invalid email address.");
      expect(env.WHOISTRS_KV.store.size).toBe(0);
    },
  );

  it("rejects a body that isn't JSON", async () => {
    const res = await worker.fetch(post("/auth", "email=someone@acme.com"), env);

    expect(res.status).toBe(400);
    expect((await res.json()).error).toBe("Invalid JSON body.");
  });
});

describe("POST /query (session required)", () => {
  it("rejects a request with no session token and never calls the backend", async () => {
    const res = await worker.fetch(post("/query", { question: "Hi" }), env);

    expect(res.status).toBe(401);
    expect(backend).not.toHaveBeenCalled();
  });

  it("rejects a made-up session token", async () => {
    const res = await worker.fetch(ask("00000000-0000-4000-8000-000000000000"), env);

    expect(res.status).toBe(401);
    expect((await res.json()).error).toMatch(/Session expired or invalid/);
    expect(backend).not.toHaveBeenCalled();
  });

  it("rejects a session after its 24 hours are up", async () => {
    vi.useFakeTimers();
    const token = await signIn(env);

    vi.advanceTimersByTime(24 * 60 * 60 * 1000);
    const res = await worker.fetch(ask(token), env);

    expect(res.status).toBe(401);
    expect(backend).not.toHaveBeenCalled();
  });

  it("forwards only the trimmed question to the backend for a valid session", async () => {
    const token = await signIn(env);

    const res = await worker.fetch(ask(token, "  What has Tania built?  "), env);

    expect(res.status).toBe(200);
    expect(await res.json()).toEqual({
      answer: "Tania built ForgeStack.",
      sources: ["cv.md"],
    });
    expect(backend).toHaveBeenCalledWith(`${BACKEND_URL}/query`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: "What has Tania built?" }),
    });
  });

  it.each([
    ["empty", "   "],
    ["over 500 characters", "x".repeat(501)],
  ])("rejects an %s question without calling the backend", async (_label, question) => {
    const token = await signIn(env);

    const res = await worker.fetch(ask(token, question), env);

    expect(res.status).toBe(400);
    expect(backend).not.toHaveBeenCalled();
  });

  it("sends the shared proxy secret to the backend when one is configured", async () => {
    env.PROXY_SECRET = "s3cret-shared-with-the-backend";
    const token = await signIn(env);

    await worker.fetch(ask(token), env);

    const [, init] = backend.mock.calls[0];
    expect(init.headers["X-Proxy-Secret"]).toBe("s3cret-shared-with-the-backend");
  });

  it("returns 502 when the backend is unreachable", async () => {
    const token = await signIn(env);
    backend.mockRejectedValueOnce(new TypeError("fetch failed"));

    const res = await worker.fetch(ask(token), env);

    expect(res.status).toBe(502);
  });
});

describe("rate limiting", () => {
  it("allows 15 questions per IP per hour, then answers 429 without calling the backend", async () => {
    const token = await signIn(env);

    for (let i = 0; i < 15; i++) {
      const res = await worker.fetch(ask(token), env);
      expect(res.status).toBe(200);
    }
    const blocked = await worker.fetch(ask(token), env);

    expect(blocked.status).toBe(429);
    expect(backend).toHaveBeenCalledTimes(15);
  });

  it("counts each IP separately", async () => {
    const token = await signIn(env);
    for (let i = 0; i < 15; i++) await worker.fetch(ask(token, "Hi", "203.0.113.7"), env);

    const otherIp = await worker.fetch(ask(token, "Hi", "198.51.100.23"), env);

    expect(otherIp.status).toBe(200);
  });

  it("lets the same IP ask again once the hour has passed", async () => {
    vi.useFakeTimers();
    const token = await signIn(env);
    for (let i = 0; i < 15; i++) await worker.fetch(ask(token), env);
    expect((await worker.fetch(ask(token), env)).status).toBe(429);

    vi.advanceTimersByTime(60 * 60 * 1000);
    const res = await worker.fetch(ask(token), env);

    expect(res.status).toBe(200);
  });
});

describe("routing and CORS", () => {
  it("answers a CORS preflight and allows the session header", async () => {
    const res = await worker.fetch(new Request(`${WORKER}/query`, { method: "OPTIONS" }), env);

    expect(res.status).toBe(204);
    expect(res.headers.get("Access-Control-Allow-Headers")).toContain("X-Session-Token");
  });

  it("returns 404 for unknown routes", async () => {
    const res = await worker.fetch(new Request(`${WORKER}/admin`), env);

    expect(res.status).toBe(404);
  });
});
