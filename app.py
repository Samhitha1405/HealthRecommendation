"""
Healthcare Personalized Recommendation System
Main entry point
"""

import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

st.set_page_config(
    page_title="HealthAI — Personalized Healthcare Recommendations",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://github.com/yourusername/healthcare-rec-system",
        "About": "Healthcare AI Recommendation System | Built with Streamlit & ML",
    },
)

# ─── Inject Custom CSS ────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sora:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --primary: #0EA5E9;
    --primary-dark: #0284C7;
    --secondary: #6366F1;
    --success: #10B981;
    --warning: #F59E0B;
    --danger: #EF4444;
    --bg-dark: #0F172A;
    --bg-card: #1E293B;
    --bg-card2: #162032;
    --text-primary: #F1F5F9;
    --text-secondary: #94A3B8;
    --border: rgba(148,163,184,0.12);
    --glow: 0 0 30px rgba(14,165,233,0.15);
}

html, body, [class*="css"] {
    font-family: 'Sora', sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg, #0F172A 0%, #0D1F35 50%, #0F172A 100%);
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0D1B2E 0%, #0F172A 100%) !important;
    border-right: 1px solid var(--border);
}

/* Cards */
.health-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    box-shadow: var(--glow);
    transition: transform 0.2s, box-shadow 0.2s;
}
.health-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 40px rgba(14,165,233,0.2);
}

/* Risk badges */
.badge-low { background: rgba(16,185,129,0.15); color: #10B981; border: 1px solid rgba(16,185,129,0.3); padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; }
.badge-moderate { background: rgba(245,158,11,0.15); color: #F59E0B; border: 1px solid rgba(245,158,11,0.3); padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; }
.badge-high { background: rgba(239,68,68,0.15); color: #EF4444; border: 1px solid rgba(239,68,68,0.3); padding: 4px 12px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; }

/* Metric boxes */
.metric-box {
    background: var(--bg-card2);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}
.metric-value { font-size: 2rem; font-weight: 700; color: var(--primary); }
.metric-label { font-size: 0.8rem; color: var(--text-secondary); text-transform: uppercase; letter-spacing: 0.05em; }

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Sora', sans-serif !important;
    font-weight: 600 !important;
    padding: 0.6rem 1.5rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    opacity: 0.9 !important;
    transform: translateY(-1px) !important;
}

/* Inputs */
.stTextInput > div > div > input,
.stSelectbox > div > div > div,
.stNumberInput > div > div > input,
.stTextArea > div > div > textarea {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
    font-family: 'Sora', sans-serif !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--bg-card) !important;
    border-radius: 10px !important;
    padding: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    color: var(--text-secondary) !important;
    border-radius: 8px !important;
}
.stTabs [aria-selected="true"] {
    background: var(--primary) !important;
    color: white !important;
}

/* Progress bars */
.stProgress > div > div > div { background: linear-gradient(90deg, var(--primary), var(--secondary)) !important; }

/* Headers */
h1, h2, h3, h4 { font-family: 'Sora', sans-serif !important; font-weight: 700 !important; color: var(--text-primary) !important; }

.hero-title {
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(135deg, #0EA5E9, #6366F1);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    line-height: 1.2;
}
.hero-subtitle {
    font-size: 1.1rem;
    color: var(--text-secondary);
    margin-top: 0.5rem;
}

code, .stCode {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Alerts */
.stAlert {
    border-radius: 12px !important;
}

/* Dataframe */
.stDataFrame {
    border-radius: 12px !important;
    overflow: hidden;
}

/* Divider */
hr { border-color: var(--border) !important; }

/* Sidebar nav */
.nav-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.75rem 1rem;
    border-radius: 10px;
    cursor: pointer;
    transition: background 0.2s;
    color: var(--text-secondary);
    font-weight: 500;
    margin-bottom: 4px;
}
.nav-item:hover { background: rgba(14,165,233,0.1); color: var(--text-primary); }
.nav-item.active { background: rgba(14,165,233,0.15); color: var(--primary); border-left: 3px solid var(--primary); }

.pulse-dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    background: #10B981;
    animation: pulse 2s infinite;
    display: inline-block;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.5; transform: scale(1.4); }
}

