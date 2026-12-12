"""StoryForge — entry point. Run with:  streamlit run app.py

Sets up the page, shared styles and the navigation between the two pages:
  1. Create a story (frontend/views/home.py)
  2. How it works   (frontend/views/how_it_works.py)
"""

import streamlit as st

from backend.config import get_settings
from frontend.components import HOME_PAGE, HOW_PAGE, render_footer, render_navbar
from frontend.styles import inject_css

st.set_page_config(page_title="StoryForge · AI Story Generator", page_icon="📜", layout="wide")

home = st.Page(HOME_PAGE, title="Create a story", icon="✨", default=True)
how = st.Page(HOW_PAGE, title="How it works", icon="📖", url_path="how-it-works")
pages = [home, how]
current_page = st.navigation(pages, position="hidden")  # we draw our own top bar instead

inject_css()
render_navbar(on_how_page=current_page.url_path == how.url_path)
current_page.run()
render_footer(get_settings())
