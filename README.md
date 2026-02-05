# 🕸️ AI Web Scraper (Streamlit + Selenium + Ollama + spaCy)

A powerful **AI-driven web scraper** built using **Streamlit**, **Selenium**, **Ollama**, and **spaCy**.  
It automatically fetches a webpage, extracts its main readable content, summarizes it with a local LLM (via Ollama), and performs **Named Entity Recognition (NER)** for semantic analysis — all in one click!

---

## Features

**End-to-end AI Web Scraping**
- Fetches and parses webpages dynamically using **Selenium**  
- Extracts clean readable content via **readability** and **BeautifulSoup**

**AI Summarization (Ollama + Llama3)**
- Uses **local LLM** (e.g. `llama3`) for 5-bullet summaries  
- Fallback to HTTP API if Python Ollama package fails

**Entity Extraction (spaCy)**
- Performs **Named Entity Recognition (NER)**  
- Identifies key names, locations, dates, and more

**Interactive Streamlit Interface**
- Minimal, responsive UI for easy input/output  
- Displays title, summary, and entities instantly

**Data Export**
- Saves results to `scraped_results.csv` automatically  
- Downloadable from within the Streamlit app

---

## 📁 Project Structure

```
📦 ai-web-scraper
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── scraped_results.csv    # Auto-generated results (if any)
└── README.md              # Project documentation
```

---

## ⚙️ Installation

### 1️⃣ Clone this repository or download the project
```bash
git clone https://github.com/yourusername/ai-web-scraper.git
cd ai-web-scraper
```

### 2️⃣ Set up a Python environment
```bash
python -m venv venv
source venv/bin/activate       # macOS/Linux
venv\Scripts\activate        # Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Download spaCy model
```bash
python -m spacy download en_core_web_sm
```

### 5️⃣ Ensure Ollama is running locally
Install Ollama from:  
👉 [https://ollama.com/download](https://ollama.com/download)

Check it’s working:
```bash
ollama list
```

---

## ▶️ Usage

### Run the Streamlit app
```bash
streamlit run app.py
```

Then open your browser (usually at **http://localhost:8501**).

### Steps:
1. Enter a valid URL (e.g., `https://example.com/news/article`)  
2. Check or uncheck **“Run in headless mode”**  
3. Click **“Scrape & Analyze”**
4. View:
   - **Title**
   - **AI Summary (via Ollama)**
   - **Named Entities (via spaCy)**
5. Download your results as a CSV file.

---

## 🧩 How It Works

1️⃣ **Fetch Page HTML**  
   → Selenium loads the page (headless mode optional)

2️⃣ **Extract Main Content**  
   → `readability` identifies readable sections, cleaned with BeautifulSoup

3️⃣ **AI Summarization**  
   → Sends extracted text to Ollama (`llama3` model by default)  
   → Receives 5 concise bullet-point summaries

4️⃣ **Entity Extraction (NER)**  
   → spaCy identifies entities like PERSON, ORG, DATE, GPE, etc.

5️⃣ **Data Export & Display**  
   → All results stored in CSV and displayed on Streamlit UI


## ⚡ Troubleshooting

| Issue | Possible Fix |
|--------|---------------|
| `Ollama pkg failed` | Ensure Ollama app is running locally |
| `ChromeDriver not found` | `pip install webdriver-manager` or install Chrome |
| Empty summary | Some pages may block scraping or lack readable text |
| `spaCy model not found` | Run `python -m spacy download en_core_web_sm` |

---

## 🪪 License

This project is released under the **MIT License**.  
You are free to use, modify, and distribute it with attribution.

---

