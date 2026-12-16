import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Aegis | AI-Based Anomaly Detection",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ----------------------------- Styling ------------------------------------
st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp { background: #0b1120; color: #e5eaf5; }
[data-testid="stSidebar"] { background: #101a2d; border-right: 1px solid #24334d; }
[data-testid="stHeader"] { background: rgba(11,17,32,.92); }
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; max-width: 1500px; }
.hero { background: linear-gradient(115deg,#142642,#17213a 65%,#1b2e4c); border: 1px solid #2b4265; padding: 24px 26px; border-radius: 16px; margin-bottom: 20px; }
.hero h1 { margin: 0; color: #f4f7ff; font-size: 28px; }
.hero p { color: #a9bad4; margin: 7px 0 0; }
.metric { background:#121e33; border:1px solid #263954; border-radius:13px; padding:16px 18px; min-height:105px; }
.metric-label { color:#9eafca; font-size:12px; letter-spacing:.5px; }
.metric-value { color:#f4f7ff; font-size:28px; font-weight:700; margin-top:7px; }
.metric-note { color:#6ed6b0; font-size:12px; margin-top:3px; }
.panel { background:#111d31; border:1px solid #263954; border-radius:13px; padding:17px; }
.muted { color:#9eafca; font-size:13px; }
.stButton>button { border-radius:9px; border:1px solid #315b8e; background:#1d4d80; color:white; }
.stButton>button:hover { background:#28649f; border-color:#4b8bc8; color:white; }
[data-testid="stFileUploader"] { background:#111d31; border:1px dashed #385577; border-radius:12px; padding:10px; }
h1,h2,h3 { color:#f1f5ff; }
hr { border-color:#263954; }
[data-baseweb="tab-list"] { gap:8px; }
[data-baseweb="tab"] { background:#121e33; border-radius:8px 8px 0 0; padding:9px 14px; }
</style>
""", unsafe_allow_html=True)

# ----------------------------- State --------------------------------------
if "page" not in st.session_state:
    st.session_state.page = "Login"
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "user_email" not in st.session_state:
    st.session_state.user_email = ""
if "videos" not in st.session_state:
    st.session_state.videos = []
if "processing_requested" not in st.session_state:
    st.session_state.processing_requested = False

MAIN_PAGES = ["Analysis Dashboard", "Upload Recorded Video Clips", "Process Recorded Videos"]

# ----------------------------- Helpers ------------------------------------
def header(title, subtitle):
    st.markdown(
        f"<div class='hero'><h1>{title}</h1><p>{subtitle}</p></div>",
        unsafe_allow_html=True,
    )


def metric(label, value, note=""):
    st.markdown(
        f"<div class='metric'><div class='metric-label'>{label}</div>"
        f"<div class='metric-value'>{value}</div><div class='metric-note'>{note}</div></div>",
        unsafe_allow_html=True,
    )


def empty_state(title, message):
    st.markdown(
        f"<div class='panel' style='text-align:center;padding:30px 18px'>"
        f"<div style='font-size:28px;color:#6e91bd'>◈</div><h3>{title}</h3>"
        f"<div class='muted'>{message}</div></div>",
        unsafe_allow_html=True,
    )


def go(page):
    st.session_state.page = page
    st.rerun()


def video_rows():
    return [
        {
            "Camera ID": f"Camera {i + 1}",
            "Recorded Video": item["name"],
            "Size (MB)": item["size_mb"],
            "Status": "Uploaded",
        }
        for i, item in enumerate(st.session_state.videos)
    ]

# ----------------------------- Sidebar ------------------------------------
if st.session_state.authenticated:
    with st.sidebar:
        st.markdown(
            "<div style='font-size:11px;color:#7f9abb;letter-spacing:2px'>AI SURVEILLANCE PLATFORM</div>"
            "<div style='font-size:25px;font-weight:800;color:#f3f7ff;margin:4px 0'>◈ AEGIS</div>"
            "<div style='font-size:12px;color:#9eafca;margin-bottom:22px'>Multi-Camera Intelligence</div>",
            unsafe_allow_html=True,
        )
        st.markdown("<div class='muted' style='letter-spacing:1.5px;margin-bottom:8px'>WORKSPACE</div>", unsafe_allow_html=True)
        for page_name in MAIN_PAGES:
            label = ("▣  " if st.session_state.page == page_name else "▫  ") + page_name
            if st.button(label, key=f"nav_{page_name}", use_container_width=True):
                go(page_name)
        st.markdown("---")
        st.markdown(
            f"<div class='muted'>SIGNED IN</div><div style='font-size:13px;color:#e5eaf5;margin-top:4px'>{st.session_state.user_email}</div>",
            unsafe_allow_html=True,
        )
        if st.button("Log out", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.user_email = ""
            go("Login")

# ----------------------------- Authentication ----------------------------
if st.session_state.page == "Login" or not st.session_state.authenticated:
    if st.session_state.page not in ["Login", "Register"]:
        st.session_state.page = "Login"
    if st.session_state.page == "Login":
        st.markdown(
            "<div style='max-width:540px;margin:6vh auto 18px' class='hero'>"
            "<div style='font-size:11px;letter-spacing:2px;color:#8eb4dd'>AEGIS WORKSPACE</div>"
            "<h1 style='margin-top:8px'>Welcome back</h1>"
            "<p>Sign in to review recorded-video analysis and evidence.</p></div>",
            unsafe_allow_html=True,
        )
        with st.form("login_form"):
            email = st.text_input("Email address", placeholder="name@example.com")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login", use_container_width=True)
            if submitted:
                if not email or not password:
                    st.error("Enter your email address and password.")
                else:
                    st.session_state.user_email = email
                    st.session_state.authenticated = True
                    st.session_state.page = "Analysis Dashboard"
                    st.rerun()
        st.caption("Prototype interface: authentication is a demo and is not connected to a user database.")
        if st.button("Create a new account"):
            go("Register")
    else:
        st.markdown(
            "<div style='max-width:540px;margin:6vh auto 18px' class='hero'>"
            "<div style='font-size:11px;letter-spacing:2px;color:#8eb4dd'>AEGIS WORKSPACE</div>"
            "<h1 style='margin-top:8px'>Register User</h1>"
            "<p>Create an account to access the analysis workspace.</p></div>",
            unsafe_allow_html=True,
        )
        with st.form("register_form"):
            name = st.text_input("Full name")
            email = st.text_input("Email address")
            password = st.text_input("Password", type="password")
            confirm = st.text_input("Confirm password", type="password")
            submitted = st.form_submit_button("Register", use_container_width=True)
            if submitted:
                if not name or not email or not password:
                    st.error("Please complete all required fields.")
                elif password != confirm:
                    st.error("Passwords do not match.")
                else:
                    st.session_state.user_email = email
                    st.session_state.authenticated = True
                    st.session_state.page = "Analysis Dashboard"
                    st.rerun()
        st.caption("Prototype interface: registration is not yet saved to a database.")
        if st.button("Back to Login"):
            go("Login")

# ----------------------------- Upload -------------------------------------
elif st.session_state.page == "Upload Recorded Video Clips":
    header(
        "Upload Recorded Video Clips",
        "Upload short recorded clips from different camera views for offline analysis.",
    )
    st.info(
        "Each uploaded clip is assigned a logical Camera ID (Camera 1, Camera 2, ...). "
        "The prototype does not connect to physical CCTV devices or live RTSP streams."
    )
    files = st.file_uploader(
        "Choose recorded video files",
        type=["mp4", "avi", "mov", "mkv"],
        accept_multiple_files=True,
        help="Supported formats: MP4, AVI, MOV and MKV.",
    )
    if st.button("Upload selected clips", disabled=not files, use_container_width=False):
        existing = {v["name"] for v in st.session_state.videos}
        new_items = []
        for file in files:
            if file.name not in existing:
                new_items.append({"name": file.name, "size_mb": round(file.size / 1048576, 2)})
                existing.add(file.name)
        st.session_state.videos.extend(new_items)
        st.success(f"{len(new_items)} new video clip(s) added to this session.")
        st.rerun()

    st.subheader("Uploaded clips")
    if st.session_state.videos:
        st.dataframe(video_rows(), use_container_width=True, hide_index=True)
        st.caption("Camera IDs are assigned in upload order for this session.")
    else:
        empty_state("No video clips uploaded", "Upload recorded video clips to start the project workflow.")

# ----------------------------- Processing ---------------------------------
elif st.session_state.page == "Process Recorded Videos":
    header(
        "Process Recorded Videos",
        "Prepare uploaded clips for person detection, within-camera tracking, anomaly analysis and cross-camera matching.",
    )
    if not st.session_state.videos:
        empty_state("No input videos", "Upload recorded video clips before starting video processing.")
    else:
        st.subheader("Input video queue")
        st.dataframe(
            [
                {**row, "Processing status": "Demo / backend pending"}
                for row in video_rows()
            ],
            use_container_width=True,
            hide_index=True,
        )
        st.markdown("<div class='panel'><h3>Processing workflow</h3><p class='muted'>The following operations will run when the AI backend is connected.</p><p>01 · Read video frames and timestamps</p><p>02 · Detect persons in each frame</p><p>03 · Track persons within each camera view</p><p>04 · Detect anomalous video sections</p><p>05 · Search possible cross-camera person matches</p><p>06 · Prepare results for the analysis dashboard</p></div>", unsafe_allow_html=True)
        if st.button("Start Video Processing", type="primary"):
            st.session_state.processing_requested = True
            st.info("Processing request recorded in the prototype UI. Actual AI processing will be enabled after backend integration.")
        if st.session_state.processing_requested:
            st.warning("Backend not connected yet — no detection, tracking or matching has been executed.")

# ----------------------------- Analysis Dashboard -------------------------
elif st.session_state.page == "Analysis Dashboard":
    header(
        "Analysis Dashboard",
        "Review person tracks, anomalous sections, possible cross-camera matches and supporting video evidence.",
    )
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        metric("UPLOADED VIDEO CLIPS", len(st.session_state.videos), "Current analysis session")
    with c2:
        metric("PERSON TRACKS", "—", "Available after processing")
    with c3:
        metric("ANOMALOUS SECTIONS", "—", "Available after analysis")
    with c4:
        metric("CROSS-CAMERA MATCHES", "—", "Candidate matches")

    if not st.session_state.videos:
        st.write("")
        empty_state("Analysis is not available yet", "Upload recorded video clips and process them to populate the analysis views.")
        if st.button("Go to Upload Recorded Video Clips"):
            go("Upload Recorded Video Clips")

    st.markdown("### Analysis views")
    tabs = st.tabs([
        "Person Tracks",
        "Anomalous Sections",
        "Possible Cross-Camera Matches",
        "Related Video Clips",
        "Evidence Timeline",
    ])

    # View Person Tracks
    with tabs[0]:
        st.markdown("#### Person Tracks")
        st.caption("Within-camera person tracks and their local track identifiers.")
        if st.session_state.videos:
            selected_camera = st.selectbox(
                "Camera view",
                [f"Camera {i + 1} — {v['name']}" for i, v in enumerate(st.session_state.videos)],
                key="tracks_camera",
            )
            st.markdown("<div class='panel'><h3>Track preview</h3><p class='muted'>Annotated frames, bounding boxes and track paths will appear here after the detection and tracking modules are integrated.</p></div>", unsafe_allow_html=True)
            st.dataframe(
                [{"Local Track ID": "—", "First timestamp": "—", "Last timestamp": "—", "Track duration": "—", "Camera": selected_camera.split(" — ")[0]}],
                use_container_width=True,
                hide_index=True,
            )
        else:
            empty_state("No person tracks", "Upload and process videos to view person tracks.")

    # View Anomalous Sections
    with tabs[1]:
        st.markdown("#### Anomalous Sections")
        st.caption("Potentially unusual sections identified in the recorded videos.")
        st.dataframe(
            [{"Event ID": "—", "Camera": "—", "Start time": "—", "End time": "—", "Anomaly score": "—", "Review status": "Awaiting analysis"}],
            use_container_width=True,
            hide_index=True,
        )
        st.info("Anomaly labels, timestamps and scores will be populated when the anomaly-detection module is connected.")

    # View Possible Cross-Camera Matches
    with tabs[2]:
        st.markdown("#### Possible Cross-Camera Matches")
        st.caption("Candidate associations between person tracks from different camera views.")
        if len(st.session_state.videos) >= 2:
            left, right = st.columns(2)
            camera_options = [f"Camera {i + 1}" for i in range(len(st.session_state.videos))]
            with left:
                st.selectbox("Source camera", camera_options, key="match_source")
            with right:
                st.selectbox("Candidate camera", camera_options, index=1, key="match_target")
        else:
            st.caption("Upload at least two camera-view videos to compare cross-camera candidates.")
        st.dataframe(
            [{"Source Track": "—", "Candidate Track": "—", "Similarity": "—", "Match status": "Awaiting analysis"}],
            use_container_width=True,
            hide_index=True,
        )
        st.caption("A cross-camera result represents a possible match, not confirmed identity.")

    # View Related Video Clips
    with tabs[3]:
        st.markdown("#### Related Video Clips")
        st.caption("Recorded clips associated with an event, person track or candidate match.")
        if st.session_state.videos:
            st.dataframe(video_rows(), use_container_width=True, hide_index=True)
            selected_clip = st.selectbox("Select a related clip", [v["name"] for v in st.session_state.videos], key="related_clip")
            st.caption(f"Selected clip: {selected_clip}. Video preview will be available when evidence linking is implemented.")
        else:
            empty_state("No related clips", "Uploaded clips will appear here when available.")

    # View Evidence Timeline
    with tabs[4]:
        st.markdown("#### Evidence Timeline")
        st.caption("Chronological view of anomalous sections and their associated video evidence.")
        st.dataframe(
            [{"Timestamp": "—", "Camera": "—", "Event": "—", "Related Track": "—", "Video Clip": "—"}],
            use_container_width=True,
            hide_index=True,
        )
        st.info("The timeline will be populated from processed anomaly events and their related clips.")

# ----------------------------- Fallback -----------------------------------
else:
    st.session_state.page = "Analysis Dashboard"
    st.rerun()

# ----------------------------- Footer -------------------------------------
st.markdown(
    "<div style='margin-top:34px;border-top:1px solid #24344e;padding-top:12px;color:#657b9b;font-size:11px'>"
    "AEGIS • FYP research prototype • Recorded-video analysis • AI backend integration pending</div>",
    unsafe_allow_html=True,
)
