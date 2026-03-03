# GENAI 2026 - Krikri LLM Student Playground 🚀

Welcome to the **GENAI 2026** interactive playground! This repository is designed for students to explore Prompt Engineering using the **TCREI** framework and the Krikri LLM (via OpenRouter).

## 🧩 The TCREI Framework

All projects in this playground are built around the **TCREI** framework for effective prompt engineering:

- **T: TASK** - Define exactly what you want the AI to do (verbs!).
- **C: CONTEXT & ROLE** - Assign a persona and explain the situation.
- **R: REFERENCES** - Provide examples or specific data formats.
- **E: EVALUATION** - Set constraints and success criteria.
- **I: ITERATE** - Refine your prompt based on the AI's output.

---

## 🛠️ Project Modules

The application contains several project skeletons for students to complete:

1.  **🎓 Concept Explainer**: Learn to explain complex topics to different audiences (from 5-year-olds to professors).
2.  **🎬 Guess the Movie**: Engineer a prompt that generates cryptic clues without revealing the title.
3.  **✍️ Style Mimicry**: Channel famous authors (Kavafis, Hemingway, etc.) to write about modern topics.
4.  **🧩 Crossword Clues**: Create professional-grade clues and answers for any domain.

For more advanced project ideas (Maritime, Physics, History, etc.), check out [IDEAS.md](IDEAS.md).

---

## ⚙️ Setup & Configuration

### 1. Prerequisites

- Python >= 3.12
- Streamlit
- OpenAI Python Library (v1.0+)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. API Secrets

Create a file at `.streamlit/secrets.toml` with the following format:

```toml
[LLM_CREDENTIALS]
OPENAI_API_KEY = "your_openrouter_api_key_here"
OPENAI_BASE_URL = "https://openrouter.ai/api/v1"
MODEL_NAME = "google/gemini-2.0-flash-lite-preview-02-05:free"
```

---

## ▶️ Running the App

Start the Streamlit server:

```bash
streamlit run streamlit_app.py
```

The app includes a dynamic **Configuration** sidebar where you can switch between available free models on OpenRouter in real-time.

---

## 📁 Project Structure

```
genai-2026-playground/
├── streamlit_app.py      # Main application logic & project skeletons
├── IDEAS.md              # Domain-specific project inspiration
├── requirements.txt      # Python dependencies
├── .streamlit/
│   ├── config.toml       # Streamlit configuration (hot-reload)
│   └── secrets.toml      # API keys and active model (gitignored)
└── README.md             # This file
```

---

**Learning with ❤️ in GENAI 2026**
