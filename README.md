# Minimal FastAPI REST API

## Run

```bash
uvicorn app:app --reload
```

Server starts at `http://127.0.0.1:8000`.

## Example requests

Health check:

```bash
curl http://127.0.0.1:8000/health
```

List items:

```bash
curl http://127.0.0.1:8000/items
```

Create an item:

```bash
curl -X POST http://127.0.0.1:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name":"Sample item"}'
```
