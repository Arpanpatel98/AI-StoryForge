"""Page 1 — Create a story: the form on the left, ONE story card on the right."""

import streamlit as st

from backend.config import get_settings
from backend.llm_client import LLMError
from backend.story_service import generate_story_stream, validate_request
from frontend.components import (
    build_story_record,
    html_block,
    render_story_actions,
    render_story_form,
    render_story_meta,
)

settings = get_settings()
st.session_state.setdefault("current_story", None)

if not settings.has_valid_api_key:
    st.warning("No Gemini API key found. Add GEMINI_API_KEY to the .env file and refresh the page.", icon="🔑")

form_col, story_col = st.columns([2, 3], gap="large")

# ---- Left: the form
with form_col:
    with st.container(key="form_card"):
        request, clicked = render_story_form(settings)

# ---- Right: the story (one place only)
with story_col:
    current = st.session_state["current_story"]
    show_saved = True
    with st.container(key="story_box"):
        placeholder = st.empty()

    if clicked:
        problems = validate_request(request)
        if not settings.has_valid_api_key:
            problems.insert(0, "Gemini API key is missing. Add GEMINI_API_KEY to the .env file.")
        if problems:
            for p in problems:
                st.error(p)
        else:
            text = ""
            try:
                with placeholder.container():
                    with st.spinner("Writing your story…"):
                        stream = generate_story_stream(request)
                        text = next(stream)
                placeholder.markdown(text + " ▌")
                for chunk in stream:
                    text += chunk
                    placeholder.markdown(text + " ▌")
                st.session_state["current_story"] = build_story_record(text, request)
                st.rerun()
            except LLMError as exc:
                st.error(f"⚠️ {exc}")
            except StopIteration:
                st.error("⚠️ Gemini returned no text. Please try again.")
            if text:
                placeholder.markdown(text)  # keep a partial story visible after an error
                show_saved = False

    if not show_saved:
        pass
    elif current:
        with placeholder.container():
            st.markdown(current["text"])
            render_story_meta(current)
        render_story_actions(current)
    else:
        with placeholder.container():
            html_block('<div class="sf-empty"><span class="big">📜</span>'
                       '<b>Your story will appear here</b><br>'
                       'Fill in the form and press <i>Write my story</i>.</div>')
