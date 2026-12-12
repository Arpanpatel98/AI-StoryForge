# 📜 StoryForge: AI Story Generator (School Project)

StoryForge is a simple Streamlit web app that writes original stories for school students using
**Google Gemini**. Pick a story type, add a few keywords, choose a length, and the story appears
on screen word by word.

The app has **two pages**. The top-right button always takes you to the other page
("📖 How it works" on the home page, "✨ Create a story" on the How it works page):

| Page | What it does |
|---|---|
| ✨ **Create a story** (home) | Form on the left, **one** story card on the right (full-width layout) |
| 📖 **How it works** | A scroll-through explanation of the project (idea, features, steps, behind the scenes, technology, code structure, future ideas). You can present it instead of making slides |

---

## ✨ Features

- **Story type dropdown** with 12 student-friendly types. **Adventure** is the default.
  Pick **"✏️ Other (write your own)"** and a textbox appears where you can type any story type.
  The textbox **only shows when "Other" is selected**.
- **Keywords:** comma-separated words that are woven into the story. They're shown as chips under the box.
  **🎲 Surprise me** fills in random keywords.
- **Length:** Short (~200), Medium (~400, the default) or Long (~700 words).
- **Characters (optional):** add one or more characters. Type a name, press Enter, and repeat.
  The first one becomes the main character.
- **Language:** English, Hindi, Gujarati, Marathi, Tamil, Spanish or French.
- **Add a moral at the end** is **on by default**.
- **Student-safe prompts:** simple vocabulary and age-appropriate content (8 to 14 years).
- **Live streaming:** the story appears as Gemini writes it, then shows the word count and reading time.
- **Download** the story as a `.txt` file, or start again with **Write a new story**.

---

## 🗂️ Project structure

```
StoryForge/
├── app.py                      # Entry point: wide page setup, top bar, footer
├── backend/                    # The "brain": talks to the AI (no Streamlit code here)
│   ├── __init__.py
│   ├── config.py               # Loads settings from .env
│   ├── llm_client.py           # Gemini SDK wrapper (streaming + readable errors)
│   ├── prompt_builder.py       # StoryRequest, system instruction, prompt template
│   └── story_service.py        # Checks the request, then generates the story
├── frontend/                   # Everything you see
│   ├── __init__.py
│   ├── styles.py               # Custom CSS theme
│   ├── components.py           # Shared pieces: navbar, story form, story actions, footer
│   └── views/
│       ├── home.py             # Page 1: Create a story
│       └── how_it_works.py     # Page 2: How it works (presentation-style)
├── utils/
│   ├── __init__.py
│   └── helpers.py              # Keyword parsing, word count, title, file-name helpers
├── .streamlit/config.toml      # Dark theme, server settings, minimal toolbar (no Deploy button)
├── .env                        # Your API key and settings (NOT shared / committed)
├── .env.example                # Template for .env
├── .gitignore
├── requirements.txt
└── README.md
```

### File-by-file details

#### `app.py`
The starting point. It sets the page title and the **wide** (full-width) layout, registers the two
pages with `st.navigation` (the built-in sidebar is hidden), adds the CSS, and draws the top bar:
the StoryForge brand on the left and a single button to the *other* page on the right. Then it runs the
selected page and draws the footer.

#### `backend/config.py`
Loads `.env` with `python-dotenv` and re-reads it on every page refresh. It provides a `Settings`
object (`gemini_api_key`, `gemini_model`, `default_temperature`, `max_output_tokens`, `app_name`).
`has_valid_api_key` returns False for an empty key or the placeholder value.

#### `backend/llm_client.py`
`GeminiClient` wraps the official `google-genai` SDK. `stream()` yields text chunks as they arrive
and `generate()` returns the whole text. Errors become a readable `LLMError` (wrong key, quota,
retired model with the model Gemini suggests instead, safety block).

