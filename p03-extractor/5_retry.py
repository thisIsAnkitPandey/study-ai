# 5. RETRY — if validation fails, show the model its mistake and ask again.
#    The error message from Pydantic is the feedback.
#
# Run:  ../.venv/bin/python 5_retry.py

import ollama
from pydantic import BaseModel, ValidationError, field_validator

class Order(BaseModel):
    name: str
    city: str
    phone: str
    email: str
    product: str
    quantity: int

    @field_validator("phone")
    @classmethod
    def phone_must_be_10_digits(cls, value):
        if not (value.isdigit() and len(value) == 10):
            raise ValueError("phone must be exactly 10 digits, no spaces")
        return value

EMAIL = "hi, this is Priya from Pune, call me on 98765 43210 or mail priya.k@gmail.com, need 3 boxes of green tea by friday"
messages = [{"role": "user", "content": f"Extract the order details from this message.\n\n{EMAIL}"}]

for attempt in [1, 2, 3]:       
    print(messages)           # give up after 3 tries
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=messages,
        format=Order.model_json_schema(),
        options={"temperature": 0},
    )
    reply = response.message.content
    print(f"attempt {attempt}: {reply}")

    try:
        order = Order.model_validate_json(reply)
        print("✅ valid order:", order)
        break                              # success -> stop trying
    except ValidationError as error:
        print("❌", error.errors()[0]["msg"], "\n")
        # Add the bad reply + the error to the chat, so the model sees its mistake (P1: it's stateless!)
        messages.append({"role": "assistant", "content": reply})
        messages.append({"role": "user", "content": f"That failed validation: {error}. Fix it and reply again."})

# 👉 TRY: change [1, 2, 3] to [1]. What happens now when the first answer is wrong?
