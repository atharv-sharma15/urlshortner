Docker has been installed as the first step
# Step 0: Machine Setup & Core Tools

## Virtual Environment (`venv`)
- **What it is:** An isolated folder containing a project's own Python interpreter and packages.
- **Why use it:** Prevents dependency/version conflicts between projects (e.g., Project A needs v1, Project B needs v2) and keeps the global Python installation clean.
- **Key commands:** `python3 -m venv venv`, `source venv/bin/activate`, `deactivate`.
- **Note:** Never commit `venv/` to Git (add it to `.gitignore`).

## Git vs. GitHub
- **Git:** A local version control tool installed on your machine that tracks file changes, commits, and history.
- **GitHub:** A cloud platform that hosts Git repositories online for backup, sharing, and team collaboration (PRs, issues).

## Docker
- **What it is:** A tool that runs software inside isolated, self-contained boxes called **containers** (app + exact dependencies + config).
- **Why we use it:** Lets us run services like **PostgreSQL** and **Redis** with one command, no messy local installation, no version conflicts, and identical behavior across every machine ("works everywhere").
- **Key terms:**
  - **Image:** Blueprint/template (e.g., `postgres`, `redis`, `hello-world`).
  - **Container:** A live running instance of an image.
  - **Docker Hub:** Public registry where Docker downloads images.
- **`venv` vs. Docker:** `venv` isolates **Python packages**; Docker isolates **entire software systems/services** and their OS environment.


# Step 1: How HTTP & the Web Work

## What Happens When You Type a URL and Press Enter (6 Steps)
1. **Parse the URL:** Split into protocol (`https`), domain (`example.com`), port (`443` for HTTPS, `80` for HTTP), and path (`/`).
2. **DNS Lookup:** Translate the domain name into a numeric IP address.
3. **TCP + TLS Handshake:** Open a reliable TCP connection to the IP:port, then run TLS (for HTTPS) to verify the server and encrypt traffic.
4. **Send HTTP Request:** Client sends method, path, protocol (`GET / HTTP/2`), headers (`Host`, `User-Agent`, etc.), and an optional body.
5. **Server Processes & Responds:** Server handles the request and returns a status line (`HTTP/2 200`), response headers, and a response body.
6. **Render:** Browser parses the HTML, fetches linked CSS/JS/images, and draws the page.

## HTTP Structure & `curl`
- **Headers:** Metadata on the "outside of the envelope" (`Host`, `Content-Type`, `Content-Length`, `Authorization`).
- **Body:** The actual payload inside (HTML, JSON, form data).
- **Useful `curl` flags:** `-i` (show response headers), `-v` (verbose: DNS/TCP/TLS + request `>` & response `<`), `-X POST` (set method), `-d 'key=val'` (send request body).

## Key HTTP Status Codes
- **`200` OK:** Request succeeded.
- **`201` Created:** New resource created (e.g., new short URL).
- **`301` Moved Permanently:** Permanent redirect — browsers cache it (fast, skips server on repeat visits).
- **`302` Found:** Temporary redirect — browsers re-check the server every time (useful for counting clicks).
- **`400` Bad Request:** Malformed request syntax.
- **`401` Unauthorized (Unauthenticated):** Missing/invalid login credentials ("Who are you?").
- **`403` Forbidden:** Logged in, but lacking permission ("I know who you are, not allowed").
- **`404` Not Found:** Resource doesn't exist at that path.
- **`422` Unprocessable Entity:** Valid syntax, but data failed validation (e.g., invalid URL format).
- **`429` Too Many Requests:** Rate limit exceeded.
- **`500` Internal Server Error:** Unhandled server crash/bug.

## Two Kinds of Failures
- **`404 Not Found` (Application error):** Connected fine; server is running and replied that the path doesn't exist.
- **`Connection refused` (Network error):** Nothing is listening on that IP/port (e.g., `localhost:9999`), so no HTTP response is ever sent.

