import html
import sys
from pathlib import Path

import streamlit as st

CURRENT_DIR = Path(__file__).resolve().parent
FRONTEND_DIR = CURRENT_DIR.parent
if str(FRONTEND_DIR) not in sys.path:
    sys.path.insert(0, str(FRONTEND_DIR))

from shared import build_key_insight_cards, build_people_cards, build_story_cards, clean_text, get_emotional_signal, parse_score_value

st.set_page_config(page_title="Velra | Analysis", layout="centered", initial_sidebar_state="collapsed")

analysis = st.session_state.get("analysis_payload")
if not analysis:
    st.warning("No analysis found yet. Start from the main page first.")
    if st.button("Back To Analysis"):
        st.switch_page("app.py")
    st.stop()

analyst = analysis.get("analyst", {})
psychology = analysis.get("psychology", {})
strategy = analysis.get("strategy", {})
feelings = st.session_state.get("draft_feelings", "")

personalized_advice = clean_text(strategy.get("personalized_advice"), strategy.get("action_advice"))
normalized = analysis.get("normalized", {})

score_source = normalized.get("love_score") or psychology.get("compatibility_score") or "50"
score_value = parse_score_value(score_source) or 50
score_text = f"{int(score_value)}"
signal_title, signal_copy = get_emotional_signal(score_value)
hero_insight = clean_text(strategy.get("hero_insight"), signal_title)

people_cards = build_people_cards(analysis, feelings)
key_cards = build_key_insight_cards(analysis)
full_cards = build_story_cards(analysis)

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Outfit:wght@300;400;500;600;700;800;900&display=swap');

    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    [data-testid="stSidebar"] {{display: none !important;}}
    [data-testid="collapsedControl"] {{display: none !important;}}

    :root {{
        --primary: #FF3366;
        --secondary: #8B5CF6;
        --bg-color: #F8F9FA;
        --card-bg: rgba(255, 255, 255, 0.9);
        --text-main: #111827;
        --text-muted: #6B7280;
    }}

    [data-testid="stAppViewContainer"] {{
        background-color: var(--bg-color);
        background-image: 
            radial-gradient(circle at 0% 0%, rgba(255, 51, 102, 0.05), transparent 50%),
            radial-gradient(circle at 100% 100%, rgba(139, 92, 246, 0.05), transparent 50%);
        font-family: 'Inter', sans-serif;
    }}

    .block-container {{
        max-width: 900px !important;
        padding-top: 2rem !important;
        padding-bottom: 4rem !important;
    }}

    /* Header Nav */
    .header-nav {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 2rem;
    }}
    .back-btn {{
        background: white;
        border: 1px solid #E5E7EB;
        border-radius: 12px;
        padding: 0.5rem 1rem;
        color: var(--text-main);
        text-decoration: none;
        font-weight: 500;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
        cursor: pointer;
    }}

    /* Main Insight Card */
    .hero-card {{
        background: linear-gradient(145deg, #ffffff, #fcfcfc);
        border: 1px solid rgba(229, 231, 235, 0.8);
        border-radius: 32px;
        padding: 3rem 2rem;
        text-align: center;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.05), 0 0 0 1px rgba(255, 255, 255, 1) inset;
        margin-bottom: 3rem;
        position: relative;
        overflow: hidden;
    }}

    .hero-card::before {{
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; height: 4px;
        background: linear-gradient(90deg, var(--primary), var(--secondary));
    }}

    .insight-title {{
        font-family: 'Outfit', sans-serif;
        font-size: 2.5rem;
        font-weight: 800;
        color: var(--text-main);
        line-height: 1.2;
        margin-bottom: 1rem;
        letter-spacing: -0.02em;
    }}

    .insight-desc {{
        font-size: 1.2rem;
        color: var(--text-muted);
        max-width: 600px;
        margin: 0 auto;
        line-height: 1.6;
    }}

    /* Animated Ring */
    .ring-container {{
        width: 180px;
        height: 180px;
        margin: 0 auto 2rem auto;
        position: relative;
        display: flex;
        align-items: center;
        justify-content: center;
    }}
    
    .ring-bg {{
        position: absolute;
        width: 100%; height: 100%;
        border-radius: 50%;
        background: conic-gradient(var(--primary) {score_value}%, #E5E7EB 0);
        mask: radial-gradient(transparent 55%, black 56%);
        -webkit-mask: radial-gradient(transparent 55%, black 56%);
        animation: fillRing 1.5s ease-out forwards;
    }}

    .ring-glow {{
        position: absolute;
        width: 100%; height: 100%;
        border-radius: 50%;
        box-shadow: 0 0 30px rgba(255, 51, 102, 0.3);
        opacity: 0.5;
    }}

    .ring-value {{
        font-family: 'Outfit', sans-serif;
        font-size: 3rem;
        font-weight: 800;
        color: var(--text-main);
    }}

    @keyframes fillRing {{
        from {{ transform: rotate(-90deg) scale(0.9); opacity: 0; }}
        to {{ transform: rotate(0deg) scale(1); opacity: 1; }}
    }}

    /* Swipeable Cards Rail */
    .section-title {{
        font-family: 'Outfit', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1.5rem;
        color: var(--text-main);
    }}

    .card-rail {{
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
        padding-bottom: 1.5rem;
    }}

    .insight-card {{
        background: white;
        border-radius: 24px;
        padding: 1.8rem;
        border: 1px solid #E5E7EB;
        box-shadow: 0 10px 25px rgba(0,0,0,0.03);
        scroll-snap-align: start;
        transition: transform 0.2s, box-shadow 0.2s;
        display: flex;
        flex-direction: column;
    }}

    .insight-card:hover {{
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.06);
    }}

    .card-emoji {{
        font-size: 2.5rem;
        margin-bottom: 1rem;
    }}

    .card-title {{
        font-family: 'Outfit', sans-serif;
        font-weight: 700;
        font-size: 1.25rem;
        margin-bottom: 0.5rem;
        color: var(--text-main);
    }}

    .card-body {{
        color: var(--text-muted);
        font-size: 1.05rem;
        line-height: 1.6;
        flex-grow: 1;
    }}

    /* Expandable Accordion Overrides */
    [data-testid="stExpander"] {{
        background-color: white !important;
        border-radius: 16px !important;
        border: 1px solid #E5E7EB !important;
        box-shadow: 0 4px 10px rgba(0,0,0,0.02) !important;
        margin-bottom: 1rem !important;
    }}
    
    [data-testid="stExpander"] * {{
        color: #111827 !important;
    }}
    
    [data-testid="stExpander"] summary {{
        background-color: #F9FAFB !important;
        border-radius: 16px 16px 0 0 !important;
    }}
    
    [data-testid="stExpander"] summary p {{
        font-family: 'Outfit', sans-serif !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        color: #111827 !important;
    }}
    
    [data-testid="stExpander"] div[role="region"] {{
        background-color: white !important;
        border-radius: 0 0 16px 16px !important;
    }}
    
    </style>
    """, unsafe_allow_html=True
)

col_b1, col_b2 = st.columns([1, 5])
with col_b1:
    if st.button("← Back", use_container_width=True):
        st.switch_page("app.py")

st.markdown(
    f"""
