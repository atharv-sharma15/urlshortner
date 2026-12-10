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
