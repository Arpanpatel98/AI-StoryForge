"""Custom CSS that gives StoryForge its 'ink & starlight' look."""

import streamlit as st

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;0,800;1,600&family=Inter:wght@400;500;600&display=swap');

:root {
  --ink: #0b0a1a;
  --ink-2: #14122b;
  --card: rgba(255, 255, 255, 0.045);
  --border: rgba(255, 255, 255, 0.10);
  --gold: #f5c76b;
  --coral: #ff7a8a;
  --violet: #9b8cff;
  --teal: #5ee0c8;
  --text: #ece9ff;
  --muted: #a7a3c7;
}

/* ---------- App canvas ---------- */
.stApp {
  background:
    radial-gradient(1200px 600px at 10% -10%, rgba(155, 140, 255, 0.22), transparent 60%),
    radial-gradient(900px 500px at 100% 0%, rgba(255, 122, 138, 0.16), transparent 60%),
    radial-gradient(800px 600px at 50% 120%, rgba(94, 224, 200, 0.12), transparent 60%),
    var(--ink);
  color: var(--text);
  font-family: 'Inter', sans-serif;
}
header[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 100%; padding: 1.2rem 3rem 2rem; }
h1, h2, h3, h4 { font-family: 'Playfair Display', serif !important; color: var(--text) !important; }
p, label, span, li { color: var(--text); }
a { color: var(--gold) !important; }

/* ---------- Hero ---------- */
.sf-hero {
  position: relative; overflow: hidden;
  border-radius: 28px; padding: 3rem 2rem 2.4rem;
  background: linear-gradient(135deg, rgba(20,18,43,0.95), rgba(11,10,26,0.85));
  border: 1px solid var(--border);
  box-shadow: 0 30px 80px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.06);
  text-align: center; margin: 1rem 0 1.2rem;
}
.sf-orb { position: absolute; border-radius: 50%; filter: blur(60px); opacity: 0.55; animation: sf-float 12s ease-in-out infinite; }
.sf-orb.o1 { width: 320px; height: 320px; background: var(--violet); top: -120px; left: -80px; }
.sf-orb.o2 { width: 260px; height: 260px; background: var(--coral); bottom: -120px; right: -60px; animation-delay: -4s; }
.sf-orb.o3 { width: 180px; height: 180px; background: var(--teal); top: 40%; left: 60%; opacity: 0.25; animation-delay: -8s; }
@keyframes sf-float { 0%,100% { transform: translate(0,0) scale(1); } 50% { transform: translate(30px,-25px) scale(1.08); } }

.sf-glyphs span {
  position: absolute; font-family: 'Playfair Display', serif; color: rgba(245,199,107,0.18);
  font-size: 2.2rem; animation: sf-drift 18s linear infinite; user-select: none;
}
@keyframes sf-drift { 0% { transform: translateY(40px) rotate(0deg); opacity: 0; } 15% { opacity: 1; } 85% { opacity: 1; } 100% { transform: translateY(-380px) rotate(40deg); opacity: 0; } }

.sf-badge {
  position: relative; display: inline-block; padding: 0.4rem 1rem; border-radius: 999px;
  background: rgba(245,199,107,0.10); border: 1px solid rgba(245,199,107,0.35);
  color: var(--gold); font-size: 0.85rem; font-weight: 600; letter-spacing: 0.04em;
}
.sf-title {
  position: relative; font-family: 'Playfair Display', serif; font-weight: 800;
  font-size: clamp(2.4rem, 6vw, 4rem); line-height: 1.1; margin: 0.8rem 0 0.5rem; color: var(--text);
}
.sf-title em {
  font-style: italic;
  background: linear-gradient(90deg, var(--gold), var(--coral), var(--violet));
  -webkit-background-clip: text; background-clip: text; color: transparent;
}
.sf-sub { position: relative; color: var(--muted); font-size: 1.15rem; max-width: 560px; margin: 0 auto; line-height: 1.7; }
.sf-cta {
  position: relative; display: inline-block; padding: 0.9rem 2.2rem; border-radius: 999px;
  background: linear-gradient(90deg, var(--gold), var(--coral)); color: #1b1230 !important;
  font-weight: 700; text-decoration: none !important; box-shadow: 0 10px 30px rgba(255,122,138,0.35);
  transition: transform .2s ease, box-shadow .2s ease;
}
.sf-cta:hover { transform: translateY(-2px); box-shadow: 0 14px 40px rgba(255,122,138,0.5); }
.sf-stats { position: relative; display: flex; justify-content: center; gap: 3rem; margin-top: 2.5rem; flex-wrap: wrap; }
.sf-stat b { display: block; font-family: 'Playfair Display', serif; font-size: 1.8rem; color: var(--gold); }
.sf-stat span { color: var(--muted); font-size: 0.85rem; text-transform: uppercase; letter-spacing: 0.08em; }