#### `backend/prompt_builder.py`
- `StoryRequest`: the user's choices (type, keywords, length, language, a `characters` list, `include_moral` on by default), with student-friendly defaults (readers aged 8 to 14, a fun and warm tone).
- `LENGTH_GUIDE`: Short / Medium / Long mapped to word counts.
- `SYSTEM_INSTRUCTION`: how Gemini should write (title as `# H1`, use every keyword, simple words, age-appropriate content).
- `build_user_prompt()`: turns the request into the prompt text.

#### `backend/story_service.py`
`validate_request()` checks the input (story type present, at most 12 keywords, at most 6 characters of up to 60 characters each).
`generate_story_stream()` builds the prompt and streams from Gemini, reusing one client.
`generate_story()` is the non-streaming version.

#### `frontend/styles.py`
`inject_css()` adds the custom look: full-width container, fonts, gradient background, form card,
story card, page-link pills and the slide / flow-diagram styles used on "How it works".

#### `frontend/components.py`
- `STORY_TYPES` (the first item, Adventure, is the default), `OTHER_OPTION`, `LANGUAGES`.
- `render_navbar(on_how_page)`: shows the brand and one button that links to the other page. `render_footer()`.
- `render_story_form()`: the "Create your story" card with Story type (plus the "Other" textbox),
  Keywords with 🎲 Surprise, Characters (a multiselect where you can type new names), Length,
  Language and the Moral toggle. It deliberately does **not** use `st.form`, so the "Other" textbox
  appears instantly. Returns `(StoryRequest, clicked)`.
- `build_story_record()`, `render_story_meta()`, `render_story_actions()`: the story's stats,
  the download button and "Write a new story".
- `html_block()`: renders custom HTML safely.

#### `frontend/views/home.py`
Page 1: two columns. On the left is the form card; on the right is the single story card, which shows a
placeholder until you write a story. The story streams into that card and is kept in
`st.session_state` so it stays on screen. Download and "Write a new story" buttons sit under it.

#### `frontend/views/how_it_works.py`
Page 2: seven numbered "slides" you can scroll through: The idea → Features ("A writing room
that never runs dry") → How to use it → Behind the scenes (flow diagram plus an example prompt) →
Technology used → Inside the code → What's next. It ends with a "Write a story now" button.
Edit the text here to make it your own.

#### `utils/helpers.py`
Plain Python helpers: `parse_keywords`, `random_keywords`, `word_count`, `reading_time_minutes`,
`extract_title`, `to_plain_text`, `safe_filename`.

#### `.env` / `.env.example`
| Variable | Purpose | Default |
|---|---|---|
| `GEMINI_API_KEY` | Your Google AI Studio API key (**required**) | — |
| `GEMINI_MODEL` | Gemini model name | `gemini-3.5-flash-lite` |
| `DEFAULT_TEMPERATURE` | Creativity (0.0 to 2.0) | `0.9` |
| `MAX_OUTPUT_TOKENS` | Maximum output tokens per story | `8192` |
| `APP_NAME` | Name shown in the footer | `StoryForge` |

#### `requirements.txt`
`streamlit` (version 1.40 or later), `google-genai` and `python-dotenv`.

---

## 🚀 Setup

**Requirements:** Python 3.9 or later.

```bash
cd "D:\AI Projects\StoryForge"

python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt

# Put your key in .env (on a new computer, copy .env.example to .env first)
# Get a key at https://aistudio.google.com/app/apikey

streamlit run app.py
```

Open **http://localhost:8501**.

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---|---|
| "No Gemini API key found" | Set `GEMINI_API_KEY` in `.env`, save, then refresh the page |
| "Model not available for your API key" | Set `GEMINI_MODEL` in `.env` to the model named in the message |
| "Gemini rejected the API key" | Create a new key in Google AI Studio |
| Quota / rate limit message | Wait a minute and try again |
| `ModuleNotFoundError` | Activate `.venv` and run `pip install -r requirements.txt` |

## 🧩 Customising

- Add or remove story types and languages at the top of `frontend/components.py`.
- Change how stories are written in `backend/prompt_builder.py`.
- Edit the presentation text in `frontend/views/how_it_works.py`.
