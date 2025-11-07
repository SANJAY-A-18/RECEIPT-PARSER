import os
import re
import json
import easyocr
from typing import Optional
from datetime import datetime

reader = easyocr.Reader(['en'])

DATE_PATTERNS = [
    r"\b\d{4}[-/]\d{2}[-/]\d{2}\b",  
    r"\b\d{2}[-/]\d{2}[-/]\d{4}\b",  
    r"\b\d{2}[.]\d{2}[.]\d{4}\b",    
    r"\b\d{2}[-/]\d{2}[-/]\d{2}\b",  
]

def extract_date(text: str) -> Optional[str]:
    for pattern in DATE_PATTERNS:
        match = re.search(pattern, text)
        if match:
            raw_date = match.group()
            for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y", "%d/%m/%Y",
                        "%d.%m.%Y", "%d-%m-%y", "%m-%d-%y"):
                try:
                    parsed_date = datetime.strptime(raw_date, fmt)
                    return parsed_date.strftime("%Y-%m-%d")
                except ValueError:
                    continue
    return None

def extract_text(image_path: str) -> str:
    results = reader.readtext(image_path, detail=0)
    return "\n".join(results)

def test_image(image_path: str):
    if not os.path.exists(image_path):
        print(json.dumps({"error": f"File not found: {image_path}"}, indent=2))
        return

    raw_text = extract_text(image_path)
    date = extract_date(raw_text)

    output = {
        "file": os.path.basename(image_path),
        "date": date,
        "raw_text": raw_text
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_image("image.jpg")