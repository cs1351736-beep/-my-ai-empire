def handle(task: str) -> str:
    return (
        "🔎 Research Agent सक्रिय हुआ।\n\n"
        f"आपका task: {task}\n\n"
        "अगले चरण में इसमें web search, source citations और report generation जोड़ेंगे। "
        "अभी यह केवल demo response है; इसने internet पर खोज नहीं की है।"
    )
