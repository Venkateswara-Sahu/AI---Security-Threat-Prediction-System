from transformers import pipeline

_summarizer = None

def get_summarizer():
    global _summarizer
    if _summarizer is None:
        _summarizer = pipeline("summarization", model="sshleifer/distilbart-cnn-12-6")
    return _summarizer

def summarize_incident(label: str, confidence: float, source: str) -> tuple[str, str]:
    text = (f"Detected a safety violation: {label.replace('_',' ')} with confidence "
            f"{confidence:.2f} at source {source}. Recommend immediate corrective action.")
    s = get_summarizer()
    summary = s(text, max_length=40, min_length=10, do_sample=False)[0]["summary_text"]
    action = {
        "no_helmet": "Ask worker to wear helmet; log reminder.",
        "no_vest":   "Provide reflective vest and restrict area access.",
        "no_gloves": "Provide gloves and pause hazardous handling.",
    }.get(label, "Notify supervisor and record compliance check.")
    return summary, action