/* ---------- Section headings ---------- */
.sf-section { text-align: center; margin: 3rem 0 1.5rem; }
.sf-eyebrow { color: var(--coral); text-transform: uppercase; letter-spacing: 0.2em; font-size: 0.78rem; font-weight: 600; }
.sf-h2 { font-family: 'Playfair Display', serif; font-size: 2.3rem; margin: 0.3rem 0 0; color: var(--text); }

/* ---------- Feature cards ---------- */
.sf-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 1.2rem; }
.sf-card {
  background: var(--card); border: 1px solid var(--border); border-radius: 20px; padding: 1.6rem;
  backdrop-filter: blur(10px); transition: transform .25s ease, border-color .25s ease;
}
.sf-card:hover { transform: translateY(-4px); border-color: rgba(245,199,107,0.45); }
.sf-card .ic { font-size: 1.9rem; }
.sf-card h4 { margin: 0.7rem 0 0.4rem; font-size: 1.2rem; }
.sf-card p { color: var(--muted); font-size: 0.95rem; line-height: 1.6; margin: 0; }

/* ---------- Steps ---------- */
.sf-steps { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1rem; counter-reset: step; }
.sf-step { position: relative; padding: 1.4rem 1.4rem 1.4rem 4.2rem; border-radius: 18px; background: rgba(255,255,255,0.03); border: 1px dashed var(--border); }
.sf-step::before {
  counter-increment: step; content: counter(step);
  position: absolute; left: 1.2rem; top: 1.2rem; width: 2.2rem; height: 2.2rem; border-radius: 50%;
  display: grid; place-items: center; font-weight: 700; color: #1b1230;
  background: linear-gradient(135deg, var(--teal), var(--violet));
}
.sf-step b { display: block; margin-bottom: 0.2rem; }
.sf-step span { color: var(--muted); font-size: 0.92rem; }

/* ---------- Inputs ---------- */
.stTextInput input, .stTextArea textarea, [data-baseweb="select"] > div,
[data-testid="stSelectbox"] [role="group"] {
  background: rgba(255,255,255,0.05) !important; border: 1px solid var(--border) !important;
  border-radius: 12px !important; color: var(--text) !important;
}
.stTextInput input:focus, .stTextArea textarea:focus { border-color: var(--gold) !important; box-shadow: 0 0 0 2px rgba(245,199,107,0.2) !important; }
[data-testid="stExpander"] { background: var(--card); border: 1px solid var(--border) !important; border-radius: 16px !important; }
[data-testid="stWidgetLabel"] p { font-weight: 600; color: var(--text); }

