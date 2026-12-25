# ARCHITECTURE — خدمة HTTP صغيرة لحساب المجموع وفحص الصحة

> Selected from observed requirements. language=python, framework=stdlib; model=freellmapi/gemini-3.1-flash-lite

### Module Layout
- `app.py`: Contains the `http.server.BaseHTTPRequestHandler` implementation and server startup logic.
- `tests/test_app.py`: Contains `unittest` cases for health and sum endpoints.

### Runtime
- Uses `http.server.HTTPServer` from the standard library.
- Reads `PORT` from `os.environ`.

### Endpoints
- `GET /health`: Returns 200 OK with `{"status": "ok"}`.
- `POST /sum`: Accepts JSON `{"numbers": [float]}`. Returns 200 with `{"sum": float}` or 400 on validation failure.

### Test Strategy
- Uses `unittest` and `urllib.request` to perform integration tests against a running instance of the server in a separate thread.
