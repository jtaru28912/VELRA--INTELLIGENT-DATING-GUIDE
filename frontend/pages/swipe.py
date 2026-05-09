import html
import sys
from pathlib import Path

import streamlit as st

CURRENT_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = CURRENT_DIR.parent
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from shared import default_swipe_profiles

st.set_page_config(page_title="Velra | Swipe", layout="centered", initial_sidebar_state="collapsed")

if "swipe_profiles" not in st.session_state:
    st.session_state["swipe_profiles"] = default_swipe_profiles()
if "swipe_index" not in st.session_state:
    st.session_state["swipe_index"] = 0
if "swipe_show_ai" not in st.session_state:
    st.session_state["swipe_show_ai"] = False

profiles = st.session_state["swipe_profiles"]
index = st.session_state["swipe_index"]

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Outfit:wght@500;600;700;800&display=swap');

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    [data-testid="stSidebar"] {display: none !important;}
    [data-testid="collapsedControl"] {display: none !important;}

    :root {
        --primary: #FF3366;
        --secondary: #8B5CF6;
        --bg-color: #F3F4F6;
        --text-main: #111827;
        --text-muted: #6B7280;
    }

    [data-testid="stAppViewContainer"] {
        background-color: var(--bg-color);
        font-family: 'Inter', sans-serif;
        background-image: 
            radial-gradient(circle at 50% 0%, rgba(255, 51, 102, 0.08), transparent 60%);
    }

    .block-container {
        max-width: 600px !important;
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
    }

    .nav-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 2rem;
    }

    /* Stacked Card Container */
    .swipe-container {
        position: relative;
        perspective: 1000px;
        margin-bottom: 2rem;
    }

    .swipe-card {
        background: white;
        border-radius: 32px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.08), 0 1px 3px rgba(0,0,0,0.05);
        overflow: hidden;
        border: 1px solid rgba(229, 231, 235, 0.8);
        transition: transform 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }

    .card-cover {
        height: 380px;
        background: linear-gradient(135deg, rgba(255, 51, 102, 0.1), rgba(139, 92, 246, 0.1));
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 8rem;
        position: relative;
    }
    
    .card-cover::after {
        content: '';
        position: absolute;
        bottom: 0; left: 0; right: 0; height: 100px;
        background: linear-gradient(to top, white, transparent);
    }

    .card-content {
        padding: 1.5rem 2rem 2.5rem 2rem;
    }

    .profile-name {
        font-family: 'Outfit', sans-serif;
        font-size: 2.2rem;
        font-weight: 800;
        color: var(--text-main);
        margin-bottom: 0.5rem;
    }

    .profile-bio {
        font-size: 1.1rem;
        color: var(--text-muted);
        line-height: 1.6;
        margin-bottom: 1.5rem;
    }

    .compat-badge {
        display: inline-block;
        background: rgba(255, 51, 102, 0.1);
        color: var(--primary);
        padding: 0.5rem 1rem;
        border-radius: 100px;
        font-weight: 600;
        font-size: 0.95rem;
        border: 1px solid rgba(255, 51, 102, 0.2);
    }

    /* AI Insight Panel */
    .ai-insights {
        margin-top: 1.5rem;
        padding-top: 1.5rem;
        border-top: 1px dashed #E5E7EB;
        animation: slideDown 0.3s ease-out forwards;
    }

    @keyframes slideDown {
        from { opacity: 0; transform: translateY(-10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .insight-item {
        margin-bottom: 1rem;
    }

    .insight-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--text-muted);
        font-weight: 700;
        margin-bottom: 0.25rem;
    }

    .insight-value {
        font-size: 1.05rem;
        color: var(--text-main);
        font-weight: 500;
    }

    /* Action Buttons */
    div[data-testid="stButton"] button {
        border-radius: 100px !important;
        padding: 0.75rem 1.5rem !important;
        font-family: 'Outfit', sans-serif !important;
        font-weight: 700 !important;
        font-size: 1.1rem !important;
        background: white !important;
        color: var(--text-main) !important;
        border: 1px solid #E5E7EB !important;
        box-shadow: 0 4px 10px rgba(0,0,0,0.02) !important;
        transition: transform 0.2s, box-shadow 0.2s !important;
        height: auto !important;
        width: 100% !important;
    }

    div[data-testid="stButton"] button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 8px 15px rgba(0,0,0,0.05) !important;
        border-color: var(--primary) !important;
        color: var(--primary) !important;
    }
    </style>
    """, unsafe_allow_html=True
)

col_n1, col_n2, col_n3 = st.columns([1, 2, 1])
with col_n1:
    if st.button("← Back", key="btn_back"):
        st.switch_page("app.py")

if index >= len(profiles):
    st.markdown(
        """
        <div class="swipe-container">
            <div class="swipe-card" style="padding: 4rem 2rem; text-align: center;">
                <div style="font-size: 4rem; margin-bottom: 1rem;">✨</div>
                <div class="profile-name">You're all caught up!</div>
                <div class="profile-bio">You've reviewed all available profiles.</div>
            </div>
        </div>
        """, unsafe_allow_html=True
    )
    if st.button("↻ Reset Profiles", use_container_width=True, key="btn_reset"):
        st.session_state["swipe_index"] = 0
        st.session_state["swipe_show_ai"] = False
        st.rerun()
    st.stop()

profile = profiles[index]

html_content = f"""
<div class="swipe-container">
<div class="swipe-card">
<div class="card-cover">
{html.escape(str(profile.get("emoji", "")))}
</div>
<div class="card-content">
<div class="profile-name">{html.escape(str(profile.get("name", "")))}, {profile.get("age", "")}</div>
<div class="profile-bio">{html.escape(str(profile.get("bio", "")))}</div>
<div class="compat-badge">✨ Compatibility: {profile.get("compatibility", "")}%</div>
"""

if st.session_state["swipe_show_ai"]:
    html_content += f"""
<div class="ai-insights">
<div class="insight-item">
<div class="insight-label">Emotional Availability</div>
<div class="insight-value">{html.escape(str(profile.get("emotional_availability", "")))}</div>
</div>
<div class="insight-item">
<div class="insight-label">Communication Style</div>
<div class="insight-value">{html.escape(str(profile.get("communication_style", "")))}</div>
</div>
<div class="insight-item">
<div class="insight-label">Red Flags 🚩</div>
<div class="insight-value">{html.escape(str(profile.get("red_flags", "")))}</div>
</div>
</div>
"""

html_content += """
</div>
</div>
</div>
"""

st.markdown(html_content, unsafe_allow_html=True)

col_a1, col_a2, col_a3 = st.columns([1, 1, 1])
with col_a1:
    if st.button("❌", key="btn_nope"):
        st.session_state["swipe_index"] += 1
        st.session_state["swipe_show_ai"] = False
        st.rerun()
with col_a2:
    if st.button("🧠", key="btn_ai"):
        st.session_state["swipe_show_ai"] = not st.session_state["swipe_show_ai"]
        st.rerun()
with col_a3:
    if st.button("💚", key="btn_like"):
        st.session_state["swipe_index"] += 1
        st.session_state["swipe_show_ai"] = False
        st.rerun()