.recommendation-chip {
    display: inline-block;
    background: rgba(14,165,233,0.12);
    color: #0EA5E9;
    border: 1px solid rgba(14,165,233,0.25);
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.85rem;
    margin: 3px;
    font-weight: 500;
}

.section-label {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--text-secondary);
    margin-bottom: 0.5rem;
}
</style>
""", unsafe_allow_html=True)

# ─── Session State Init ───────────────────────────────────────────────────────
if "page" not in st.session_state:
    st.session_state.page = "login"
if "auth_token" not in st.session_state:
    st.session_state.auth_token = None
if "engine_ready" not in st.session_state:
    st.session_state.engine_ready = False
if "engine" not in st.session_state:
    st.session_state.engine = None
if "df" not in st.session_state:
    st.session_state.df = None
if "last_result" not in st.session_state:
    st.session_state.last_result = None

# ─── Router ──────────────────────────────────────────────────────────────────
from utils.auth import is_authenticated

if not is_authenticated() or st.session_state.page == "login":
    from pages import login_page
    login_page.render()
else:
    # Sidebar
    from utils.auth import get_current_user
    user = get_current_user()

    with st.sidebar:
        st.markdown("""
        <div style="text-align:center; padding: 1.5rem 0 1rem;">
            <div style="font-size:2.5rem;">🏥</div>
            <div style="font-size:1.1rem; font-weight:700; color:#F1F5F9;">HealthAI</div>
            <div style="font-size:0.75rem; color:#64748B;">Recommendation System</div>
        </div>
        """, unsafe_allow_html=True)
        st.divider()

        if user:
            role_colors = {"Admin": "#EF4444", "Analyst": "#F59E0B", "User": "#10B981"}
            color = role_colors.get(user.get("role", "User"), "#10B981")
            st.markdown(f"""
            <div style="padding:0.75rem 1rem; background:rgba(255,255,255,0.04); border-radius:12px; margin-bottom:1rem;">
                <div style="font-size:0.85rem; font-weight:600; color:#F1F5F9;">{user.get('name', 'User')}</div>
                <div style="font-size:0.75rem; color:{color}; font-weight:600;">{user.get('role','User')}</div>
            </div>
            """, unsafe_allow_html=True)

        nav_items = [
            ("🏠", "Dashboard", "dashboard"),
            ("🔬", "Get Recommendations", "recommendation"),
            ("📊", "Analytics", "analytics"),
            ("👤", "My Profile", "profile"),
        ]
        if user and user.get("role") in ["Admin", "Analyst"]:
            nav_items.append(("⚙️", "Admin Panel", "admin"))

        for icon, label, pg_key in nav_items:
            active = "active" if st.session_state.page == pg_key else ""
            if st.button(f"{icon}  {label}", key=f"nav_{pg_key}", use_container_width=True):
                st.session_state.page = pg_key
                st.rerun()

        st.divider()
        if st.button("🚪  Logout", use_container_width=True):
            st.session_state.auth_token = None
            st.session_state.page = "login"
            st.session_state.engine_ready = False
            st.rerun()

        # Engine status
        st.markdown(f"""
        <div style="text-align:center; padding:0.5rem; margin-top:1rem;">
            <span class="pulse-dot"></span>
            <span style="font-size:0.75rem; color:#64748B; margin-left:6px;">
                {'AI Engine Ready' if st.session_state.engine_ready else 'Loading Engine...'}
            </span>
        </div>
        """, unsafe_allow_html=True)

    # Render selected page using direct imports (importlib caches and breaks re-renders)
    current_page = st.session_state.get("page", "dashboard")
    if current_page == "recommendation":
        from pages.recommendation import render
    elif current_page == "analytics":
        from pages.analytics import render
    elif current_page == "profile":
        from pages.profile import render
    elif current_page == "admin":
        from pages.admin import render
    else:
        from pages.dashboard import render
    render()