## Core Interview Concepts
- **`GET` vs. `POST`:** `GET` reads data (params in URL, no body, safe & cacheable); `POST` creates/submits data (payload in body, modifies server state).
- **Idempotency:** Repeating the exact same request 1 time vs. N times leaves the server in the **same final state**. `GET`, `PUT`, and `DELETE` are idempotent; `POST` is **not** (retrying `POST` creates duplicate records).
- **`401` vs. `403`:** `401` = authentication failed (no valid identity); `403` = authorization failed (valid identity, no permission).
- **Port:** A number (`0–65535`) identifying a specific service/program on a machine (IP = building address, port = apartment number). Common ports: `80` HTTP, `443` HTTPS, `8000` FastAPI, `5432` Postgres, `6379` Redis.


# Step 1: How HTTP & the Web Work

## What Happens When You Type a URL and Press Enter (6 Steps)
1. **Parse the URL:** Split into protocol (`https`), domain (`example.com`), port (`443` for HTTPS, `80` for HTTP), and path (`/`).
2. **DNS Lookup:** Translate the domain name into a numeric IP address.
3. **TCP + TLS Handshake:** Open a reliable TCP connection to the IP:port, then run TLS (for HTTPS) to verify the server and encrypt traffic.
4. **Send HTTP Request:** Client sends method, path, protocol (`GET / HTTP/2`), headers (`Host`, `User-Agent`, etc.), and an optional body.
5. **Server Processes & Responds:** Server handles the request and returns a status line (`HTTP/2 200`), response headers, and a response body.
6. **Render:** Browser parses the HTML, fetches linked CSS/JS/images, and draws the page.

## HTTP Structure & `curl`
- **Headers:** Metadata on the "outside of the envelope" (`Host`, `Content-Type`, `Content-Length`, `Authorization`).
- **Body:** The actual payload inside (HTML, JSON, form data).
- **Useful `curl` flags:** `-i` (show response headers), `-v` (verbose: DNS/TCP/TLS + request `>` & response `<`), `-X POST` (set method), `-d 'key=val'` (send request body).

## Key HTTP Status Codes
- **`200` OK:** Request succeeded.
- **`201` Created:** New resource created (e.g., new short URL).
- **`301` Moved Permanently:** Permanent redirect — browsers cache it (fast, skips server on repeat visits).
- **`302` Found:** Temporary redirect — browsers re-check the server every time (useful for counting clicks).
- **`400` Bad Request:** Malformed request syntax.
- **`401` Unauthorized (Unauthenticated):** Missing/invalid login credentials ("Who are you?").
- **`403` Forbidden:** Logged in, but lacking permission ("I know who you are, not allowed").
- **`404` Not Found:** Resource doesn't exist at that path.
- **`422` Unprocessable Entity:** Valid syntax, but data failed validation (e.g., invalid URL format).
- **`429` Too Many Requests:** Rate limit exceeded.
- **`500` Internal Server Error:** Unhandled server crash/bug.

## Two Kinds of Failures
- **`404 Not Found` (Application error):** Connected fine; server is running and replied that the path doesn't exist.
- **`Connection refused` (Network error):** Nothing is listening on that IP/port (e.g., `localhost:9999`), so no HTTP response is ever sent.

## Core Interview Concepts
- **`GET` vs. `POST`:** `GET` reads data (params in URL, no body, safe & cacheable); `POST` creates/submits data (payload in body, modifies server state).
- **Idempotency:** Repeating the exact same request 1 time vs. N times leaves the server in the **same final state**. `GET`, `PUT`, and `DELETE` are idempotent; `POST` is **not** (retrying `POST` creates duplicate records).
- **`401` vs. `403`:** `401` = authentication failed (no valid identity); `403` = authorization failed (valid identity, no permission).
- **Port:** A number (`0–65535`) identifying a specific service/program on a machine (IP = building address, port = apartment number). Common ports: `80` HTTP, `443` HTTPS, `8000` FastAPI, `5432` Postgres, `6379` Redis.


# Step 2: Your First API (FastAPI + Uvicorn)

## Web Server vs. Web Framework
- **Web Server (`uvicorn`):** Listens on a port (e.g., `127.0.0.1:8000`), receives raw HTTP bytes over the network, passes requests to your Python app, and sends HTTP responses back.
- **Web Framework (`FastAPI`):** Lets you write normal Python functions and map them to HTTP routes, handles request/response validation, JSON conversion, and auto-generates interactive docs at `/docs`.
- **ASGI:** The standard interface that lets the server (Uvicorn) talk to the Python framework (FastAPI).

