# SPEC — خدمة HTTP صغيرة لحساب المجموع وفحص الصحة

> Source: real project row #2; model: freellmapi/qwen/qwen3.8-27b

## Overview
A local HTTP service implemented using only the Python standard library. The service exposes two endpoints: a health check and a sum calculation utility.

## Functional Requirements
1. The service must listen on the port specified by the `PORT` environment variable, defaulting to 8765.
2. `GET /health` must return HTTP status 200 with a JSON body `{"status": "ok"}`.
3. `POST /sum` must accept a JSON body containing a key `numbers` with a list of numeric values.
4. `POST /sum` must return HTTP status 200 with a JSON body `{"sum": <numeric_total>}`.
5. If the `numbers` list is empty, the sum must be 0.
6. If the input is not a list or contains non-numeric values, the service must return HTTP status 400 with a JSON body containing an `error` key.
7. The implementation must use only Python standard library modules (specifically `http.server` and `unittest` or `pytest`).

## Acceptance Criteria
1. `GET /health` returns HTTP 200 and JSON `{"status": "ok"}`.
2. `POST /sum` with `{"numbers": [1, 2, 3]}` returns HTTP 200 and JSON `{"sum": 6}`.
3. `POST /sum` with `{"numbers": []}` returns HTTP 200 and JSON `{"sum": 0}`.
4. `POST /sum` with `{"numbers": [1, "a"]}` returns HTTP 400 and JSON containing an `error` key.
5. `POST /sum` with `{"numbers": "not a list"}` returns HTTP 400 and JSON containing an `error` key.
6. Automated tests exist in the `tests/` directory covering the above scenarios.
7. The service binds to port 8765 by default or the value of the `PORT` environment variable.

## Constraints
- No external dependencies are allowed.
- Must use Python standard library for HTTP handling and testing.
