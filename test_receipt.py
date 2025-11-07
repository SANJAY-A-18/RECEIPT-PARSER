import os
import json
from receipt_utils import extract_text, get_shop_name, categorize_text, extract_date, extract_amount_from_text

def test_receipt(image_path: str):
    if not os.path.exists(image_path):
        print(json.dumps({"error": f"File not found: {image_path}"}, indent=2))
        return

    raw_text = extract_text(image_path)
    shop_name = get_shop_name(raw_text)
    category_info = categorize_text(raw_text)
    date = extract_date(raw_text)
    amount = extract_amount_from_text(raw_text)
    note = shop_name if shop_name and shop_name.lower() != category_info["category"].lower() else None

    output = {
        "file": os.path.basename(image_path),
        "shop_name": shop_name,
        "date": date,
        "category": category_info["category"],
        "confidence": category_info["score"],
        "source": category_info["source"],
        "amount": amount,
        "note": note,
        "raw_text": raw_text
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    user_input = input("Enter the path of the receipt image: ").strip()
    test_receipt(user_input)