## Key Mechanics
- **Routing decorator (`@app.get('/health')`):** Registers a row in the app's routing table mapping `GET /health` to the `health()` function.
- **`uvicorn main:app --reload`:**
  - `main:app` = Python module `main.py`, FastAPI object `app`.
  - `--reload` = watches files and auto-restarts on edits (**development only**).
- **`requirements.txt`:** Generated via `pip freeze > requirements.txt` (inside activated `venv`) so anyone can recreate the exact same dependencies.

## Failure Modes Observed
- **`Address already in use` (`Errno 48`):** Only one process can bind to a given port at a time.
- **`404 Not Found`:** Requested path isn't registered in the routing table (e.g., `/` or `/nothing`).
- **`500 Internal Server Error`:** Unhandled Python exception inside an endpoint (e.g., `ZeroDivisionError` from `1/0`); server stays alive and logs the full traceback in the terminal.


# Step 3: Create & Redirect (In-Memory)

## Core Concepts
- **Short code generation:** 6 random characters from 62 symbols (`a-z`, `A-Z`, `0-9` = `62^6 ≈ 56.8 billion` combinations) using `secrets.choice` (cryptographically secure).
- **Collision handling:** Two random codes could theoretically match, so we loop (`while code in links`) until we get an unused code.
- **Route ordering matters:** `@app.get('/health')` must be declared **before** `@app.get('/{code}')`, otherwise the catch-all `/{code}` would swallow `/health`.
- **Pydantic validation:** Defining `url: HttpUrl` on `LinkIn(BaseModel)` automatically validates incoming JSON and returns `422 Unprocessable Entity` on invalid/missing input.
- **Redirects:** `RedirectResponse(url, status_code=302)` sends HTTP `302` with a `Location` header; the browser automatically follows it.
- **Why in-memory isn't enough:** A Python `dict` (`links = {}`) is wiped whenever the server restarts (and can't be shared across multiple server instances) — that's why we need a database.

## Interview Q&A
- **`301` vs. `302` (and why it matters for analytics):**
  - **`301` (Moved Permanently):** Browsers **cache** the redirect. Future visits go straight to the destination without hitting your server — lower server load, but **you lose click counts/analytics** and can't easily change the target URL later.
  - **`302` (Found / Temporary):** Browsers ask your server on **every click**, so you can accurately log click analytics and update/disable links anytime.
