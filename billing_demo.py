import json
from datetime import datetime


def generate_receipt(shop_name: str, items: list[dict], tax_rate: float = 0.0) -> dict:
    subtotal = sum(item["qty"] * item["price"] for item in items)
    tax = round(subtotal * tax_rate, 2)
    total = round(subtotal + tax, 2)

    return {
        "shop": shop_name,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "items": items,
        "subtotal": subtotal,
        "tax": tax,
        "total": total,
    }


if __name__ == "__main__":
    cart = [
        {"name": "USB Cable", "qty": 2, "price": 5.0},
        {"name": "Screen Guard", "qty": 1, "price": 8.0},
    ]
    receipt = generate_receipt("Corner Shop Demo", cart, tax_rate=0.05)
    print(json.dumps(receipt, indent=2))