/* ---------- Buttons ---------- */
.stButton > button, .stDownloadButton > button {
  border-radius: 999px !important; border: 1px solid var(--border) !important;
  background: rgba(255,255,255,0.06) !important; color: var(--text) !important; font-weight: 600 !important;
  transition: all .2s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover { border-color: var(--gold) !important; color: var(--gold) !important; }
.stButton > button[kind="primary"] {
  background: linear-gradient(90deg, var(--gold), var(--coral)) !important; color: #1b1230 !important;
  border: none !important; padding: 0.75rem 1.5rem !important; font-size: 1.05rem !important;
  box-shadow: 0 10px 30px rgba(255,122,138,0.3);
}
.stButton > button[kind="primary"]:hover { color: #1b1230 !important; transform: translateY(-1px); }

/* ---------- Keyword chips ---------- */
.sf-chips { display: flex; flex-wrap: wrap; gap: 0.4rem; margin: -0.3rem 0 0.8rem; }
.sf-chip { padding: 0.25rem 0.75rem; border-radius: 999px; font-size: 0.82rem; background: rgba(155,140,255,0.15); border: 1px solid rgba(155,140,255,0.4); color: var(--text); }

/* ---------- Story output ---------- */
.st-key-story_box {
  background: linear-gradient(180deg, rgba(255,250,240,0.06), rgba(255,255,255,0.02));
  border: 1px solid rgba(245,199,107,0.25); border-radius: 22px; padding: 1.8rem 2rem;
  min-height: 560px; box-shadow: 0 20px 60px rgba(0,0,0,0.35);
}
.st-key-story_box h1 { font-size: 2rem; color: var(--gold) !important; margin-bottom: 0.5rem; }
.st-key-story_box p { font-family: 'Georgia', serif; font-size: 1.07rem; line-height: 1.85; color: #f3efe6; }
.sf-empty { text-align: center; padding: 5rem 1rem; color: var(--muted); }
.sf-empty .big { font-size: 3.5rem; display: block; margin-bottom: 0.8rem; animation: sf-float 6s ease-in-out infinite; }
.sf-meta { display: flex; gap: 0.5rem; flex-wrap: wrap; margin: 0.8rem 0; }
.sf-pill { padding: 0.25rem 0.8rem; border-radius: 999px; font-size: 0.8rem; background: rgba(94,224,200,0.12); border: 1px solid rgba(94,224,200,0.35); color: var(--teal); }

.sf-status { border-radius: 14px; padding: 0.8rem 1.1rem; margin-bottom: 1rem; font-size: 0.92rem; }
.sf-status.ok { background: rgba(94,224,200,0.08); border: 1px solid rgba(94,224,200,0.35); }
.sf-status.warn { background: rgba(255,122,138,0.08); border: 1px solid rgba(255,122,138,0.4); }

.sf-footer { text-align: center; color: var(--muted); font-size: 0.85rem; margin-top: 4rem; padding-top: 1.5rem; border-top: 1px solid var(--border); }

/* ---------- Navbar ---------- */
.sf-brand { font-family: 'Playfair Display', serif; font-weight: 800; font-size: 1.6rem; color: var(--text); }
.sf-brand em { font-style: italic; color: var(--gold); }
[data-testid="stPageLink"] a {
  border: 1px solid var(--border); border-radius: 999px; padding: 0.35rem 0.9rem;
  background: rgba(255,255,255,0.05); justify-content: center; transition: all .2s ease;
}
[data-testid="stPageLink"] a:hover { border-color: var(--gold); background: rgba(245,199,107,0.08); }
[data-testid="stPageLink"] a[aria-current="page"] { border-color: var(--gold); background: rgba(245,199,107,0.14); }
[data-testid="stPageLink"] p { font-weight: 600; }

/* ---------- Form card ---------- */
.sf-card-head h3 { margin: 0 0 0.2rem; font-size: 1.5rem; }
.sf-card-head p { color: var(--muted); margin: 0 0 1rem; font-size: 0.95rem; }
[data-testid="stMultiSelect"] [data-baseweb="select"] > div, [data-testid="stMultiSelect"] [role="group"] { background: rgba(255,255,255,0.05) !important; border-radius: 12px !important; }
.st-key-form_card {
  background: var(--card); border: 1px solid var(--border); border-radius: 22px;
  padding: 1.6rem 1.8rem; margin-top: 0.4rem; box-shadow: 0 20px 50px rgba(0,0,0,0.3);
}
[data-testid="stSelectbox"] [role="group"] { background: rgba(255,255,255,0.05) !important; border-radius: 12px !important; }

/* ---------- How-it-works slides ---------- */
.sf-slide {
  position: relative; margin: 2.2rem 0; padding: 2.4rem 2rem 2rem; border-radius: 24px;
  background: var(--card); border: 1px solid var(--border); animation: sf-rise .7s ease both;
}
@keyframes sf-rise { from { opacity: 0; transform: translateY(24px); } to { opacity: 1; transform: none; } }
.sf-slide-num {
  position: absolute; top: 1.2rem; right: 1.6rem; font-family: 'Playfair Display', serif;
  font-size: 3.2rem; font-weight: 800; color: rgba(245,199,107,0.18); line-height: 1;
}
.sf-slide .sf-h2 { margin: 0.3rem 0 1.2rem; }
.sf-lead { color: var(--muted); font-size: 1.08rem; line-height: 1.8; }
.sf-lead b { color: var(--text); }
.sf-quote {
  margin-top: 1rem; padding: 1rem 1.3rem; border-left: 4px solid var(--gold); border-radius: 8px;
  background: rgba(245,199,107,0.07); font-family: 'Playfair Display', serif; font-style: italic; font-size: 1.25rem;
}
.sf-flow { display: flex; align-items: stretch; gap: 0.6rem; flex-wrap: wrap; }
.sf-flow-box {
  flex: 1 1 140px; text-align: center; padding: 1.1rem 0.8rem; border-radius: 16px; font-size: 1.8rem;
  background: rgba(155,140,255,0.10); border: 1px solid rgba(155,140,255,0.35);
}
.sf-flow-box b { display: block; font-size: 1rem; margin-top: 0.3rem; }
.sf-flow-box span { display: block; font-size: 0.85rem; color: var(--muted); }
.sf-arrow { display: flex; align-items: center; color: var(--gold); font-size: 1.5rem; }
.sf-code {
  background: rgba(0,0,0,0.35); border: 1px solid var(--border); border-radius: 12px; padding: 1rem 1.2rem;
  color: var(--teal); font-size: 0.9rem; white-space: pre-wrap;
}
.sf-cta-box { text-align: center; margin: 3rem 0 1rem; }
</style>
"""


def inject_css() -> None:
    """Inject the global stylesheet into the Streamlit page."""
    st.markdown(_CSS, unsafe_allow_html=True)
