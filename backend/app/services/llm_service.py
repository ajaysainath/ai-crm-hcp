from groq import Groq
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def extract_data_from_text(text):
    prompt = f"""
Extract structured CRM data strictly from the given text.

Text:
{text}

Rules:
- Use ONLY the given text
- Do NOT invent names
- Do NOT use examples like "Dr. Smith"
- If doctor name exists, extract it exactly
- If not found, return "Unknown"

Return ONLY JSON:
{{
  "hcp_name": "",
  "interaction_type": "",
  "summary": "",
  "sentiment": ""
}}
"""

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )

        content = response.choices[0].message.content.strip()
        print("RAW LLM OUTPUT:\n", content)

        # extract JSON safely
        match = re.search(r"\{[\s\S]*\}", content)

        if not match:
            raise ValueError("No JSON found in LLM response")

        json_str = match.group()
        data = json.loads(json_str)

        # ensure fields exist
        data.setdefault("hcp_name", "Unknown")
        data.setdefault("interaction_type", "Meeting")
        data.setdefault("summary", text)
        data.setdefault("sentiment", "neutral")

        return data

    except Exception as e:
        print("LLM ERROR:", str(e))

        # strong fallback with doctor extraction
        match_name = re.search(r"(dr\.?\s+[a-z]+(?:\s+[a-z]+)*)", text, re.IGNORECASE)

        return {
            "hcp_name": match_name.group().title() if match_name else "Unknown",
            "interaction_type": "Meeting",
            "summary": text,
            "sentiment": "neutral"
        }