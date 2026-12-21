# readme-forgestack

## What It Is

ForgeStack is Tania's DevSecOps playground: the same small web app built two ways and shipped through two pipelines, to prove that security tooling in CI/CD actually stops a bad deploy rather than just producing output nobody reads. Its tagline is "Same app, two assembly lines. One ships bugs to production. The other catches them before they leave the factory." Tania built it on her own, and the code is public at github.com/Pinkish-Warrior/forgestack.

## The Two Apps

Both apps are small Python Flask note-taking services backed by SQLite. vulnerable-app has four security flaws planted on purpose, and secure-app has the same features with all four fixed.

SQL injection: vulnerable-app builds its note-search query from f-strings, so a UNION-based payload leaks other users' rows, including password hashes. secure-app uses parameterised queries.

Hardcoded secret: vulnerable-app has its Flask SECRET_KEY written into the code. secure-app reads it from the environment.

Vulnerable dependency: vulnerable-app pins Werkzeug 3.0.1, which is affected by CVE-2024-34069. secure-app pins the patched 3.0.3.

Container hardening: vulnerable-app uses the python:latest base image and runs as root. secure-app pins an exact base image (python:3.12.6-slim-bookworm) and drops to a non-root user.

## The Two Pipelines

Both pipelines are real GitHub Actions workflows. The insecure pipeline just builds and deploys.

The secure pipeline builds the container image and pushes it to GitHub Container Registry, then runs five scans in parallel: Semgrep and CodeQL for code (SAST), Gitleaks for committed secrets, and Trivy twice, once for dependencies and once for the container image. The scan results are turned into a Markdown findings report on every pull request. If the scans pass, the image is signed with Cosign using keyless signing, and a separate gate job verifies that signature, checking that it was produced by this repository's own secure-pipeline workflow, before the deploy job is allowed to run. The deploy job then runs the verified image by its digest and smoke-tests it inside CI; nothing is deployed to a public server, and vulnerable-app must never be deployed publicly.

All ten checks are required status checks on the main branch, so a pull request with a failing scan cannot be merged.

## The Proof

The SQL injection exploit is a real script (security/exploits/sqli_exploit.py) that runs against both apps: vulnerable-app leaks password hashes and secure-app returns nothing. "make demo" builds both apps, runs the exploit and tears everything down, and the README includes a recorded demo and redacted real terminal sessions.

To prove the gate blocks something real, Tania opened pull request #5, which reintroduced vulnerable-app's exact SQL injection into secure-app. The pipeline blocked it and the pull request was closed unmerged.

## Lessons Learned

That test exposed a real gap. The overall gate blocked PR #5, but the Semgrep job itself reported 0 findings. Its custom rule matched only one exact code shape, a single f-string passed to execute, and both apps build the query from two adjacent f-strings, which Python joins at parse time. Tania rewrote the rule in Semgrep's taint mode, which follows the untrusted value through string concatenation, and verified it against the real files in both apps rather than synthetic snippets. Her conclusion: a required scan can pass clean and still be wrong, and a green job is not the same as a working gate.

Her lessons-learned document also records other real problems she debugged, such as required checks only counting from a pull request's own event, squash merges breaking git ancestry for the next pull request, and Trivy action tags needing a v prefix.

## Summary

ForgeStack shows Tania wiring real security tooling (Semgrep, CodeQL, Gitleaks, Trivy and Cosign) into a CI/CD gate that blocks a bad deploy, proving it against a real exploit, and being honest about where the tooling fell short and how she fixed it.
