import os
import json
from dotenv import load_dotenv
from google import genai
from tools import get_weather, calculate, create_task, get_tasks

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """
You are an AI assistant.

Available tools:

1. get_weather(city)
2. calculate(expression)
3. create_task(task)
4. get_tasks()

Return ONLY JSON.

Examples:

{
  "tool":"get_weather",
  "arguments":{
      "city":"Hyderabad"
  }
}

{
  "tool":"calculate",
  "arguments":{
      "expression":"100*20"
  }
}

{
  "tool":"none",
  "answer":"Normal response"
}
"""


def run_agent(user_query):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
        {SYSTEM_PROMPT}

        User:
        {user_query}
        """,
    )

    text = response.text.strip()
    cleaned_text = text

    # Strip markdown code blocks if present
    if "```" in cleaned_text:
        try:
            start_idx = cleaned_text.find("```")
            # Skip the backticks and any language identifier like "json"
            newline_idx = cleaned_text.find("\n", start_idx)
            if newline_idx != -1:
                content_start = newline_idx + 1
            else:
                content_start = start_idx + 3
            
            end_idx = cleaned_text.rfind("```")
            if end_idx > content_start:
                cleaned_text = cleaned_text[content_start:end_idx].strip()
        except Exception as e:
            print(f"Error sanitizing markdown fences: {e}")

    try:
        result = json.loads(cleaned_text)

        tool = result.get("tool")

        if tool == "get_weather":
            return get_weather(result["arguments"]["city"])

        elif tool == "calculate":
            return calculate(result["arguments"]["expression"])

        elif tool == "create_task":
            return create_task(result["arguments"]["task"])

        elif tool == "get_tasks":
            return get_tasks()

        return result.get("answer")

    except Exception as e:
        print(f"JSON load failed for text: {cleaned_text}. Error: {e}")
        return text
