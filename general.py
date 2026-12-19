def handle(task: str) -> str:
    return (
        "🤖 General Assistant सक्रिय हुआ।\n\n"
        f"आपका task: {task}\n\n"
        "Master Agent ने अभी किसी specialist category की पहचान नहीं की। "
        "अगले चरण में AI-based planning और multi-agent delegation जोड़ेंगे।"
    )
