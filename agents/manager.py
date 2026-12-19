def choose_agent(task: str) -> str:
    """Simple keyword router. We will replace this with an AI-powered manager later."""
    text = task.lower()

    if any(word in text for word in ["website", "web app", "html", "css", "javascript", "code", "coding", "bug", "python"]):
        return "coding"
    if any(word in text for word in ["customer", "support", "complaint", "refund", "order", "ग्राहक", "शिकायत"]):
        return "support"
    if any(word in text for word in ["research", "रिसर्च", "खोज", "रिपोर्ट", "जानकारी", "अध्ययन"]):
        return "research"

    return "general"