- **Short code generation strategies (trade-offs):**
  - **Random + collision check:** Unpredictable (users can't guess/enumerate other links or total link count), simple to start; requires checking uniqueness (DB unique constraint/retry), and collision probability rises as the keyspace fills.
  - **Base62 of an auto-increment DB ID:** Guaranteed zero collisions and very short codes early on; **predictable/enumerable** (anyone can scrape `/1`, `/2`, `/3` and see your business volume), and harder to coordinate across multiple sharded databases.
- **Why `random` is unsafe for security (vs. `secrets`):**
  - Python's `random` uses a deterministic pseudo-random generator (Mersenne Twister) seeded predictably — an attacker observing outputs can predict future (or past) values.
  - `secrets` uses the OS's cryptographically secure random generator (CSPRNG), making generated tokens/codes practically impossible to predict.


# Step 4: PostgreSQL in Docker & SQL Basics

## Docker Compose & Volumes
- **`docker-compose.yml`:** Declaratively defines multi-container services (image, env vars, ports, volumes) so you can start everything with `docker compose up -d` and stop with `docker compose down`.
- **Docker Volume (`pgdata:/var/lib/postgresql/data`):** Stores database files **outside** the container's disposable filesystem so data survives container restarts (`docker compose down` → `up -d`). *(Note: `docker compose down -v` would delete the volume too.)*
- **Useful commands:**
  - `docker compose up -d` (start in background), `docker compose ps` (check status), `docker compose down` (stop & remove containers, keep volumes)
  - `docker compose exec db psql -U app -d shortener` (open SQL shell inside container)
  - Inside `psql`: `\dt` (list tables), `\d <table>` (describe columns/constraints), `\q` (quit)

## Relational Database Constraints (Why They Matter)
Database constraints enforce data integrity **at the database level**, even if application code has a bug:
- **Primary Key (`PRIMARY KEY`):** Uniquely identifies every row in a table (cannot be `NULL` or duplicated; e.g., `id SERIAL PRIMARY KEY`).
- **Foreign Key (`REFERENCES`):** Links a column to a primary key in another table, guaranteeing referential integrity (e.g., rejects `user_id = 999` if user `999` doesn't exist).
- **Unique Constraint (`UNIQUE`):** Forbids duplicate values in a column (e.g., two links cannot share the same `code`).
- **`NOT NULL`:** Forbids missing/null values in a column (e.g., `email TEXT UNIQUE NOT NULL`).

## SQL Queries & Interview Q&A
- **Primary Key vs. Foreign Key:** A **primary key** uniquely identifies a row *within its own table*; a **foreign key** references a primary key *in another table* to enforce a valid relationship between them.
- **What is a `JOIN`?** Combines rows from two or more tables based on a related column (e.g., `practice_users u JOIN practice_links l ON l.user_id = u.id` returns each user's email alongside their short codes).
- **What is `GROUP BY` + `COUNT(*)`?** Groups rows sharing a column value (e.g., `user_id`) and computes an aggregate per group (how many links each user created).
- **Why use a Docker volume?** Containers are ephemeral—without a volume, recreating the container wipes all Postgres data.


# Step 5: PostgreSQL + SQLAlchemy + Layered Architecture

## Layered Architecture (Separation of Concerns)
- **`app/config.py`:** Environment configuration (`DATABASE_URL`, `BASE_URL`) via `os.getenv`.
- **`app/db.py`:** SQLAlchemy `engine` (connection pool), `SessionLocal` factory, `Base` metadata registry, and `get_db()` generator for dependency injection.
- **`app/models.py`:** SQLAlchemy ORM classes (`User`, `Link`) mapping Python classes to Postgres tables and constraints.
- **`app/schemas.py`:** Pydantic request/response contracts (`LinkCreate`, `LinkOut`) — keeps API shapes separate from internal DB columns (e.g., `password_hash`).
- **`app/services.py`:** Pure business logic (`make_code`, `create_link`, `get_link_by_code`) with zero HTTP/FastAPI coupling.
- **`app/routes/`:** Thin HTTP handlers (`links.py`, `redirect.py`) using `APIRouter` and `Depends(get_db)`.
- **`app/main.py`:** Wires routers together (`redirect.router` last so `/{code}` doesn't swallow `/health` or `/links`) and runs `Base.metadata.create_all(engine)`.

## Interview Q&A
- **What is an ORM and its downsides?** Maps Python classes/objects to SQL tables/rows and parameterizes queries (preventing SQL injection). Downsides: hides generated SQL (can cause N+1 query bugs) and complex queries can be cleaner/faster in raw SQL.
- **What is a database session?** One unit of work/conversation with the DB per request (`db.add` → `db.commit` → `db.refresh` → `db.close`).
- **What is dependency injection?** FastAPI calls `get_db()` via `Depends(get_db)` and passes the session into the route, guaranteeing cleanup in `finally` and allowing tests to inject a test DB.
- **What is connection pooling?** Reusing a pool of already-open DB connections across requests instead of opening a new TCP + Postgres auth connection on every request.


# Step 6: Database Indexes & Query Speed

## Recorded Benchmark Timings (1,000,000 rows in `links`)
- **Indexed lookup (`WHERE code = md5('500000')`):** `___ ms` (`Index Scan` — `UNIQUE` auto-created an index)
- **Unindexed lookup (`WHERE original_url = 'https://example.com/500000'`):** `___ ms` (`Seq Scan` — scanned all 1M rows)
- **After `CREATE INDEX idx_links_url ON links (original_url)`:** `___ ms` (`Index Scan`)

## Core Concepts
- **Sequential Scan (`Seq Scan`, `O(n)`):** Postgres reads every row in the table one by one to find matches. Gets linearly slower as the table grows.
- **Index Scan (`O(log n)`):** Postgres uses a separate sorted lookup structure (a **B-tree**) to jump directly to the matching row's disk location in a few hops.
- **Automatic indexes:** Declaring a column `PRIMARY KEY` or `UNIQUE` automatically creates a B-tree index in Postgres (that's why `code` was already fast).

## Interview Q&A
- **What is a database index?** A separate sorted data structure (most commonly a B-tree) built on one or more columns that speeds up `SELECT`/`WHERE`/`JOIN`/`ORDER BY` lookups without scanning the entire table — just like the index at the back of a textbook.
- **How does a B-tree work at a high level?** A balanced multi-way search tree where keys are kept sorted across pages/nodes. To find a value among 1,000,000 rows, Postgres starts at the root node and follows only ~3–4 child pointers down to the leaf page holding the row's pointer (`O(log n)`).
- **What are the downsides of adding indexes?**
  1. **Slower writes (`INSERT`, `UPDATE`, `DELETE`):** Every write must also update every index on that table.
  2. **Extra disk & RAM usage:** Each index is stored separately on disk and competes for cache memory.
  - *Rule of thumb:* Index columns you frequently filter/join/sort on, not every column.
- **How do you find out why a query is slow?** Run **`EXPLAIN ANALYZE <query>`** — it executes the query and prints the exact query plan (e.g., `Seq Scan` vs. `Index Scan`), row estimates vs. actual rows, and real execution time in milliseconds.
- **What does a composite index do?** An index on **multiple columns in a specific order**, e.g., `CREATE INDEX idx ON links (user_id, created_at)`. It speeds up queries filtering by `(user_id)` alone OR `(user_id AND created_at)` (and sorting by `created_at` per user), following the **leftmost-prefix rule** — it generally cannot help queries that filter *only* on `created_at` without `user_id`.


# Step 7: Validation, Error Handling & Alembic Migrations

## Migrations (Alembic)
- **Why migrations?** Versioned Python scripts (`migrations/versions/`) track every schema change step-by-step like Git tracks code — teams never edit production tables manually, and changes can be replayed (`alembic upgrade head`) or rolled back (`alembic downgrade -1`).
- **Key commands:**
  - `alembic init migrations` (one-time setup)
  - `alembic revision --autogenerate -m "..."` (diffs `Base.metadata` against Postgres and generates `upgrade()` + `downgrade()`)
  - `alembic upgrade head` / `alembic downgrade -1` / `alembic current`
- **Important:** Removed `Base.metadata.create_all(engine)` from `app/main.py` — Alembic is now the single source of truth for schema changes.

## Validation, Race Conditions & Safe Errors
- **Input validation at the edge (`app/schemas.py`):** Pydantic `HttpUrl` allows only `http://` and `https://` (blocking `javascript:alert(1)`, `ftp://`, and overly long URLs), and `Field(default=None, ge=1, le=365)` enforces `expires_in_days` bounds (`422` on invalid input).
- **Redirect-loop guard (`app/routes/links.py`):** Compares `urlparse(url).netloc == urlparse(BASE_URL).netloc` and returns `400 Bad Request` so users can't shorten links pointing back to our own service.
- **Race condition fix (`app/services.py`):** Check-then-insert (`SELECT` then `INSERT`) fails if two requests generate the same random code at the exact same millisecond. Instead, we attempt `INSERT`, let Postgres's `UNIQUE` constraint be the atomic judge, catch `IntegrityError`, call `db.rollback()`, and retry up to 5 times.
- **`404 Not Found` vs. `410 Gone`:** `404` means the resource does not exist; `410` means it *did* exist but is permanently gone (expired link).
- **Never leak internals (`app/main.py`):** A global `@app.exception_handler(Exception)` catches unexpected errors and returns a clean `500` JSON (`{"detail": "Internal server error"}`) instead of exposing stack traces, file paths, or SQL queries.

## Interview Q&A
- **What is a race condition?** A bug where two concurrent operations interleave in an unexpected order (e.g., two requests both pass a `SELECT` check for the same code before either commits). Solved by relying on an atomic DB constraint (`UNIQUE`) + retry on `IntegrityError`.
- **What is an open redirect vulnerability?** When an application redirects users to an untrusted/unvalidated URL supplied by an attacker (often used in phishing or `javascript:` XSS payloads). Mitigated by strict `http`/`https` scheme validation, blocking self-redirects, and (in production) domain allowlists/blocklists or interstitial warnings.