<div class="hero-card">
    <div class="ring-container">
        <div class="ring-glow"></div>
        <div class="ring-bg"></div>
        <div class="ring-value">{score_text}%</div>
    </div>
    <div class="insight-title">{html.escape(str(hero_insight or ""))}</div>
    <div class="insight-desc">{html.escape(str(personalized_advice or ""))}</div>
</div>
""", unsafe_allow_html=True
)

st.markdown('<div class="section-title">Core Emotional Insights</div>', unsafe_allow_html=True)

cards_html = ""
# Use full_cards but ensure we don't duplicate what's already in key_cards if we were to mix them.
# Better to just use full_cards which is more comprehensive.
for card in full_cards[:5]: # Show up to 5 main insight cards
    cards_html += f"""
<div class="insight-card">
    <div class="card-emoji">{html.escape(str(card.get("emoji", "")))}</div>
    <div class="card-title">{html.escape(str(card.get("title", "")))}</div>
    <div class="card-body">{html.escape(str(card.get("body", "")))}</div>
</div>
"""

st.markdown(f'<div class="card-rail">{cards_html}</div>', unsafe_allow_html=True)

st.markdown('<div class="section-title" style="margin-top: 2rem;">Deep Analysis</div>', unsafe_allow_html=True)

with st.expander("Communication Breakdown", expanded=False):
    st.write(f"**Tone:** {normalized.get('tone', 'Unknown')}")
    st.write(f"**Interest Level:** {normalized.get('interest', 'Unknown')}")
    st.write(f"**Trend:** {normalized.get('trend', 'Unknown')}")

with st.expander("Psychological Dynamics", expanded=False):
    st.write(f"**Partner Intent:** {psychology.get('partner_intent', 'Unknown')}")
    st.write(f"**Risk Level:** {normalized.get('risk', 'Unknown')}")
    st.write(f"**Dynamic:** {psychology.get('psychological_dynamic', 'Unknown')}")

with st.expander("Action Plan & Strategy", expanded=False):
    st.write(f"**Leverage Assessment:** {strategy.get('leverage_assessment', 'Unknown')}")
    st.write(f"**Future Trajectory:** {strategy.get('trajectory', 'Unknown')}")
    st.write(f"**Truth:** {strategy.get('truth', 'Unknown')}")
    st.write(f"**Warning:** {strategy.get('warning', 'Unknown')}")

    st.write("**Suggested Replies:**")
    for reply in strategy.get('suggested_replies', []):
        st.info(reply)
