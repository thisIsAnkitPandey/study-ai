# 3. SCHEMA — tell the model the EXACT shape: which keys, and what type each one is.
#    We describe the shape with a Pydantic class.
#
# Run:  ../.venv/bin/python 3_schema.py

import ollama
from pydantic import BaseModel

# The shape we want. Each line = one key and its type.
class Order(BaseModel):
    name: str
    city: str
    phone: str
    email: str
    product: str
    quantity: int        # int = a whole number, not text like "3 boxes"

EMAIL = "hi, this is Priya from Pune, call me on 98765 43210 or mail priya.k@gmail.com, need 3 boxes of green tea by friday"

# Pydantic can describe the class as a "JSON schema" — this is what the model sees.
print("SCHEMA SENT TO THE MODEL:\n", Order.model_json_schema(), "\n")

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": f"Extract the order details from this message.\n\n{EMAIL}"}],
    format=Order.model_json_schema(),   # <- not just "json": THIS exact shape
    options={"temperature": 0},         # extraction = no creativity (P2!)
)
print("MODEL SAID:\n" + response.message.content)

# 👉 TRY: add a new line  `deadline: str`  to the class. Does the model fill it in?
