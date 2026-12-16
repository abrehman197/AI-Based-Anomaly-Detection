from pathlib import Path
from datetime import datetime
import streamlit as st
import pandas as pd

# -----------------------------------------------------------------------------
# AEGIS | AI-Based Anomaly Detection & Evidence Tracking Using Person Re-ID
# UI prototype aligned with the approved 15-use-case diagram.
# AI inference / database authentication are intentionally not simulated as real.
# -----------------------------------------------------------------------------

st.set_page_config(
    page_title="AI Surveillance Intelligence | FYP",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).parent
HERO_IMAGE = BASE_DIR / "surveillance_hero.png"

st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');
:root { color-scheme: dark; }
.stApp {
  background: radial-gradient(ellipse at 78% 0%, rgba(20,91,156,.18), transparent 32%), #070d19;
  color: #eaf2ff;
  font-family: 'DM Sans', sans-serif;
}
[data-testid="stHeader"] { background: rgba(7,13,25,.88); }
[data-testid="stSidebar"] {
  background: linear-gradient(180deg,#0b1628 0%,#08111f 100%);
  border-right: 1px solid rgba(92,153,218,.18);
}
[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }
.block-container { max-width: 1480px; padding-top: 1.6rem; padding-bottom: 3rem; }
h1,h2,h3,h4 { font-family: 'Space Grotesk', sans-serif !important; color:#f2f7ff !important; }
p, label, .stMarkdown { color:#d5e2f4; }
.brand-mark {
  width:48px;height:48px;border-radius:15px;display:flex;align-items:center;justify-content:center;
  background:linear-gradient(135deg,#0ea5e9,#3158e8);box-shadow:0 8px 30px rgba(14,165,233,.28);
  font-size:24px;margin-bottom:12px;
}
.brand-title { font:700 22px 'Space Grotesk'; letter-spacing:-.5px; color:#f5f9ff; }
.brand-sub { color:#7f9bbd;font-size:11px;letter-spacing:1.4px;text-transform:uppercase;margin-top:3px; }
.nav-caption { color:#587697;font-size:10px;font-weight:700;letter-spacing:1.8px;text-transform:uppercase;margin:22px 0 8px; }
.hero {
  border:1px solid rgba(93,160,226,.23);border-radius:22px;overflow:hidden;
  background:linear-gradient(110deg,rgba(8,20,39,.98) 0%,rgba(8,20,39,.90) 44%,rgba(8,20,39,.26) 100%), url('');
  padding:30px 32px;position:relative;min-height:245px;
}
.hero-kicker { color:#47c8ff;font-size:11px;font-weight:700;letter-spacing:2px;text-transform:uppercase; }
.hero h1 { font-size:34px;line-height:1.13;margin:10px 0 10px;letter-spacing:-1.1px; }
.hero p { color:#b4c8e1;font-size:14px;max-width:610px;line-height:1.65;margin-bottom:0; }
.section-eyebrow { color:#48c5fa;font-size:10px;font-weight:700;letter-spacing:1.7px;text-transform:uppercase;margin-bottom:7px; }
.metric-card {
  background:linear-gradient(145deg,rgba(18,36,61,.96),rgba(11,23,41,.96));
  border:1px solid rgba(101,157,213,.18);border-radius:17px;padding:17px 18px;min-height:122px;
  box-shadow:0 8px 28px rgba(0,0,0,.13);
}
.metric-top { display:flex;align-items:center;justify-content:space-between;color:#8ca9ca;font-size:11px;font-weight:600;letter-spacing:.7px;text-transform:uppercase; }
.metric-icon { width:34px;height:34px;border-radius:11px;display:flex;align-items:center;justify-content:center;background:rgba(28,158,236,.14);font-size:17px; }
.metric-value { color:#f4f8ff;font:700 29px 'Space Grotesk';margin-top:10px; }
.metric-foot { color:#7e9ab9;font-size:11px;margin-top:1px; }
.panel {
  background:linear-gradient(145deg,rgba(15,30,51,.96),rgba(10,21,37,.96));
  border:1px solid rgba(101,157,213,.17);border-radius:17px;padding:19px 20px;
}
.panel-title { color:#f1f6ff;font:600 16px 'Space Grotesk';margin-bottom:4px; }
.panel-sub { color:#829dbd;font-size:12px;margin-bottom:15px; }
.feature-tile {
  border:1px solid rgba(93,151,207,.18);border-radius:14px;padding:15px;background:rgba(16,36,61,.72);min-height:112px;
}
.feature-icon { font-size:22px;margin-bottom:9px; }
.feature-name { color:#eaf3ff;font-size:13px;font-weight:700; }
.feature-desc { color:#829bb8;font-size:11px;margin-top:4px;line-height:1.45; }
.status-dot {display:inline-block;width:7px;height:7px;border-radius:50%;background:#36d399;margin-right:7px;box-shadow:0 0 10px rgba(54,211,153,.6);}
.info-strip {background:rgba(14,165,233,.08);border:1px solid rgba(56,189,248,.18);border-radius:12px;padding:12px 14px;color:#a8cce7;font-size:12px;}
.stButton>button {
  border:1px solid rgba(63,163,239,.45);border-radius:11px;
  background:linear-gradient(100deg,#087fc0,#315de6);color:white;font-weight:700;
  min-height:42px;box-shadow:0 6px 18px rgba(20,111,205,.17);transition:all .18s ease;
}
.stButton>button:hover { border-color:#65d4ff;background:linear-gradient(100deg,#0b9bd8,#3b6cf3);color:white;transform:translateY(-1px); }
.stButton>button:disabled {background:#17273c;color:#627d9e;border-color:#243c59;}
.stTextInput input,.stTextArea textarea,.stSelectbox div[data-baseweb="select"]>div {
  background:#0c192b !important;border:1px solid #29415e !important;border-radius:10px !important;color:#edf5ff !important;
}
[data-testid="stFileUploader"] {background:rgba(12,27,46,.8);border:1px dashed #37648e;border-radius:15px;padding:12px;}
[data-testid="stDataFrame"] {border:1px solid rgba(95,151,205,.18);border-radius:12px;overflow:hidden;}
.stTabs [data-baseweb="tab-list"] {gap:6px;background:#0b1728;padding:6px;border-radius:12px;border:1px solid #1e3551;}
.stTabs [data-baseweb="tab"] {height:42px;border-radius:9px;color:#8faaca;font-size:12px;}
.stTabs [aria-selected="true"] {background:#15375a !important;color:#eaf6ff !important;}
hr {border-color:rgba(99,151,201,.16);}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# Session state
for key, default in {
    "page": "Login",
    "logged_in": False,
    "user_email": "",
    "videos": [],
    "processing_status": {},
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

PAGES = {
    "Dashboard": "⌂  Analysis Dashboard",
    "Upload": "⇧  Upload Recorded Videos",
    "Processing": "◉  Process Videos",
}


def set_page(page: str):
    st.session_state.page = page
    st.rerun()


def hero(title: str, subtitle: str, kicker: str = "AI SURVEILLANCE INTELLIGENCE"):
    st.markdown(
        f"<div class='hero'><div class='hero-kicker'>{kicker}</div><h1>{title}</h1><p>{subtitle}</p></div>",
        unsafe_allow_html=True,
    )


def metric(label: str, value: str, note: str, icon: str):
    st.markdown(
        f"<div class='metric-card'><div class='metric-top'><span>{label}</span><span class='metric-icon'>{icon}</span></div>"
        f"<div class='metric-value'>{value}</div><div class='metric-foot'>{note}</div></div>",
        unsafe_allow_html=True,
    )


def panel_heading(title: str, subtitle: str = ""):
    st.markdown(
        f"<div class='panel-title'>{title}</div><div class='panel-sub'>{subtitle}</div>",
        unsafe_allow_html=True,
    )


def empty_panel(title: str, description: str, icon: str = "⌁"):
    st.markdown(
        f"<div class='panel' style='text-align:center;padding:32px 18px'>"
        f"<div style='font-size:32px;color:#36bdf4;margin-bottom:8px'>{icon}</div>"
        f"<div class='panel-title'>{title}</div><div class='panel-sub' style='margin:7px auto 0;max-width:540px'>{description}</div></div>",
        unsafe_allow_html=True,
    )


def sidebar():
    with st.sidebar:
        st.markdown("<div class='brand-mark'>🛡️</div><div class='brand-title'>SURVEILLANCE<span style='color:#25b9f4'> AI</span></div><div class='brand-sub'>Anomaly Detection & Evidence Tracking</div>", unsafe_allow_html=True)
        st.markdown("<div class='nav-caption'>Workspace</div>", unsafe_allow_html=True)
        for page, label in PAGES.items():
            if st.button(label, key=f"nav_{page}", use_container_width=True):
                set_page(page)
        st.markdown("<div class='nav-caption'>Account</div>", unsafe_allow_html=True)
        st.markdown(
            f"<div style='padding:12px;border:1px solid #203b59;border-radius:12px;background:#0d1c30'>"
            f"<div style='font-size:10px;color:#718eaf;letter-spacing:1px'>SIGNED IN AS</div>"
            f"<div style='font-size:12px;color:#e6f1ff;margin-top:5px;word-break:break-word'>{st.session_state.user_email}</div></div>",
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)
        if st.button("↪  Logout", key="logout_btn", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.page = "Login"
            st.rerun()
        st.markdown("<div style='height:22px'></div><div class='info-strip'><span class='status-dot'></span>Workspace interface online<br><span style='font-size:10px;color:#7795b6'>AI processing connects in backend phase</span></div>", unsafe_allow_html=True)


# Authentication screens
if not st.session_state.logged_in:
    left, right = st.columns([1.08, 0.92], gap="large")
    with left:
        st.markdown("<div style='padding:24px 6px 10px'><div class='brand-mark'>🛡️</div><div class='hero-kicker'>FINAL YEAR PROJECT · AI VISION</div><h1 style='font-size:38px;line-height:1.12;margin:12px 0'>Intelligent video analysis.<br><span style='color:#24b9f4'>Evidence you can trace.</span></h1><p style='color:#9db6d3;font-size:15px;line-height:1.8;max-width:550px'>Analyze recorded camera footage, follow person tracks across camera views, identify unusual sections and organize related video evidence in one workspace.</p></div>", unsafe_allow_html=True)
        if HERO_IMAGE.exists():
            st.image(str(HERO_IMAGE), use_container_width=True)
        st.markdown("<div style='color:#718eae;font-size:11px;margin-top:8px;letter-spacing:1px'>RECORDED VIDEO ANALYSIS · PERSON RE-IDENTIFICATION · EVIDENCE TIMELINE</div>", unsafe_allow_html=True)
    with right:
        st.markdown("<div style='height:26px'></div>", unsafe_allow_html=True)
        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        mode = st.radio("Access workspace", ["Login", "Register User"], horizontal=True, label_visibility="collapsed")
        st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
        if mode == "Login":
            st.markdown("<h2 style='margin:0'>Welcome back</h2><p style='color:#819bb9;font-size:13px'>Sign in to continue to your analysis workspace.</p>", unsafe_allow_html=True)
            with st.form("login_form", clear_on_submit=False):
                email = st.text_input("Email address", placeholder="name@example.com")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submit = st.form_submit_button("Sign in to workspace", use_container_width=True)
                if submit:
                    if not email or not password:
                        st.error("Enter your email and password to continue.")
                    else:
                        st.session_state.user_email = email.strip()
                        st.session_state.logged_in = True
                        st.session_state.page = "Dashboard"
                        st.rerun()
        else:
            st.markdown("<h2 style='margin:0'>Create your account</h2><p style='color:#819bb9;font-size:13px'>Register to access the recorded-video analysis workspace.</p>", unsafe_allow_html=True)
            with st.form("register_form", clear_on_submit=False):
                name = st.text_input("Full name", placeholder="Your name")
                email = st.text_input("Email address", placeholder="name@example.com", key="reg_email")
                password = st.text_input("Create password", type="password", key="reg_password")
                confirm = st.text_input("Confirm password", type="password")
                submit = st.form_submit_button("Create account", use_container_width=True)
                if submit:
                    if not name or not email or not password:
                        st.error("Please complete all required fields.")
                    elif password != confirm:
                        st.error("Passwords do not match.")
                    else:
                        st.session_state.user_email = email.strip()
                        st.session_state.logged_in = True
                        st.session_state.page = "Dashboard"
                        st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center;color:#587493;font-size:10px;margin-top:14px'>FYP RESEARCH PROTOTYPE · AUTHENTICATION DEMO ONLY</p>", unsafe_allow_html=True)
    st.stop()

sidebar()
page = st.session_state.page

if page == "Dashboard":
    # Banner image is intentionally a visual only; no fake model output is implied.
    if HERO_IMAGE.exists():
        st.image(str(HERO_IMAGE), use_container_width=True)
    hero(
        "AI-Based Anomaly Detection & Evidence Tracking",
        "A unified workspace for recorded video clips, person tracking, possible cross-camera matches and reviewable evidence.",
        "MULTI-CAMERA VIDEO INTELLIGENCE",
    )
    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)
    count = len(st.session_state.videos)
    a,b,c,d = st.columns(4, gap="medium")
    with a: metric("RECORDED CLIPS", str(count), "Uploaded in this session", "▣")
    with b: metric("CAMERA VIEWS", str(count), "Logical IDs assigned to clips", "◉")
    with c: metric("PERSON TRACKS", "—", "Available after AI integration", "♙")
    with d: metric("ANOMALOUS SECTIONS", "—", "Available after AI integration", "⚠")
    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    col1, col2 = st.columns([1.15, .85], gap="large")
    with col1:
        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        panel_heading("Analysis workspace", "Open a section of the analysis dashboard.")
        tabs = st.tabs(["Person Tracks", "Anomalous Sections", "Cross-Camera Matches", "Related Clips", "Evidence Timeline"])
        with tabs[0]:
            if count:
                st.info("Person track results will appear here after the tracking backend is connected.")
                st.dataframe(pd.DataFrame([{"Camera": f"Camera {i+1}", "Video clip": v.name, "Track results": "Awaiting processing"} for i,v in enumerate(st.session_state.videos)]), use_container_width=True, hide_index=True)
            else: st.caption("No person tracks yet. Upload recorded video clips to begin.")
        with tabs[1]:
            st.caption("Anomalous video sections, timestamps and review status will appear here after anomaly analysis is integrated.")
            st.dataframe(pd.DataFrame(columns=["Event", "Camera", "Start time", "End time", "Review status"]), use_container_width=True, hide_index=True)
        with tabs[2]:
            st.caption("Possible cross-camera identity candidates will be displayed with similarity and review information.")
            st.dataframe(pd.DataFrame(columns=["Source track", "Candidate track", "Camera views", "Similarity", "Status"]), use_container_width=True, hide_index=True)
        with tabs[3]:
            if count:
                st.dataframe(pd.DataFrame([{"Camera ID": f"Camera {i+1}", "Related video clip": v.name, "Type": v.type or "video"} for i,v in enumerate(st.session_state.videos)]), use_container_width=True, hide_index=True)
            else: st.caption("Related video clips will be listed here.")
        with tabs[4]:
            st.caption("Evidence events will be organized chronologically with links to the relevant video clips.")
            st.dataframe(pd.DataFrame(columns=["Timestamp", "Camera", "Evidence item", "Related event"]), use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        panel_heading("System workflow", "The analysis pipeline planned for this prototype.")
        workflow = [
            ("01", "Recorded video input", "Upload clips and assign logical camera IDs."),
            ("02", "Person detection", "Locate people in sampled video frames."),
            ("03", "Within-camera tracking", "Build person tracklets for each camera view."),
            ("04", "Anomaly analysis", "Highlight potentially unusual video sections."),
            ("05", "Cross-camera matching", "Search for possible matches across camera views."),
            ("06", "Evidence timeline", "Review related clips and event timestamps."),
        ]
        for n,title,desc in workflow:
            st.markdown(f"<div style='display:flex;gap:12px;padding:10px 0;border-bottom:1px solid rgba(94,145,190,.13)'><div style='color:#39bdf5;font:700 12px Space Grotesk;padding-top:2px'>{n}</div><div><div style='font-size:13px;color:#e8f2ff;font-weight:700'>{title}</div><div style='font-size:11px;color:#7f9bb9;margin-top:3px'>{desc}</div></div></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
    f1,f2,f3 = st.columns(3)
    with f1:
        st.markdown("<div class='feature-tile'><div class='feature-icon'>🧍</div><div class='feature-name'>Person Re-Identification</div><div class='feature-desc'>Review possible appearances of the same person across different camera views.</div></div>", unsafe_allow_html=True)
    with f2:
        st.markdown("<div class='feature-tile'><div class='feature-icon'>⚠️</div><div class='feature-name'>Anomaly Detection</div><div class='feature-desc'>Identify candidate sections that may need human review.</div></div>", unsafe_allow_html=True)
    with f3:
        st.markdown("<div class='feature-tile'><div class='feature-icon'>🗂️</div><div class='feature-name'>Evidence Tracking</div><div class='feature-desc'>Keep related clips, timestamps and analysis references together.</div></div>", unsafe_allow_html=True)

elif page == "Upload":
    hero("Upload Recorded Video Clips", "Add two or more recorded camera views to prepare a multi-camera analysis session.", "VIDEO INPUT")
    st.markdown("<div class='info-strip'>ⓘ  This prototype accepts recorded video files only. Each uploaded clip receives a logical Camera ID. It does not connect to physical CCTV hardware or live RTSP streams.</div>", unsafe_allow_html=True)
    st.markdown("<div style='height:18px'></div>", unsafe_allow_html=True)
    uploaded = st.file_uploader("Select recorded video clips", type=["mp4", "avi", "mov", "mkv"], accept_multiple_files=True, help="Supported formats: MP4, AVI, MOV and MKV.")
    if uploaded:
        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        panel_heading("Selected clips", f"{len(uploaded)} file(s) selected for this session.")
        st.dataframe(pd.DataFrame([{"File name": v.name, "Size (MB)": round(v.size / 1048576, 2), "Format": v.type or "Video", "Assigned camera": f"Camera {len(st.session_state.videos)+i+1}"} for i,v in enumerate(uploaded)]), use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)
    if st.button("＋  Add videos to analysis workspace", disabled=not uploaded, use_container_width=False):
        existing = {v.name for v in st.session_state.videos}
        new_files = [v for v in uploaded if v.name not in existing]
        st.session_state.videos.extend(new_files)
        for v in new_files:
            st.session_state.processing_status[v.name] = "Uploaded"
        st.success(f"{len(new_files)} video clip(s) added to the workspace.")
        st.rerun()
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    st.markdown("<div class='panel'>", unsafe_allow_html=True)
    panel_heading("Current video inputs", "Camera IDs are assigned in upload order for this analysis session.")
    if st.session_state.videos:
        st.dataframe(pd.DataFrame([{"Camera ID": f"Camera {i+1}", "Recorded clip": v.name, "File size (MB)": round(v.size/1048576,2), "Status": st.session_state.processing_status.get(v.name,"Uploaded")} for i,v in enumerate(st.session_state.videos)]), use_container_width=True, hide_index=True)
    else:
        empty_panel("No clips uploaded yet", "Select recorded video files above. You can upload multiple camera views in one session.", "⇧")
    st.markdown("</div>", unsafe_allow_html=True)

elif page == "Processing":
    hero("Process Recorded Videos", "Review the uploaded clips and prepare them for the AI analysis pipeline.", "PROCESSING WORKSPACE")
    if not st.session_state.videos:
        empty_panel("No recorded videos available", "Upload your recorded camera clips first. They will appear here with their assigned Camera IDs.", "◉")
        if st.button("Go to video upload"):
            set_page("Upload")
    else:
        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        panel_heading("Input queue", "Uploaded clips waiting for processing.")
        st.dataframe(pd.DataFrame([{"Camera ID": f"Camera {i+1}", "Video clip": v.name, "File size (MB)": round(v.size/1048576,2), "Current status": st.session_state.processing_status.get(v.name,"Uploaded")} for i,v in enumerate(st.session_state.videos)]), use_container_width=True, hide_index=True)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<div style='height:14px'></div>", unsafe_allow_html=True)
        st.markdown("<div class='panel'>", unsafe_allow_html=True)
        panel_heading("Processing setup", "These settings are interface placeholders until the video-processing backend is connected.")
        x,y,z = st.columns(3)
        with x: st.selectbox("Frame sampling", ["Every frame", "Every 2nd frame", "Every 5th frame"])
        with y: st.selectbox("Frame resolution", ["Original", "1280 × 720", "960 × 540"])
        with z: st.selectbox("Timestamp handling", ["Use video timestamps", "Start from 00:00:00"])
        if st.button("Start video processing", use_container_width=True):
            for v in st.session_state.videos:
                st.session_state.processing_status[v.name] = "Queued — backend integration pending"
            st.info("The clips have been marked as queued in this UI prototype. Detection and tracking are not running yet; the AI backend must be integrated first.")
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div style='margin-top:34px;border-top:1px solid rgba(93,147,198,.16);padding-top:13px;color:#587493;font-size:10px;letter-spacing:.8px'>AI-BASED ANOMALY DETECTION & EVIDENCE TRACKING USING PERSON RE-IDENTIFICATION · FYP RESEARCH PROTOTYPE</div>", unsafe_allow_html=True)
