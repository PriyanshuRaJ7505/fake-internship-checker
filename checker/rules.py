import re

# Har rule: (naam, points, check function)
# Message mein red flag mile to points judte hain.

FEE_WORDS = ["registration fee", "training fee", "pay rs", "pay ₹", "deposit", "security amount", "charges apply", "fee hai", "paise lagega"]
BIG_NAMES = ["iit", "nsdc", "skill india", "google", "microsoft", "amazon", "mnc"]
PRESSURE_WORDS = ["limited seats", "hurry", "last chance", "apply now", "sirf aaj", "jaldi karo", "only few seats"]

def check_fee(text):
    return any(w in text for w in FEE_WORDS)

def check_big_name(text):
    return any(w in text for w in BIG_NAMES)

def check_whatsapp_only(text):
    has_whatsapp = "whatsapp" in text or "wa.me" in text or "chat.whatsapp" in text
    has_website = bool(re.search(r"https?://(?!chat\.whatsapp|wa\.me)[a-z0-9.-]+\.[a-z]{2,}", text))
    return has_whatsapp and not has_website

def check_big_stipend(text):
    amounts = re.findall(r"(?:₹|rs\.?|inr)\s*([0-9,]{4,})", text)
    for a in amounts:
        try:
            if int(a.replace(",", "")) >= 15000:
                return True
        except ValueError:
            pass
    return False

def check_no_company(text):
    company_words = ["pvt", "private limited", "ltd", "technologies", "solutions", "company", "labs", "ventures"]
    return not any(w in text for w in company_words)

def check_pressure(text):
    return any(w in text for w in PRESSURE_WORDS)

def check_no_email(text):
    return "@" not in text

RULES = [
    ("Asks for a fee / payment", 30, check_fee),
    ("Uses big names (IIT/NSDC/MNC)", 20, check_big_name),
    ("Only a WhatsApp link, no official website", 20, check_whatsapp_only),
    ("High stipend promised without selection", 15, check_big_stipend),
    ("Company name not clearly mentioned", 10, check_no_company),
    ("Pressure tactics (hurry / limited seats)", 10, check_pressure),
    ("No official email provided", 5, check_no_email),
]
