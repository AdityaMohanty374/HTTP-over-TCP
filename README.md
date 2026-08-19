# HTTP Server & Client from Scratch (with CORS)

A hand-rolled implementation of HTTP/1.1 built directly on top of raw TCP sockets — no `http.server`, no `requests`, no frameworks. It includes a working **CORS layer** (simple requests, preflight `OPTIONS`, and preflight validation on the client) implemented from the spec rather than a library.

## Why this exists

This is a personal learning project, i wanted to know how HTTP works over TCP. Most HTTP libraries hide the protocol details behind a single function call, and I wanted to actually understand what's happening underneath — so I built the request/response lifecycle by hand: parsing raw bytes off a socket, constructing status lines and headers myself, and implementing CORS (including preflight) directly from the spec instead of relying on a library to handle it for me.

## Features

- **Raw socket transport** — client and server talk over `socket.SOCK_STREAM`, with a custom byte sequence used to mark the end of a message.
- **HTTP/1.1 request/response parsing** — status line, headers, and body (via `Content-Length`) parsed manually from the raw byte stream.
- **Methods implemented:** `GET`, `PUT`, `POST`, `DELETE`, `OPTIONS`
  - `TRACE`, `PATCH`, `CONNECT` explicitly rejected with `501 Not Implemented`
  - `HEAD` and anything else unrecognized → `405 Method Not Allowed`
- **CORS support:**
  - Origin allow-list, method allow-list, and header allow-list on the server
  - Server responds to `OPTIONS` preflight with `Access-Control-Allow-Origin`, `Access-Control-Allow-Methods`, and `Access-Control-Allow-Headers`
  - Client detects cross-origin requests (`Origin` header present) and determines whether a preflight is required, per the [CORS-safelisted](https://fetch.spec.whatwg.org/#cors-safelisted-request-header) method/header/content-type rules
  - Client automatically builds and sends the preflight `OPTIONS` request, then validates the server's response before sending the real request
- **Basic authentication** — `POST` and `DELETE` require an `Authorization` header checked against a local user table (`401` if missing, `403` if invalid)
- **Body parsing by `Content-Type`** — incoming bodies (JSON, plain text, HTML, images, audio, video) are decoded and written to disk based on their MIME type
- **Response/request history** — every request and response is persisted under `history/` as a numbered folder with `header.txt` and (if present) `body.bin`, so you can inspect the raw exchange after the fact
- **Interactive CLI** — both client and server prompt for method, headers, target, content-type, etc. at runtime rather than taking hardcoded input

## Project structure

```
.
├── HTTP_client.py          # HTTPRequest class, request validation, CORS preflight logic
├── HTTP_Server.py          # HTTPResponse class, status-code/routing logic, CORS response logic
├── http_over_tcp_client.py # Socket setup + send/receive loop for the client
├── http_over_tcp_server.py # Socket setup + accept/serve loop for the server
├── http_body_parser.py     # Content-Type-aware body decoding
└── Extract.py               # Raw header-block parsing into method/target/version/headers
```

## How it works

**Server (`http_over_tcp_server.py` → `HTTP_Server.py`)**
1. Accepts a TCP connection and reads until the custom end-of-message marker.
2. `Extract.request()` splits the raw header block into method, target, version, and a headers dict.
3. `HTTP_Server.build()` constructs an `HTTPResponse`, decides the status code per-method (including CORS logic for `OPTIONS`), attaches a body if applicable, and validates the response before serialization.
4. The response is serialized back into a raw HTTP byte string, sent over the socket, and archived to `history/`.

**Client (`http_over_tcp_client.py` → `HTTP_client.py`)**
1. Prompts you interactively for method, target URL, version, headers, and body.
2. `HTTP_client.validate()` inspects the request: if an `Origin` header is present and the request isn't CORS-safelisted (method/headers/content-type), it flags a preflight as required.
3. If needed, `initiate_CORS_preflight()` builds and sends an `OPTIONS` request first; the response is checked against the original request's requirements before the real request is sent.
4. The response is parsed and, if the body is JSON/text/etc., written to disk by `http_body_parser.py`.

## Running it

Requires Python 3.9+ (standard library only — no dependencies).

**1. Start the server**
```bash
python http_over_tcp_server.py
```

**2. In a separate terminal, run the client**
```bash
python http_over_tcp_client.py
```

You'll be prompted for the method, target, headers, and (for `PUT`/`POST`) a body. Add an `Origin` header to trigger the CORS path.

## Configuration notes before you publish or reuse this

A few values are currently hardcoded for local development and should be changed if you plan to run this anywhere beyond your own machine:

- `ROOT` in `HTTP_Server.py` points at a local filesystem path — update it to wherever you want the server serving files from.
- `ALLOWED_ORIGIN` in `HTTP_Server.py` is a placeholder allow-list (`example.com`, etc.) — set this to your actual frontend origin(s).
- `ALLOWED_USERS` in `HTTP_Server.py` stores plaintext username/password pairs for the basic-auth check — this is fine for a learning project on localhost, but isn't meant for anything beyond that. Consider moving this out of source control (e.g. an env file or a gitignored config) before pushing publicly.

## Known limitations

- Single-connection server — `http_over_tcp_server.py` accepts and handles one client connection at a time (no threading/async).
- `HEAD` is not implemented to test the response of a method not implemented on the server.
- No HTTPS/TLS — this is plain HTTP over TCP for protocol-learning purposes.
- Authentication is a flat in-memory table, not intended as a real auth system.

## License

[MIT](LICENSE)
