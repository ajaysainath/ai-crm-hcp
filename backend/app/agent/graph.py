from langgraph.graph import StateGraph
from app.services.llm_service import extract_data_from_text
from app.agent.tools import log_interaction, analyze_sentiment
import re
from typing import TypedDict

class AgentState(TypedDict):
    input: str
    data: dict


# 🔹 Step 1: Extract using LLM

def extract_node(state):
    user_input = state.get("input", "")

    try:
        extracted = extract_data_from_text(user_input)
    except Exception as e:
        print("EXTRACTION ERROR:", str(e))
        extracted = {
            "hcp_name": "Unknown",
            "interaction_type": "Meeting",
            "summary": user_input,
            "sentiment": "neutral"
        }

    # better doctor extraction
    match = re.search(r"(dr\.?\s+[a-z]+(?:\s+[a-z]+)*)", user_input, re.IGNORECASE)
    if match:
        extracted["hcp_name"] = match.group().title()

    extracted.setdefault("hcp_name", "Unknown")
    extracted.setdefault("interaction_type", "Meeting")
    extracted.setdefault("summary", user_input)
    extracted.setdefault("sentiment", "neutral")

    print("INPUT INSIDE GRAPH:", user_input)
    print("EXTRACTED:", extracted)

    state["data"] = extracted
    return state

# 🔹 Step 2: Improve sentiment using tool
def sentiment_node(state):
    # 🔒 Ensure data exists
    if "data" not in state or state["data"] is None:
        print("ERROR: data missing before sentiment_node")
        state["data"] = {
            "hcp_name": "Unknown",
            "interaction_type": "Meeting",
            "summary": state.get("input", ""),
            "sentiment": "neutral"
        }

    data = state["data"]
    text = data.get("summary", "")

    # 🔥 Only update if missing or weak
    if not data.get("sentiment") or data["sentiment"].lower() in ["unknown", ""]:
        try:
            sentiment = analyze_sentiment(text)
            if sentiment:
                data["sentiment"] = sentiment
        except Exception as e:
            print("SENTIMENT ERROR:", str(e))

    state["data"] = data
    return state
# 🔹 Step 3: Log interaction
def log_node(state):
    data = state.get("data")

    if data is None:
        print("WARNING: data is None at log_node")
        data = {}

    print("DATA ENTERING LOG NODE:", data)

    try:
        log_interaction(data)
    except Exception as e:
        print("LOG ERROR:", str(e))

    # always preserve data
    state["data"] = data

    print("FINAL DATA BEFORE RETURN:", state.get("data"))

    return state
# 🔹 Build graph
def build_graph():
    graph = StateGraph(AgentState)

    graph.add_node("extract", extract_node)
    graph.add_node("sentiment", sentiment_node)
    graph.add_node("classify", classify_node)
    graph.add_node("followup", followup_node)
    graph.add_node("log", log_node)

    graph.set_entry_point("extract")

    graph.add_edge("extract", "sentiment")
    graph.add_edge("sentiment", "classify")
    graph.add_edge("classify", "followup")
    graph.add_edge("followup", "log")

    graph.set_finish_point("log")

    return graph.compile()

# 🔹 Step 3: Classify interaction type
def classify_node(state):
    data = state.get("data", {})

    text = data.get("summary", "")

    # 🔥 ONLY set if missing or generic
    if not data.get("interaction_type") or data["interaction_type"] == "Meeting":
        from app.agent.tools import classify_interaction_type
        data["interaction_type"] = classify_interaction_type(text)

    state["data"] = data
    return state

# 🔹 Step 4: Suggest follow-up
def followup_node(state):
    data = state.get("data", {})

    # 🔥 use original user input, not summary
    text = state.get("input", "")

    from app.agent.tools import suggest_followup_action
    data["follow_up"] = suggest_followup_action(text)

    state["data"] = data
    return state