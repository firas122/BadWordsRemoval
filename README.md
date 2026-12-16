# BadWordsRemoval

A small Flask API that scans a string for blocked/profane words (matched via
regex, tolerant of common letter-substitution obfuscations) and either masks
or strips them out.

## Requirements

- Python 3.8+

## Setup

```bash
pip install -r requirements.txt
```

## Running

Development:

```bash
python main.py
```

Production (via gunicorn, e.g. on Heroku — see `Procfile`):

```bash
gunicorn wsgi:app
```

The server listens on `PORT` (default `5000`). Set `FLASK_DEBUG=true` to
enable Flask's debug mode locally; it is off by default.

## API

### `POST /do`

Form-encoded fields:

| Field    | Required | Description                                             |
|----------|----------|-----------------------------------------------------------|
| `string` | yes      | The text to filter, space-separated words.               |
| `op`     | yes      | `rp` to replace each blocked word with `*` of equal length, or `rm` to remove it entirely. |

Example:

```bash
curl -X POST http://localhost:5000/do \
  -d "string=hello world foo" \
  -d "op=rp"
```

Response:

```json
{"res": "hello world foo"}
```

If `string` is missing or `op` isn't `rp`/`rm`, the API responds with
`400` and `{"error": "..."}`.

## Running tests

```bash
pip install -r requirements.txt pytest
python -m pytest
```
