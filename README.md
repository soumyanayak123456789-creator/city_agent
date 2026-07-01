# 🛠️ Tools & Agents — LangChain + Mistral AI

A small collection of experiments in building **LLM tool-calling agents** with
[LangChain](https://python.langchain.com/) and [Mistral AI](https://mistral.ai/).
The project shows how to define tools, bind them to a model, let the model decide
when to call them, and feed the results back into the conversation.

The headline example is a **City Intelligence System** — an interactive agent that
can fetch live weather and the latest news for any city, asking for your
confirmation before every tool call.

---

## 📁 Project structure

| File | What it does |
|------|--------------|
| **`autoagent1.py`** | Interactive **City Intelligence System**. A chat loop where the LLM decides whether to call the `get_weather` (OpenWeather) or `get_news` (Tavily) tools, and asks the user to confirm (`yes/no`) before each tool runs. Type `exit` to quit. |
| **`tools2.py`** | End-to-end demo of the **full tool-calling cycle**: bind a `search` tool, let the model request it, run the tool, append the `ToolMessage` back to history, and get a final summarized answer. |
| **`tools1.py`** | Minimal **LCEL chain** (`prompt \| llm \| parser`) that pulls news with `TavilySearchResults` and summarizes it into bullet points. A good starting point before adding tool calling. |

---

## ⚙️ How it works

- **LLM:** `mistral-small-2506` via `langchain_mistralai.ChatMistralAI`.
- **Tools:** defined with the `@tool` decorator and bound with `llm.bind_tools([...])`.
- **Weather:** live data from the OpenWeather API (temperature converted from Kelvin to Celsius).
- **News / search:** live results from the Tavily Search API.
- **Human-in-the-loop:** `autoagent1.py` confirms with the user before executing any tool call.

---

## 🚀 Getting started

### 1. Clone the repo

```bash
git clone https://github.com/soumyanayak123456789-creator/city_agent.git
cd city_agent
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API keys

Copy `.env.example` to `.env` and add your keys:

```bash
cp .env.example .env
```

```env
MISTRAL_API_KEY=your_mistral_api_key_here
OPENWEATHER_API_KEY=your_openweather_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

> ⚠️ **Never commit your `.env` file.** It is already listed in `.gitignore`.

Get your keys here:
- **Mistral AI:** https://console.mistral.ai/
- **OpenWeather:** https://openweathermap.org/api
- **Tavily:** https://tavily.com/

---

## ▶️ Running

```bash
# Interactive City Intelligence agent
python autoagent1.py

# Full tool-calling cycle demo
python tools2.py

# Simple summarization chain
python tools1.py
```

### Example session (`autoagent1.py`)

```
-------------------------Welcome to City Intelligence System-------------------------
-------------------------type 'exit' to exit------------------------------
You: what's the weather in Delhi?
Do you want to use get_weather? (yes/no) yes
The temperature in Delhi is 34.2 degrees Celsius and the weather is clear sky
```

---

## 📦 Dependencies

- `langchain`, `langchain-core`, `langchain-community`, `langchain-mistralai`
- `tavily-python`
- `requests`
- `python-dotenv`
- `rich`

See [`requirements.txt`](requirements.txt) for the full list.

---

## 📝 Notes

- Requires **Python 3.9+**.
- All three scripts load environment variables from a local `.env` file via `python-dotenv`.
- These are learning/demo scripts — feel free to fork and extend them with more tools.

---

## 📄 License

Add a license of your choice (e.g. [MIT](https://choosealicense.com/licenses/mit/)) before publishing.
