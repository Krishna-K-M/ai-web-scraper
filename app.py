# app.py (all-in-one AI Web Scraper with Streamlit + Ollama)
import os
import time
import json
import requests
import pandas as pd
from typing import Dict, Any

import streamlit as st
from readability import Document
from bs4 import BeautifulSoup

# Selenium
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# spaCy
import spacy
nlp = spacy.load("en_core_web_sm")

# Ollama 
try:
    import ollama
    HAS_OLLAMA_PKG = True
except:
    HAS_OLLAMA_PKG = False

# ---------------- HELPER FUNCTIONS ---------------- #
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

def get_driver(headless=True):
    options = Options()

    # Run in headless mode
    if headless:
        options.add_argument("--headless=new")

    # Disable GPU + sandbox for stability
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Add Chrome preferences
    prefs = {
        "profile.default_content_settings": {"images": 2},  # disable images
        "profile.managed_default_content_settings": {"images": 2}
    }
    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)
    return driver


def fetch_page_html(url: str, wait: float = 2.0, headless: bool = True) -> str:
    driver = get_driver(headless=headless)
    try:
        driver.get(url)
        time.sleep(wait)
        html = driver.page_source
    finally:
        driver.quit()
    return html

def extract_main_text(html: str) -> Dict[str, str]:
    doc = Document(html)
    title = doc.short_title()
    summary_html = doc.summary(html_partial=True)
    soup = BeautifulSoup(summary_html, "html.parser")
    text = soup.get_text(separator=" ", strip=True)
    return {"title": title, "text": text}

def summarize_with_ollama(text: str, model: str = "llama3") -> str:
    prompt = (
        "Summarize the following webpage text into 5 concise bullet points.\n\n"
        f"{text[:4000]}"
    )
    if HAS_OLLAMA_PKG:
        try:
            resp = ollama.generate(model=model, prompt=prompt)
            return resp.get("response", "").strip()
        except Exception as e:
            print("Ollama pkg failed:", e)
    # fallback HTTP
    try:
        r = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": model, "prompt": prompt, "stream": False},
            timeout=60,
        )
        r.raise_for_status()
        j = r.json()
        return j.get("response", "").strip()
    except Exception as e:
        print("Ollama HTTP failed:", e)
        return ""

def extract_entities(text: str):
    doc = nlp(text)
    return [{"text": ent.text, "label": ent.label_} for ent in doc.ents]

def process_url(url: str, headless: bool = True) -> Dict[str, Any]:
    html = fetch_page_html(url, headless=headless)
    extracted = extract_main_text(html)
    text = extracted["text"]
    summary = summarize_with_ollama(text) if text else ""
    entities = extract_entities(text)
    return {"url": url, "title": extracted["title"], "summary": summary, "entities": entities}

# ---------------- STREAMLIT UI ---------------- #
st.set_page_config(page_title="AI Web Scraper", layout="wide")
st.title("🕸️ AI Web Scraper (Selenium + Ollama + Streamlit)")

url = st.text_input("Enter a URL to scrape")
headless = st.checkbox("Run in headless mode", True)

if st.button("Scrape & Analyze") and url:
    with st.spinner("Fetching and analyzing..."):
        result = process_url(url, headless=headless)
    st.success("Done!")

    st.subheader("Title")
    st.write(result["title"])

    st.subheader("Summary (Ollama)")
    st.write(result["summary"])

    st.subheader("Named Entities (spaCy)")
    st.table(result["entities"])

    # Save to CSV
    df = pd.DataFrame([{
        "url": result["url"],
        "title": result["title"],
        "summary": result["summary"],
        "entities": "; ".join([f"{e['text']}|{e['label']}" for e in result["entities"]])
    }])
    csv_path = "scraped_results.csv"
    if os.path.exists(csv_path):
        df_old = pd.read_csv(csv_path)
        df = pd.concat([df_old, df], ignore_index=True)
    df.to_csv(csv_path, index=False)
    st.download_button("Download Results CSV", data=df.to_csv(index=False), file_name="results.csv")
