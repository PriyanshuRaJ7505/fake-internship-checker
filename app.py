import streamlit as st
from checker.scorer import check_message

st.set_page_config(page_title="Fake Internship Checker", page_icon="🛡️", layout="centered")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #0f172a, #1e293b); }
h1, h2, h3, p, label { color: #f1f5f9 !important; }
.stButton button { background: #2563eb; color: white; border-radius: 10px; padding: 10px 28px; font-size: 17px; border: none; }
.stButton button:hover { background: #1d4ed8; }
</style>
""", unsafe_allow_html=True)

st.title("🛡️ Fake Internship Checker")
st.write("Paste an internship message you received on WhatsApp. The tool checks for red flags and gives a scam score.")

SAMPLES = {
    "Try a fake message": "IIT Guwahati MNC Internship! Stipend Rs 25000 per month, no interview. NSDC Skill India certificate. Limited seats, hurry! Registration fee Rs 999. Join our WhatsApp group now.",
    "Try a genuine message": "Augurs Technologies Private Limited, Gomti Nagar, Lucknow is hiring an AI/ML Developer Intern. Apply on our official website or email hr@augurs.in with your resume. Selection through interview.",
}

if "message" not in st.session_state:
    st.session_state.message = ""

col1, col2 = st.columns(2)
for col, (label, sample) in zip([col1, col2], SAMPLES.items()):
    if col.button(label):
        st.session_state.message = sample

message = st.text_area("Paste the internship message", height=180, placeholder="Paste the full message here...", key="message")

if st.button("Check Message"):
    if not message.strip():
        st.warning("Please paste a message first.")
    else:
        result = check_message(message)
        score = result["score"]
        risk = "High Risk" if score >= 60 else "Medium Risk" if score >= 35 else "Low Risk"
        col1, col2 = st.columns(2)
        col1.metric("Scam Score", f"{score} / 100")
        col2.metric("Risk Level", risk)
        st.progress(score / 100)
        if score >= 60:
            st.error(result["verdict"])
        elif score >= 35:
            st.warning(result["verdict"])
        else:
            st.success(result["verdict"])
        if result["red_flags"]:
            st.subheader("Red flags found:")
            for f in result["red_flags"]:
                st.write(f"🚩 {f['flag']} (+{f['points']})")
        else:
            st.write("No red flags found.")
        st.subheader("Safety checklist")
        st.write("- Never pay a registration or training fee for an internship.\n- Verify the company on its official website.\n- Never share your Aadhaar, bank details, or OTP.\n- Ask for an offer letter on company letterhead.")
        report = f"Fake Internship Checker Report\nScam Score: {score}/100 ({risk})\nVerdict: {result['verdict']}\nRed flags:\n" + "\n".join(f"- {f['flag']} (+{f['points']})" for f in result["red_flags"])
        st.download_button("Download Report", report, file_name="internship-check-report.txt")
        st.info("Remember: a genuine company never asks for a fee for an internship. If money is asked, stop.")
