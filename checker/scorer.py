from checker.rules import RULES

def check_message(message: str) -> dict:
    text = message.lower()
    flags = []
    score = 0
    for name, points, fn in RULES:
        if fn(text):
            flags.append({"flag": name, "points": points})
            score += points
    score = min(score, 100)
    if score >= 60:
        verdict = "Very high chance this is a SCAM"
    elif score >= 35:
        verdict = "Suspicious message - verify before applying"
    elif score >= 15:
        verdict = "Be careful, some red flags found"
    else:
        verdict = "Message looks genuine, still verify the company"
    return {"score": score, "verdict": verdict, "red_flags": flags}
