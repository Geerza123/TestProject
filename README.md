Overview
Build a Document Insights API — a backend service that accepts document text, processes it
asynchronously (simulated AI summarization), and returns structured summaries. Multiple users share the
service, and processing capacity is limited.
No actual AI/LLM integration is required. The focus is on API design, data modeling, async processing,
caching, and production readiness.

Required Stack
Python 3.11+ • FastAPI • MongoDB • Redis • Docker Compose

API Specification
1. Submit a Document
POST /documents
Accepts a JSON payload with user_id, title, and content. Validates input, stores the document in
MongoDB with status queued, and enqueues it for background processing. Returns the document_id
and status.
2. Poll for Status
GET /documents/{document_id}
Returns the current processing status (queued → processing → completed | failed) and, if
completed, the summary result.
3. List User Documents
GET /users/{user_id}/documents
Returns a paginated list of documents for the given user. Supports page, page_size, and optional
status filter query parameters.

Core Requirements
Async Processing
A background worker picks up queued documents, marks them processing, simulates work by waiting

10–30 seconds, then writes a mock summary and marks the document completed. Approximately 10% of
jobs should randomly fail to test error handling.
Per-User Rate Limiting
Each user can have at most 3 documents in queued or processing state simultaneously. If the limit is
exceeded, the API must reject the request with HTTP 429. Use Redis for tracking active job counts.
Content-Based Caching
If a user submits a document with identical content (determined by hash), return the previously computed
summary immediately instead of re-processing. Use Redis as the cache layer with an appropriate TTL.

Deliverables
A GitHub repository (public or private) containing all source code.
A docker-compose.yml that spins up the API, MongoDB, and Redis with a single command.
A README.md explaining your design decisions, assumptions, and anything you would do differently
with more time.
A reasonable set of tests (unit and/or integration) that demonstrate core functionality works.

Evaluation Criteria
The functional requirements are intentionally straightforward. What we are really evaluating is how you
build it. Specifically:
Dimension What We Look For
API Design

Correct HTTP status codes (201, 404, 429), Pydantic models for validation, clean router
structure, dependency injection.

Data Modeling

Thoughtful MongoDB schema — appropriate indexes (e.g. user_id + status), content
hash storage, ObjectId handling.

Redis Usage

Appropriate use for two distinct concerns (rate-limit tracking vs. content cache). TTLs,
graceful degradation if Redis is unavailable.

Async /
Concurrency

Worker implementation approach and rationale. Handling of race conditions (e.g. two
workers picking up the same job).

Production
Readiness

Structured logging, error handling, environment-based config, health-check endpoint,
separation of concerns.

Communication

Quality of the README — documented decisions, trade-offs, edge cases, and what
you’d improve with more time.

Bonus Points (not required)
A GET /health endpoint that checks
MongoDB and Redis connectivity.
Retry mechanism for failed jobs (with
backoff).
Handling concurrent duplicate
submissions for the same content hash.
Integration tests using pytest +
httpx.AsyncClient.
A .env.example file with documented config
variables.

Common Pitfalls
No input validation beyond Pydantic defaults.
No indexes on MongoDB collections.
Hardcoded connection strings instead of
environment variables.
Background worker silently swallows
exceptions.
Missing docker-compose; requires manual
local installs.
except Exception: pass anywhere in the
codebase.

Guidelines
Time: Please spend no more than 3–5 hours. We value thoughtful choices over exhaustive coverage.
If you run out of time, document what you would have done next in your README.