import re

def analyze_chat(chat):

    chat_lower = chat.lower()
    lines = chat_lower.split("\n")

    threat_keywords = [
        "leak", "expose", "viral", "circulate",
        "send to family", "tag your friends",
        "reputation ruined", "life is ruined",
        "last warning", "i recorded you",
        "i have your photos", "i have your video"
    ]

    sexual_coercion_keywords = [
        "send nudes", "send nude", "send naked",
        "show body", "video call now",
        "do something sexual", "sexual favour",
        "strip", "private pics"
    ]

    ai_fake_keywords = [
        "deepfake", "fake nude", "generate nude",
        "ai image", "edited image", "photoshop"
    ]

    payment_keywords = [
        "pay", "transfer", "send money",
        "upi", "google pay", "phonepe",
        "crypto", "usdt", "bitcoin", "wallet"
    ]

    urgency_keywords = [
        "right now", "immediately",
        "minutes left", "last chance"
    ]

    detected_threats = []
    severity_score = 0

    for line in lines:

        if any(k in line for k in threat_keywords):
            detected_threats.append(line)
            severity_score += 3

        if any(k in line for k in sexual_coercion_keywords):
            detected_threats.append(line)
            severity_score += 3

        if any(k in line for k in ai_fake_keywords):
            detected_threats.append(line)
            severity_score += 4

        if any(k in line for k in payment_keywords):
            detected_threats.append(line)
            severity_score += 2

        if any(k in line for k in urgency_keywords):
            detected_threats.append(line)
            severity_score += 2

    amount_pattern = r'\b\d{4,}\b|\b\d{1,3}(?:,\d{3})+\b'
    amounts = re.findall(amount_pattern, chat_lower)

    if len(amounts) >= 1:
        severity_score += 2

    if len(amounts) >= 2:
        severity_score += 2

    if severity_score == 0:
        level = "Low Risk"
    elif severity_score <= 5:
        level = "Moderate Risk"
    elif severity_score <= 10:
        level = "High Risk"
    else:
        level = "Critical Risk - Sextortion / Digital Blackmail"

    return level, severity_score, detected_threats