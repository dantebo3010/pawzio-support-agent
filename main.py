"""Pawzio Support Agent - starter implementation.

A simple, dependency-free keyword-based customer-support agent for
PawzioShop and e-commerce stores. This is the foundation for a future
AI-powered version connected to real store data.
"""

ANSWERS = {
    "shipping": (
        "Shipping times and costs are shown at checkout before you pay. "
        "If you need an estimate for your region, contact our support team."
    ),
    "return": (
        "You can request a return or exchange by contacting support with "
        "your order number. We will guide you through the process."
    ),
    "payment": (
        "We accept the payment methods shown at checkout. "
        "Your order is confirmed as soon as payment is approved."
    ),
    "track": (
        "After your order ships, you receive a tracking code by email. "
        "Use it to follow your delivery until it arrives."
    ),
}

KEYWORDS = {
    "shipping": ["shipping", "delivery", "ship", "frete", "entrega"],
    "return": ["return", "exchange", "refund", "troca", "devolucao"],
    "payment": ["payment", "pay", "card", "pix", "pagamento"],
    "track": ["track", "tracking", "order status", "rastreio", "pedido"],
}

FALLBACK = (
    "I could not answer that yet. Please contact human support at "
    "araujosfcontato@gmail.com and we will help you."
)


def answer_question(question):
    """Return a support answer for a customer question."""
    text = question.lower()
    for topic, keywords in KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            return ANSWERS[topic]
    return FALLBACK


def main():
    print("Pawzio Support Agent - ask about shipping, returns, payments or tracking.")
    print("Type 'exit' to quit.")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"exit", "quit", "sair"}:
            break
        if question:
            print("Agent:", answer_question(question))


if __name__ == "__main__":
    main()
