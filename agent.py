from google import genai
from google.genai import types

from config import GEMINI_API_KEY, MODEL
from prompts import SYSTEM_PROMPT

from tools import (
    add_expense,
    list_expenses,
    get_total,
    category_total,
    highest_expense,
    delete_last_expense,
    clear_all_expenses,
    expense_summary,
)

client = genai.Client(api_key=GEMINI_API_KEY)


TOOLS = [
    add_expense,
    list_expenses,
    get_total,
    category_total,
    highest_expense,
    delete_last_expense,
    clear_all_expenses,
    expense_summary,
]


def agent(user_message: str) -> str:
    """
    Main AI Agent
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            tools=TOOLS,
            temperature=0.2,
        ),
    )

    return response.text