from checker.scorer import check_message

def test_fake_message_high_score():
    msg = "IIT Guwahati MNC internship! Stipend Rs 25000. Limited seats, hurry! Join WhatsApp group chat.whatsapp.com/xyz. Registration fee Rs 999 pay karo."
    result = check_message(msg)
    assert result["score"] >= 60

def test_real_message_low_score():
    msg = "Augurs Technologies Private Limited is hiring AI/ML intern in Lucknow. Apply at https://www.augurs.in or email hr@augurs.in"
    result = check_message(msg)
    assert result["score"] < 35
