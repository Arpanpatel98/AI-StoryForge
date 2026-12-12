"""Shared Streamlit UI pieces used by both pages."""

from __future__ import annotations

import html
from datetime import datetime
from typing import List, Tuple

import streamlit as st

from backend.config import Settings
from backend.prompt_builder import DEFAULT_LENGTH, LENGTH_GUIDE, StoryRequest
from utils.helpers import (
    extract_title,
    parse_keywords,
    random_keywords,
    reading_time_minutes,
    safe_filename,
    to_plain_text,
    word_count,
)

# Page files (paths are relative to app.py) - used for navigation links.
HOME_PAGE = "frontend/views/home.py"
HOW_PAGE = "frontend/views/how_it_works.py"

OTHER_OPTION = "✏️ Other (write your own)"
STORY_TYPES = [
    "🗺️ Adventure",          # default
    "🧚 Fairy Tale",
    "🐾 Animal Story",
    "🦉 Moral Story",
    "😂 Funny Story",
    "🚀 Space & Science",
    "🕵️ Mystery",
    "🤝 Friendship",
    "🦸 Superhero",
    "🏰 History",
    "🌙 Bedtime Story",
    OTHER_OPTION,
]
LANGUAGES = ["English", "Hindi", "Gujarati", "Marathi", "Tamil", "Spanish", "French"]


def html_block(markup: str) -> None:
    """Render raw HTML. Lines are joined so Markdown never turns indentation into a code block."""
    compact = " ".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(compact, unsafe_allow_html=True)


# ---------------------------------------------------------------- Layout
def render_navbar(on_how_page: bool) -> None:
    """Brand on the left; on the right, a single button to the *other* page."""
    brand, link = st.columns([5, 1], vertical_alignment="center")
    with brand:
        html_block('<div class="sf-brand">📜 Story<em>Forge</em></div>')
    with link:
        if on_how_page:
            st.page_link(HOME_PAGE, label="Create a story", icon="✨", use_container_width=True)
        else:
            st.page_link(HOW_PAGE, label="How it works", icon="📖", use_container_width=True)


def render_footer(settings: Settings) -> None:
    html_block(f'<div class="sf-footer">A school project made with Python, Streamlit & Google Gemini · '
               f'{html.escape(settings.app_name)} © {datetime.now().year}</div>')


# ---------------------------------------------------------------- Story form
def _surprise_me() -> None:
    st.session_state["kw_input"] = random_keywords()


def render_story_form(settings: Settings) -> Tuple[StoryRequest, bool]:
    """Draw the story form. Returns (request, write_clicked)."""
    html_block('<div class="sf-card-head"><h3>Create your story</h3>'
               '<p>Choose a type, add some ideas and let AI do the writing.</p></div>')

    choice = st.selectbox("Story type", STORY_TYPES, index=0, key="story_type")
    custom_type = ""
    if choice == OTHER_OPTION:  # only shown when 'Other' is picked
        custom_type = st.text_input("Your story type", key="custom_type",
                                    placeholder="e.g. Robot school, Underwater kingdom, Time travel")

    kw_col, btn_col = st.columns([3, 1], vertical_alignment="bottom")
    with kw_col:
        raw_keywords = st.text_input("Keywords", key="kw_input",
                                     placeholder="dragon, school trip, magic pencil",
                                     help="A few words separated by commas")
    with btn_col:
        st.button("🎲 Surprise", on_click=_surprise_me, use_container_width=True,
                  help="Fill in random keywords")
    keywords = parse_keywords(raw_keywords)
    if keywords:
        html_block('<div class="sf-chips">' + "".join(
            f'<span class="sf-chip">#{html.escape(k)}</span>' for k in keywords) + "</div>")

    characters = st.multiselect(
        "Characters (optional)", options=[], key="characters", accept_new_options=True,
        placeholder="Type a name and press Enter, e.g. Riya (a curious girl)",
        help="Add one or more characters. The first one becomes the main character.",
    )

    c1, c2 = st.columns(2)
    with c1:
        length = st.segmented_control("Length", list(LENGTH_GUIDE.keys()),
                                      default=DEFAULT_LENGTH, key="length") or DEFAULT_LENGTH
    with c2:
        language = st.selectbox("Language", LANGUAGES, key="language")

    include_moral = st.toggle("Add a moral at the end", value=True, key="include_moral")

    clicked = st.button("✨ Write my story", type="primary", use_container_width=True)

    story_type = custom_type.strip() if choice == OTHER_OPTION else choice.split(" ", 1)[1]
    request = StoryRequest(
        story_type=story_type,
        keywords=keywords,
        length=length,
        language=language,
        characters=[c.strip() for c in characters if c.strip()],
        include_moral=include_moral,
        temperature=settings.default_temperature,
    )
    return request, clicked


# ---------------------------------------------------------------- Story output
def build_story_record(text: str, req: StoryRequest) -> dict:
    now = datetime.now()
    return {"id": now.strftime("%Y%m%d%H%M%S%f"), "title": extract_title(text), "text": text,
            "story_type": req.story_type, "language": req.language}


def render_story_meta(story: dict) -> None:
    pills: List[str] = [f"📖 {word_count(story['text'])} words",
                        f"⏱️ {reading_time_minutes(story['text'])} min read",
                        f"🏷️ {story['story_type']}"]
    html_block('<div class="sf-meta">' + "".join(
        f'<span class="sf-pill">{html.escape(p)}</span>' for p in pills) + "</div>")


def render_story_actions(story: dict) -> None:
    d1, d2 = st.columns(2)
    with d1:
        st.download_button("⬇️ Download story", to_plain_text(story["text"]),
                           file_name=safe_filename(story["title"], "txt"), mime="text/plain",
                           use_container_width=True, key=f"dl_{story['id']}")
    with d2:
        if st.button("🔄 Write a new story", use_container_width=True, key=f"new_{story['id']}"):
            st.session_state["current_story"] = None
            st.rerun()
