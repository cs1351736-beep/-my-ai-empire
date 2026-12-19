def handle(task: str) -> str:
    return (
        "💻 Coding Agent सक्रिय हुआ।\n\n"
        f"आपका task: {task}\n\n"
        "अगले चरण में इसमें website planning, HTML/CSS/JavaScript या React code generation, "
        "project files और सुरक्षित testing जोड़ेंगे। अभी इसने कोई code execute या website deploy नहीं की है।"
    )
