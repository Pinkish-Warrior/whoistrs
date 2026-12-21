import hmac
import os
import sys
import traceback

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, field_validator

from rag import RAGResponse, query

app = FastAPI(title="whoistrs")

if not os.getenv("PROXY_SECRET"):
    print(
        "WARNING: PROXY_SECRET is not set, so /query accepts requests that bypass the "
        "Worker's email gate and rate limit.",
        file=sys.stderr,
        flush=True,
    )


def require_proxy_secret(x_proxy_secret: str = Header(default="")) -> None:
    """Only accept /query calls that came through the Cloudflare Worker.

    The Worker holds the email gate and rate limit, so a request that reaches the
    backend directly would skip both and spend Claude API credit. When PROXY_SECRET
    is set, the Worker must send it in X-Proxy-Secret. When it isn't set, the check
    is off, so the backend and Worker can be deployed in either order.
    """
    expected = os.getenv("PROXY_SECRET", "")
    if expected and not hmac.compare_digest(x_proxy_secret.encode(), expected.encode()):
        raise HTTPException(status_code=403, detail="Forbidden.")


ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


class QueryRequest(BaseModel):
    question: str

    @field_validator("question")
    @classmethod
    def question_must_not_be_empty(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("question must not be empty")
        if len(v) > 500:
            raise ValueError("question must be 500 characters or fewer")
        return v


class QueryResponse(BaseModel):
    answer: str
    sources: list[str]


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse, dependencies=[Depends(require_proxy_secret)])
def handle_query(body: QueryRequest) -> QueryResponse:
    try:
        result: RAGResponse = query(body.question)
    except Exception as e:
        print(f"QUERY ERROR: {e}", file=sys.stderr, flush=True)
        traceback.print_exc(file=sys.stderr)
        raise HTTPException(status_code=500, detail="Query failed. Please try again.") from e

    return QueryResponse(answer=result.answer, sources=result.sources)
