# 4. VALIDATE — the shape is right, but are the VALUES right?
#    Pydantic checks every value against our rules and tells us exactly what's wrong.
#
# Run:  ../.venv/bin/python 4_validate.py

import ollama
from pydantic import BaseModel, ValidationError, field_validator

class Order(BaseModel):
    name: str
    city: str
    phone: str
    email: str
    product: str
    quantity: int

    # Our own rule for the phone field: exactly 10 digits, nothing else.
    @field_validator("phone")
    @classmethod
    def phone_must_be_10_digits(cls, value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("phone must be exactly 10 digits, no spaces")
        return value

EMAIL = "hi, this is Priya from Pune, call me on 98765 43210 or mail priya.k@gmail.com, need 3 boxes of green tea by friday"

response = ollama.chat(
    model="qwen2.5:3b",
    messages=[{"role": "user", "content": f"Extract the order details from this message.\n\n{EMAIL}"}],
    format=Order.model_json_schema(),
    options={"temperature": 0},
)
print("MODEL SAID:\n" + response.message.content + "\n")

# model_validate_json = parse the JSON AND check every rule, in one step.
try:
    order = Order.model_validate_json(response.message.content)
    print("✅ valid order:", order)
    print("   quantity + 1 =", order.quantity + 1)     # it's a real number now
except ValidationError as error:
    print("❌ invalid:\n", error)

# 👉 TRY: change the phone in EMAIL to "9876543210" (no space). Valid now?
