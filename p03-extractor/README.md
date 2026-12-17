# P3 — Structured Extractor

Turn a messy customer message into clean, validated data, using a local model (`qwen2.5:3b` via Ollama) and Pydantic.

```
"hi, this is Priya from Pune, call me on 98765 43210 ... need 3 boxes of green tea"
        ↓
Order(name='Priya', city='Pune', phone='9876543210', email='priya.k@gmail.com', product='green tea', quantity=3)
```

## Run

```bash
ollama pull qwen2.5:3b
pip install ollama pydantic
python 1_ask_for_json.py    # then 2_, 3_, 4_, 5_
```

| File | What it shows |
|---|---|
| `1_ask_for_json.py` | Asking for JSON in the prompt → the model adds chatty text + ```` ``` ```` fences → `json.loads` crashes |
| `2_format_json.py` | `format="json"` → always valid JSON, but the model still invents keys (`deadline`) |
| `3_schema.py` | A Pydantic class → `format=Order.model_json_schema()` → exactly these keys and types |
| `4_validate.py` | A `@field_validator` checks the values: `"98765 43210"` fails "10 digits" |
| `5_retry.py` | Send the bad reply + the Pydantic error back → the model fixes it on attempt 2 |

## What I learned

- A prompt is a **request**, not a guarantee; at scale "usually works" means crashes.
- `format=` uses **constrained decoding**: at each step Ollama blocks tokens that would break the JSON/schema.
- **Schema** = the right keys + types (enforced while generating). **Validation** = your business rules (checked after).
- Pydantic is Python's zod: describe the shape once, get a schema + validation + clear errors.
- Required fields force an answer, and forced answers get invented ("not specified"). Use `str | None = None` for data that may be missing.
- Retry works because the model is stateless: we resend its bad reply and the error so it can see its mistake.
