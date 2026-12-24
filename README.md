# Fake Internship Checker

WhatsApp par aane wale fake internship forwards ko pehchanna ka tool.
Message paste karo, tool red flags check karke scam score (0-100) deta hai.

## Kyun banaya?
Students ko roz fake internship messages aate hain - bade naam (IIT, NSDC, MNC),
bada stipend ka vaada, sirf WhatsApp link, aur fee ki mang. Ye tool unhi
red flags ko pakadta hai.

## Structure
- `app.py` - Streamlit frontend (website UI)
- `api.py` - FastAPI REST API (`POST /check`)
- `checker/rules.py` - red flag rules
- `checker/scorer.py` - score calculate karta hai
- `tests/test_checker.py` - tests

## Chalana kaise hai
```
pip install -r requirements.txt
streamlit run app.py
```
API ke liye:
```
uvicorn api:app --reload
```

## Tech
Python, Streamlit, FastAPI
