# Simple Dark Pattern Detector

dark_patterns = [
    "limited time offer",
    "only 1 left",
    "hurry up",
    "act now",
    "last chance",
    "exclusive deal",
    "buy now",
    "don't miss out"
]

def detect_dark_pattern(text):
    text = text.lower()
    for phrase in dark_patterns:
        if phrase in text:
            return "⚠️ Dark Pattern Detected"
    return "✅ No Dark Pattern"

# User input
user_input = input("Enter website text: ")
result = detect_dark_pattern(user_input)

print(result)
