from app.db import SessionLocal
from app.models.interaction import Interaction


def log_interaction(data):
    print("LOGGING INTERACTION:", data)

    db = SessionLocal()

    try:
        interaction = Interaction(
            hcp_name=data.get("hcp_name"),
            interaction_type=data.get("interaction_type"),
            summary=data.get("summary"),
            sentiment=data.get("sentiment"),
            follow_up=data.get("follow_up"),
        )

        db.add(interaction)
        db.commit()
        db.refresh(interaction)

        return {"status": "saved", "id": interaction.id}

    except Exception as e:
        print("DB ERROR:", str(e))
        db.rollback()
        return {"status": "error"}

    finally:
        db.close()

# TOOL 2: Analyze Sentiment (already exists)
def analyze_sentiment(text):
    text = text.lower()

    if "interest" in text or "positive" in text:
        return "positive"
    elif "not interested" in text or "negative" in text:
        return "negative"
    return "neutral"


# TOOL 3: Edit Interaction (MANDATORY)
def edit_interaction(data, updates):
    print("EDITING INTERACTION")

    for key, value in updates.items():
        if key in data:
            data[key] = value

    return data


# TOOL 4: Classify Interaction Type
def classify_interaction_type(text):
    text = text.lower()

    if "call" in text:
        return "Call"
    elif "visit" in text:
        return "Visit"
    return "Meeting"


# TOOL 5: Suggest Follow-up Action
def suggest_followup_action(text):
    text = text.lower()

    if "interest" in text or "interested" in text:
        return "Schedule follow-up meeting"
    elif "not interested" in text:
        return "Send additional information"
    return "No action needed"