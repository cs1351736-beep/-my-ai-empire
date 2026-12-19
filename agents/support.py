def handle(task: str) -> str:
    return (
        "🎧 Customer Support Agent सक्रिय हुआ।\n\n"
        f"Customer request: {task}\n\n"
        "अगले चरण में इसमें FAQ/knowledge base, ticket tracking और जवाब का draft जोड़ेंगे। "
        "अभी यह किसी customer को message नहीं भेजता।"
    )
