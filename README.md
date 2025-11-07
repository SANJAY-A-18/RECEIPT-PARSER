# 🧾 Receipt Data Extraction System

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![EasyOCR](https://img.shields.io/badge/OCR-EasyOCR-orange)](https://github.com/JaidedAI/EasyOCR)
[![scikit-learn](https://img.shields.io/badge/NLP-scikit--learn-yellow)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen)](#)

---

## 📖 Overview

**Receipt Data Extraction System** is a lightweight Python project that automates data extraction from **receipt images** using **OCR (EasyOCR)** and **NLP (TF-IDF + cosine similarity)**.  
It identifies key details such as **Shop Name**, **Date**, **Category**, and **Total Amount**, then outputs structured data in **JSON** format.

---

## 🚀 Features

- 🖼️ **OCR-based text extraction** using EasyOCR  
- 📅 **Date extraction** with automatic normalization to `YYYY-MM-DD`  
- 🏷️ **Category classification** via keyword rules and NLP similarity  
- 💰 **Amount extraction** using regex and contextual keywords  
- 🧠 Combines rule-based and machine learning approaches  
- 🧾 Outputs clean JSON for easy integration into other systems  

---

## 🧩 Project Structure

receipt_extractor/
├── amount_extractor.py # Extracts total amount from image or text
├── category_extractor.py # Detects category using keywords or NLP similarity
├── date_extractor.py # Extracts and normalizes date from receipt
├── receipt_utils.py # Core utility module combining all logic
├── test_receipt.py # Main testing script (CLI)
└── README.md # Project documentation

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **Libraries:**
  - [EasyOCR](https://github.com/JaidedAI/EasyOCR) for OCR
  - [scikit-learn](https://scikit-learn.org) for NLP similarity
  - [re](https://docs.python.org/3/library/re.html) for regex matching
  - [datetime](https://docs.python.org/3/library/datetime.html) for date normalization

---

## ⚙️ Installation

1. **Clone the repository**
```bash
git clone https://github.com/<your-username>/receipt-extractor.git
cd receipt-extractor
```

2. **Create and activate a virtual environment**
```bash
python -m venv venv

# For Windows
venv\Scripts\activate

# For Linux/Mac
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install easyocr scikit-learn
```

---

## ▶️ Usage

1. Run the main script:
```bash
python test_receipt.py
```

2. When prompted, provide your receipt image path:
```
Enter the path of the receipt image: ./samples/receipt1.jpg
```

3. **Example output:**
```json
{
    "file": "receipt1.jpg",
    "shop_name": "ABC Supermarket",
    "date": "2025-10-28",
    "category": "groceries",
    "confidence": 1.0,
    "source": "keyword_rule",
    "amount": 542.75,
    "note": null,
    "raw_text": "ABC SUPERMARKET\nDate: 28/10/2025\nTotal: ₹542.75"
}
```

---

## 🧠 How It Works

| Component                     | Description                                           |
|------------------------------|-------------------------------------------------------|
| **EasyOCR**                  | Reads text from receipt images                         |
| **Regex**                    | Finds dates and monetary amounts                       |
| **TF-IDF + Cosine Similarity** | Determines most relevant expense category            |
| **Keyword Rules**            | Provides fallback for known expense types like groceries, transport, etc. |

---

## 📚 Supported Categories

| Category      | Keywords Detected                 |
|---------------|---------------------------------|
| groceries     | apple, milk, rice, bread         |
| restaurant    | pizza, cafe, food, burger        |
| transport     | uber, bus, cab                  |
| utilities     | electricity, gas, wifi           |
| healthcare    | doctor, pharmacy                 |
| shopping      | amazon, flipkart, mall           |
| education     | school, college, book            |
| entertainment | movie, concert, theatre          |

---

## 🧩 Independent Modules

Each module can also be tested individually:  
python amount_extractor.py
python date_extractor.py
python category_extractor.py

Each prints structured JSON output for the given image.

---

## 📈 Future Enhancements

- [ ] Add multilingual OCR support  
- [ ] Support for PDF and scanned receipts  
- [ ] Integration with Expense Tracker / Database  
- [ ] GUI or Web interface for uploads and visualization  

---

## 👤 Author

**Sanjay A**  
📧 *sanjayclsmf@gmail.com*  

---

## 🪪 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---

### ⭐ If you like this project, consider giving it a star on GitHub!



