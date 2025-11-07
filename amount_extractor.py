import os
import re
import json
import easyocr

reader = easyocr.Reader(['en'])

TOTAL_KEYWORDS = [
    "total",
    "amount payable",
    "grand total",
    "net total",
    "balance",
    "amount due"
]

AMOUNT_REGEX = re.compile(r"[\d]+(?:[\.,]\d{1,2})?")

def extract_text_from_image(image_path: str) -> str:
    results = reader.readtext(image_path, detail=0)
    return "\n".join(results)\

def extract_amount_from_text(text: str) -> float:
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    for i, line in enumerate(lines):
        if any(keyword in line.lower() for keyword in TOTAL_KEYWORDS):
            if i + 1 < len(lines):
                amt_line = lines[i + 1].strip()
                if len(amt_line) > 1:
                    amt_line = amt_line[1:].strip()
                match = AMOUNT_REGEX.search(amt_line)
                if match:
                    return float(match.group().replace(",", ""))

            for keyword in TOTAL_KEYWORDS:
                if keyword in line.lower():
                    pos = line.lower().find(keyword) + len(keyword)
                    remainder = line[pos:].strip()
                    if len(remainder) > 1:
                        remainder = remainder[1:].strip()
                    match = AMOUNT_REGEX.search(remainder)
                    if match:
                        return float(match.group().replace(",", ""))

    return None

def extract_amount_from_image(image_path: str):
    if not os.path.exists(image_path):
        print(json.dumps({"error": f"File not found: {image_path}"}, indent=2))
        return

    raw_text = extract_text_from_image(image_path)
    amount = extract_amount_from_text(raw_text)

    output = {
        "file": os.path.basename(image_path),
        "amount": amount,
        "raw_text": raw_text
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    extract_amount_from_image("image.jpg")