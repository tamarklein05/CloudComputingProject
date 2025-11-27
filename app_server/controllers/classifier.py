# app/classifier.py

import json
from pathlib import Path
from transformers import pipeline

# Candidate labels
CANDIDATE_LABELS = ["technology", "politics", "sports", "health", "business", "entertainment", "science"]

MODEL_NAME = "valhalla/distilbart-mnli-12-1"
MODEL_CACHE_DIR = Path("./models/hf_cache")

classifier = pipeline(
    "zero-shot-classification",
    model=MODEL_NAME,
    tokenizer=MODEL_NAME,
    device=-1,
)

def classify_article(article: dict):
    """
    Receives a minimal article dict with 'content' and 'publishedAt',
    classifies it locally with HuggingFace zero-shot, returns the article with topic.
    """
    text_to_classify = article.get("content", "")
    published_at = article.get("publishedAt", "")
    comments = article.get("comments", "")

    if not text_to_classify:
        return {"status": "error", "message": "No content to classify."}

    try:
        # סיווג באמצעות המודל המקומי
        result = classifier(
            text_to_classify,
            candidate_labels=CANDIDATE_LABELS,
            multi_label=False
        )

        top_label = result["labels"][0]

        minimal_json = {
            "publishedAt": published_at,
            "content": text_to_classify,
            "topic": top_label,
            "comments": comments
        }

        # שמירה לאפשרות בדיקה
        with open("article_classified_full.json", "w", encoding="utf-8") as f:
            json.dump(minimal_json, f, ensure_ascii=False, indent=2)

        return {"status": "success", "article": minimal_json}

    except Exception as e:
        return {"status": "error", "message": str(e)}
