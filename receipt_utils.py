import re
import easyocr
from typing import Optional
from datetime import datetime
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

reader = easyocr.Reader(['en'])

DATE_PATTERNS = [
    r"\b\d{4}[-/]\d{2}[-/]\d{2}\b",
    r"\b\d{2}[-/]\d{2}[-/]\d{4}\b",
    r"\b\d{2}[.]\d{2}[.]\d{4}\b",
    r"\b\d{2}[-/]\d{2}[-/]\d{2}\b"
]

def extract_date(text: str) -> Optional[str]:
    for pattern in DATE_PATTERNS:
        match = re.search(pattern, text)
        if match:
            raw_date = match.group()
            for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d-%m-%Y", "%d/%m/%Y", "%d.%m.%Y", "%d-%m-%y", "%m-%d-%y"):
                try:
                    parsed_date = datetime.strptime(raw_date, fmt)
                    return parsed_date.strftime("%Y-%m-%d")
                except ValueError:
                    continue
    return None

KEYWORD_CATEGORIES = {
    "groceries": ["apple", "banana", "milk", "rice", "wheat", "vegetable", "fruit", "egg", "bread", "oil"],
    "restaurant": ["restaurant", "hotel", "cafe", "dine", "food", "burger", "pizza", "coffee"],
    "transport": ["uber", "ola", "taxi", "bus", "train", "metro", "auto", "cab", "ride"],
    "entertainment": ["movie", "cinema", "netflix", "prime", "theatre", "concert", "ticket"],
    "utilities": ["electricity", "water", "gas", "wifi", "internet", "mobile recharge", "bill"],
    "healthcare": ["hospital", "doctor", "clinic", "pharmacy", "medicine", "lab test"],
    "shopping": ["amazon", "flipkart", "shopping", "mall", "clothes", "shoes", "fashion"],
    "education": ["school", "college", "tuition", "exam fee", "course", "training", "book"],
    "others": []
}

def categorize_text(text: str) -> dict:
    text_lower = text.lower()
    for category, keywords in KEYWORD_CATEGORIES.items():
        if any(word in text_lower for word in keywords):
            return {"category": category, "score": 1.0, "source": "keyword_rule"}
    categories = list(KEYWORD_CATEGORIES.keys())
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([text_lower] + categories)
    sims = cosine_similarity(vectors[0:1], vectors[1:]).flatten()
    best_idx = sims.argmax()
    return {"category": categories[best_idx], "score": float(sims[best_idx]), "source": "nlp_similarity"}

TOTAL_KEYWORDS = ["total", "amount payable", "grand total", "net total", "balance", "amount due"]
AMOUNT_REGEX = re.compile(r"[\d]+(?:[\.,]\d{1,2})?")

def extract_amount_from_text(text: str) -> Optional[float]:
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

def extract_text(image_path: str) -> str:
    results = reader.readtext(image_path, detail=0)
    return "\n".join(results)

def get_shop_name(text: str) -> Optional[str]:
    lines = text.strip().splitlines()
    return lines[0].strip() if lines else None