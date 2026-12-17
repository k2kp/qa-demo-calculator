# QA Demo Calculator

A standalone FastAPI calculator for local QA testing with Python 3.13.

## Local setup and startup

Run these commands in PowerShell from the project root. Skip environment creation if you already have a project virtual environment.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Open [interactive API docs](http://127.0.0.1:8000/docs) to try requests. Press Ctrl+C to stop the server.

## GET examples

Append each path to `http://127.0.0.1:8000`.

| Path | JSON response |
| --- | --- |
| `/` | `{"result":"Welcome to the QA Demo Calculator"}` |
| `/health` | `{"result":"ok"}` |
| `/add?a=2.5&b=3` | `{"result":5.5}` |
| `/subtract?a=0&b=4` | `{"result":-4.0}` |
| `/multiply?a=-5&b=2` | `{"result":-10.0}` |
| `/divide?a=7&b=2` | `{"result":3.5}` |
| `/divide?a=6.25&b=2.5` | `{"result":2.5}` |

Arithmetic requires two finite numbers, `a` and `b`. Missing or invalid values and floating-point overflow return HTTP 422 with a `detail` field.

## Tests

Run the suite from the project root. The test client runs the app in memory, so the server can be stopped.

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests
```
