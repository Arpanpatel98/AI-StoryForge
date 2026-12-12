"""Page 2 — How it works: a scroll-through explanation that can replace a slide presentation."""

import streamlit as st

from frontend.components import HOME_PAGE, html_block


def slide(number: str, eyebrow: str, title: str, body: str) -> None:
    """One 'presentation slide' section."""
    html_block(f"""
    <section class="sf-slide">
      <div class="sf-slide-num">{number}</div>
      <div class="sf-eyebrow">{eyebrow}</div>
      <h2 class="sf-h2">{title}</h2>
      {body}
    </section>
    """)


# ---- Cover
html_block("""
<div class="sf-hero">
  <div class="sf-orb o1"></div><div class="sf-orb o2"></div><div class="sf-orb o3"></div>
  <span class="sf-badge">📖 PROJECT OVERVIEW</span>
  <div class="sf-title">How Story<em>Forge</em> works</div>
  <p class="sf-sub">A quick tour of the project. Scroll down like a presentation 👇</p>
</div>
""")

# ---- 01 The idea
slide("01", "The idea", "Every great story starts with a few words", """
<p class="sf-lead">Starting a story from a blank page is hard. <b>StoryForge</b> is an AI story generator:
you bring a few ideas (a story type and some keywords) and Artificial Intelligence turns them into a
complete, original story in a few seconds.</p>
<div class="sf-quote">“You give the ideas. The AI does the writing.”</div>
""")

# ---- 02 Features
slide("02", "Features", "A writing room that never runs dry", """
<div class="sf-grid">
  <div class="sf-card"><div class="ic">🔑</div><h4>Keyword magic</h4><p>Every keyword you type is woven into the story.</p></div>
  <div class="sf-card"><div class="ic">📚</div><h4>12 story types</h4><p>Adventure, Fairy Tale, Space & Science and more, or write your own with “Other”.</p></div>
  <div class="sf-card"><div class="ic">🌐</div><h4>Many languages</h4><p>Stories in English, Hindi, Gujarati, Marathi, Tamil, Spanish or French.</p></div>
  <div class="sf-card"><div class="ic">⬇️</div><h4>Save & share</h4><p>Download any story as a text file to print or share with your class.</p></div>
</div>
""")

# ---- 03 How to use
slide("03", "How to use it", "Four easy steps", """
<div class="sf-steps">
  <div class="sf-step"><b>Pick a story type</b><span>Adventure is selected by default. Choose “Other” to type your own.</span></div>
  <div class="sf-step"><b>Add keywords</b><span>Type a few words like <i>dragon, school trip</i>, or press 🎲 Surprise me.</span></div>
  <div class="sf-step"><b>Add characters & length</b><span>Add one or more character names (optional), then choose Short, Medium or Long.</span></div>
  <div class="sf-step"><b>Press “Write my story”</b><span>Watch the story appear word by word, then download it.</span></div>
</div>
""")

# ---- 04 Behind the scenes
slide("04", "Behind the scenes", "What happens when you press the button?", """
<div class="sf-flow">
  <div class="sf-flow-box">🧒<b>You</b><span>choose type & keywords</span></div>
  <div class="sf-arrow">➜</div>
  <div class="sf-flow-box">🐍<b>Python app</b><span>builds a clear instruction (a “prompt”)</span></div>
  <div class="sf-arrow">➜</div>
  <div class="sf-flow-box">🤖<b>Google Gemini</b><span>the AI model writes the story</span></div>
  <div class="sf-arrow">➜</div>
  <div class="sf-flow-box">📜<b>Your screen</b><span>the story streams in live</span></div>
</div>
<p class="sf-lead" style="margin-top:1.5rem">Example prompt the app sends to the AI:</p>
<div class="sf-code">Write a story with the following details:<br>
&#8209; Story type: Adventure<br>
&#8209; Keywords to include: dragon, school trip, magic pencil<br>
&#8209; Readers: school students aged 8 to 14<br>
&#8209; Length: about 400 words</div>
""")

# ---- 05 Technology
slide("05", "Technology used", "The tools behind the project", """
<div class="sf-grid">
  <div class="sf-card"><div class="ic">🐍</div><h4>Python</h4><p>The programming language the whole app is written in.</p></div>
  <div class="sf-card"><div class="ic">🎈</div><h4>Streamlit</h4><p>Turns Python code into a website with buttons and text boxes.</p></div>
  <div class="sf-card"><div class="ic">✨</div><h4>Google Gemini API</h4><p>The Large Language Model (LLM) that writes the stories.</p></div>
  <div class="sf-card"><div class="ic">🔐</div><h4>.env file</h4><p>Keeps the secret API key safe and out of the code.</p></div>
</div>
""")

# ---- 06 Code structure
slide("06", "Inside the code", "How the project is organised", """
<div class="sf-grid">
  <div class="sf-card"><div class="ic">🎨</div><h4>frontend/</h4><p>What you see: the pages, buttons, colours and layout.</p></div>
  <div class="sf-card"><div class="ic">⚙️</div><h4>backend/</h4><p>The brain: builds the prompt and talks to Gemini.</p></div>
  <div class="sf-card"><div class="ic">🧰</div><h4>utils/</h4><p>Small helpers: counting words, cleaning keywords, saving files.</p></div>
  <div class="sf-card"><div class="ic">🚀</div><h4>app.py</h4><p>The starting point that connects the two pages.</p></div>
</div>
""")

# ---- 07 Future
slide("07", "What's next", "Ideas to make it even better", """
<div class="sf-steps">
  <div class="sf-step"><b>🖼️ Pictures</b><span>Let AI draw an illustration for each story.</span></div>
  <div class="sf-step"><b>🔊 Read aloud</b><span>Turn the story into audio for younger kids.</span></div>
  <div class="sf-step"><b>📄 PDF storybook</b><span>Export a nicely formatted book to print.</span></div>
</div>
""")

# ---- Call to action
html_block('<div class="sf-cta-box"><h2 class="sf-h2">Ready to try it?</h2>'
           '<p class="sf-sub">Write your first story in under a minute.</p></div>')
_, mid, _ = st.columns([1, 1, 1])
with mid:
    st.page_link(HOME_PAGE, label="Write a story now", icon="✨", use_container_width=True)
