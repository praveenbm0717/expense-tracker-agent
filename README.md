# 💰 Smart Expense Tracker AI

A simple AI-powered expense tracker with a chat interface. Tell it what you spent in plain English — "I spent ₹500 on food" — and it logs it, tracks totals, and answers questions about your spending. Built with **Streamlit** for the UI and **Google Gemini** (function calling) as the agent brain.

![Screenshot](assets/screenshot.png)

## ✨ Features

- **Chat-based expense logging** — no forms, just type naturally
- **AI agent with tool calling** — Gemini decides which action to take based on what you say
- **Live dashboard** — total spend, today's spend, this month's spend, highest expense, transaction count
- **Recent expenses table**
- **Local JSON storage** — no database setup needed

## 🛠 How it works

Your message goes to a Gemini model (`agent.py`) that has 8 tools available (`tools.py`). Based on the system prompt in `prompts.py`, Gemini decides which tool fits your request and calls it. All expenses are stored in `expenses.json` via `database.py`.

| You say | Tool used |
|---|---|
| "I spent ₹500 on food" | `add_expense` |
| "Show my expenses" | `list_expenses` |
| "How much have I spent?" | `get_total` |
| "How much on Food?" | `category_total` |
| "What's my biggest expense?" | `highest_expense` |
| "Delete the last one" | `delete_last_expense` |
| "Clear everything" | `clear_all_expenses` |
| "Give me a summary" | `expense_summary` |

## 📂 Project structure

```
expense-tracker-agent/
├── app.py            # Streamlit UI (dashboard + chat)
├── agent.py           # Gemini client + agent logic
├── tools.py           # The 8 tools the agent can call
├── prompts.py          # System prompt / agent rules
├── database.py          # JSON read/write + dashboard stats
├── config.py           # Env vars, model name, file paths
├── main.py             # CLI version (terminal chat, no UI)
├── requirements.txt
└── .env               # Your API key (not committed)
```

## 🚀 Setup

**1. Clone and enter the project**
```bash
git clone <your-repo-url>
cd expense-tracker-agent
```

**2. Create a virtual environment (recommended)**
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Add your Gemini API key**

Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_key_here
```
Get a free key from [Google AI Studio](https://aistudio.google.com/apikey).

**5. Run the app**
```bash
streamlit run app.py
```

Or use the terminal-only version:
```bash
python main.py
```

## ⚙️ Configuration

Edit `config.py` to change:
- `MODEL` — which Gemini model to use
- `DATABASE_FILE` — where expenses are stored (default: `expenses.json`)

## 🧪 Testing

- `check_import.py` — sanity-checks that `database.py` imports and runs correctly
- `test.py` — tries a list of Gemini model names against your API key and reports which ones work (useful if you get a "model not found" error)

## 📌 Notes

- Expenses are stored locally in `expenses.json` (auto-created on first use) — no external database needed.
- `.env` holds your API key. **Never commit this file** — make sure it's in `.gitignore`.
- If a Gemini model in `config.py` stops working (models get deprecated), run `python test.py` to see which current model names respond, then update `MODEL` in `config.py`.

## 🗺 Roadmap ideas

- Edit/update an existing expense
- Export expenses to CSV
- Monthly spending charts in the dashboard
- Multi-user support

## 📄 License

MIT — use it, break it, improve it.
