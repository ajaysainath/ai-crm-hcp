# 🚀 AI CRM HCP Interaction System  
### *LangGraph Powered Intelligent CRM*

---

## 📌 Overview

An AI-powered CRM system that transforms how field representatives log Healthcare Professional (HCP) interactions.

Instead of filling forms manually, users simply describe the interaction in natural language. The system extracts structured data, analyzes sentiment, suggests follow-ups, and stores everything automatically.

Built using **LangGraph**, this system demonstrates how AI can orchestrate real-world workflows.

---

## ✨ Key Highlights

- 🧠 AI-driven interaction extraction from raw text  
- 😊 Sentiment classification (Positive, Neutral, Negative)  
- 📌 Smart follow-up recommendations  
- 📝 Auto-filled structured CRM form  
- 📊 Interaction history with edit support  
- 🔁 Real-time UI updates  
- 🎨 Clean SaaS-style dashboard UI  

---

## 🏗️ Tech Stack

### 💻 Frontend
- React.js  
- Redux Toolkit  
- Material UI  

### ⚙️ Backend
- FastAPI  
- SQLAlchemy  
- SQLite  

### 🤖 AI Layer
- LangGraph  
- LLM (Groq / OpenAI compatible)

---

## ⚙️ System Flow

```text
User Input (Natural Language)
        ↓
LangGraph Execution Graph
        ↓
Extract → Sentiment → Follow-up → Log
        ↓
Structured Output → UI + Database
```

---

## 🧠 LangGraph Workflow

- **Extract Node** → Extracts HCP name, interaction type, summary  
- **Sentiment Node** → Determines sentiment  
- **Follow-up Node** → Suggests next steps  
- **Log Node** → Stores data in database  
- **Response Node** → Sends output to frontend  

---

## 🛠️ AI Tools Implemented

| Tool | Purpose |
|------|--------|
| Log Interaction | Save structured data |
| Edit Interaction | Update records |
| Sentiment Analysis | Classify interaction tone |
| Follow-up Generator | Suggest next steps |
| Fetch History | Retrieve past interactions |

---

## 🖥️ UI Features

- Sidebar with icons  
- Top navbar with profile  
- AI chat with message bubbles  
- Auto-filled interaction form  
- Interaction history cards  
- Edit interaction feature  
- Light/Dark mode toggle  

---

## 🚀 Getting Started

### 1. Clone Repository

```bash
git clone https://github.com/your-username/ai-crm-hcp.git
cd ai-crm-hcp
```

---

### 2. Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs at:  
http://127.0.0.1:8000

---

### 3. Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs at:  
http://localhost:3000

---

## 📌 Example

### Input

```text
Met Dr. Sharma, discussed diabetes medicine, positive response, follow-up next week
```

### Output

```json
{
  "hcp_name": "Dr. Sharma",
  "interaction_type": "Discussion",
  "sentiment": "Positive",
  "follow_up": "Schedule follow-up meeting",
  "summary": "Diabetes medicine discussion"
}
```

---

## 🎥 Demo

The demo video showcases:

- AI chat interaction  
- Auto form filling  
- Interaction saving  
- Editing interactions  
- Full LangGraph workflow  

---

## 🧠 What I Learned

- Designing AI workflows using LangGraph  
- Building modular AI pipelines  
- Connecting frontend with AI systems  
- Structuring real-world AI applications  

---

## 📄 License

For educational and assignment use only.

---

## 👤 Author

**Ajay Sainath**  
📧 ajaysainath1809@gmail.com  
🔗 https://github.com/ajaysainath  

---

## 🔥 Final Thought

This project shows how AI can evolve from simple chat interfaces into structured systems that power real-world business applications.
