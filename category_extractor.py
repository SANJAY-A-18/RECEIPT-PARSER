import os
import json
import easyocr
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer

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

    return {
        "category": categories[best_idx],
        "score": float(sims[best_idx]),
        "source": "nlp_similarity"
    }

reader = easyocr.Reader(['en'])

def extract_text(image_path: str) -> str:
    results = reader.readtext(image_path, detail=0)
    return "\n".join(results)

def get_shop_name(text: str) -> str | None:
    lines = text.strip().splitlines()
    return lines[0].strip() if lines else None

def test_image(image_path: str):
    if not os.path.exists(image_path):
        print(json.dumps({"error": f"File not found: {image_path}"}, indent=2))
        return

    raw_text = extract_text(image_path)
    shop_name = get_shop_name(raw_text)
    result = categorize_text(raw_text)

    note = shop_name if shop_name and shop_name.lower() != result["category"].lower() else None

    output = {
        "file": os.path.basename(image_path),
        "category": result["category"],
        "shop_name": shop_name,
        "note": note,
        "confidence": result["score"],
        "source": result["source"],
        "raw_text": raw_text
    }

    print(json.dumps(output, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    test_image("image.jpg")