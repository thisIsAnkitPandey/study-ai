# THE THING WE ARE TESTING — the P3 extractor, as one simple function.
# The eval files import it with:  from extractor import extract

import ollama
from pydantic import BaseModel

class Order(BaseModel):
    name: str
    city: str
    phone: str
    email: str
    product: str
    quantity: int

PROMPT = "Extract the order details from this message."

def extract(message, prompt=PROMPT):
    """Send one message to the model. Return (result dict, the full response)."""
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": f"{prompt}\n\n{message}"}],
        format=Order.model_json_schema(),
        options={"temperature": 0},
    )
    order = Order.model_validate_json(response.message.content)
    result = order.model_dump()

    # Clean the phone in code: keep only the digits, then take the last 10.
    # "+91 98111 22334" -> "919811122334" -> "9811122334"
    # "0-9415012345"    -> "09415012345"  -> "9415012345"
    result["phone"] = "".join(c for c in result["phone"] if c.isdigit())[-10:]

    return result, response