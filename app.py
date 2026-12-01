import streamlit as st
from collections import Counter

from backend import process_input


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PII Shield | Privacy Protection",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

defaults = {
    "sanitized_text": "",
    "counts": {},
    "total": 0,
    "scan_completed": False,
    "scanned_input": "",
    "scanner_input": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');



/* =========================
   GLOBAL - COSMIC THEME
========================= */

.stApp {
    
background:
    radial-gradient(1px 1px at 5% 12%, #FFFFFF 50%, transparent 100%),
    radial-gradient(2px 2px at 15% 75%, #C8EFFF 50%, transparent 100%),
    radial-gradient(1px 1px at 25% 35%, #FFFFFF 50%, transparent 100%),
    radial-gradient(2px 2px at 35% 85%, #BCEAFF 50%, transparent 100%),
    radial-gradient(1px 1px at 45% 15%, #FFFFFF 50%, transparent 100%),
    radial-gradient(2px 2px at 55% 55%, #C8EFFF 50%, transparent 100%),
    radial-gradient(1px 1px at 65% 25%, #FFFFFF 50%, transparent 100%),
    radial-gradient(2px 2px at 75% 80%, #BCEAFF 50%, transparent 100%),
    radial-gradient(1px 1px at 85% 40%, #FFFFFF 50%, transparent 100%),
    radial-gradient(2px 2px at 95% 15%, #C8EFFF 50%, transparent 100%),
    radial-gradient(circle at 15% 15%, rgba(65, 135, 170, 0.18), transparent 30%),
    radial-gradient(circle at 85% 75%, rgba(24, 105, 135, 0.16), transparent 35%),
    #030811;

background-size: 100% 100%;
background-attachment: fixed;


    background-attachment: fixed;
    color: #E8F0ED;
    font-family: 'Inter', sans-serif;
}


html,
body,
[class*="st-"],
button,
input,
textarea {
    font-family: 'Inter', sans-serif !important;
}


/* =========================
   MAIN LAYOUT
========================= */

.block-container {
    max-width: 1250px;
    padding-top: 3rem;
    padding-bottom: 4rem;
}


/* =========================
   TYPOGRAPHY
========================= */

h1, h2, h3, h4, h5, h6 {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 500 !important;
    letter-spacing: -0.7px;
}

h1 {
    color: #F1F5F3 !important;
    font-size: 3rem !important;
}

h2 {
    color: #E5EFEB !important;
    font-size: 1.8rem !important;
}

h3 {
    color: #D4E3DE !important;
}

p {
    color: #A3B0AC;
}

.stCaption {
    color: #788984 !important;
}


/* =========================
   HERO SECTION
========================= */

.hero-section {
    position: relative;
    padding: 35px 0 30px 0;
    margin-bottom: 20px;
}

.hero-topline {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 15px;
    margin-bottom: 65px;
}

.hero-label {
    color: #83CDBA;
    font-size: 11px;
    font-weight: 500;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-status {
    display: flex;
    align-items: center;
    gap: 9px;

    color: #79D8B8;
    font-size: 10px;
    font-weight: 500;
    letter-spacing: 1.5px;

    padding: 9px 14px;

    border: 1px solid rgba(80, 205, 170, 0.20);
    border-radius: 30px;

    background: rgba(20, 80, 62, 0.12);
}

.status-dot {
    width: 7px;
    height: 7px;

    background: #5ED6AA;
    border-radius: 50%;

    box-shadow: 0 0 10px rgba(94, 214, 170, 0.6);
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif !important;

    font-size: clamp(48px, 6vw, 82px) !important;
    font-weight: 500 !important;

    letter-spacing: -4px !important;
    line-height: 1.05 !important;

    color: #F1F5F3 !important;

    margin-bottom: 25px !important;
}

.hero-accent {
    color: #83CDBA;

    background: linear-gradient(
        110deg,
        #D1F0E5,
        #73CDB5,
        #479D8A
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.hero-description {
    max-width: 600px;

    color: #A1B2AC;
    font-size: 16px;
    font-weight: 300;
    line-height: 1.8;

    margin-bottom: 40px;
}

.hero-bottomline {
    border-top: 1px solid rgba(115, 170, 151, 0.14);

    padding-top: 20px;

    color: #62756D;
    font-size: 10px;
    letter-spacing: 2px;
    line-height: 2;
}



/* =========================
   GLASSMORPHISM CARDS
========================= */

div[data-testid="stMetric"] {
    background: rgba(15, 29, 43, 0.48) !important;

    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);

    border: 1px solid rgba(145, 210, 235, 0.20);
    border-radius: 14px;

    padding: 24px;

    box-shadow:
        0 8px 32px rgba(0, 0, 0, 0.20),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);

    transition: all 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(100, 210, 240, 0.45);
    background: rgba(20, 42, 58, 0.62) !important;
}

div[data-testid="stMetricLabel"] {
    color: #9BB8C5 !important;
    font-size: 12px !important;
    letter-spacing: 1px;
    text-transform: uppercase;
}

div[data-testid="stMetricValue"] {
    color: #E8F5FF !important;
    font-family: 'Space Grotesk', sans-serif !important;
}


/* =========================
   INPUT AREA
========================= */

.stTextArea textarea {
    background: rgba(8, 14, 12, 0.85) !important;
    color: #DCE9E4 !important;

    border: 1px solid rgba(117, 164, 150, 0.20) !important;
    border-radius: 12px !important;

    font-family: 'Inter', sans-serif !important;
    font-size: 14px !important;
    line-height: 1.8 !important;

    transition:
        border-color 0.2s ease,
        box-shadow 0.2s ease;
}

.stTextArea textarea:focus {
    border: 1px solid rgba(69, 209, 176, 0.55) !important;

    box-shadow:
        0 0 15px rgba(54, 188, 155, 0.06) !important;
}


/* =========================
   BUTTONS
========================= */

.stButton button {
    height: 46px;
    border-radius: 8px;

    background: #101715;
    color: #DDEAE5;

    border: 1px solid rgba(125, 166, 154, 0.18);

    font-family: 'Inter', sans-serif !important;
    font-weight: 500;

    transition:
        background 0.2s ease,
        color 0.2s ease,
        border-color 0.2s ease,
        box-shadow 0.2s ease,
        transform 0.2s ease;
}

.stButton button:hover {
    background: #17231F;
    color: #67D9BD;

    border-color: rgba(67, 211, 176, 0.45);

    transform: translateY(-1px);
}

.stButton button:active {
    transform: translateY(0);
}


/* PRIMARY BUTTON */

.stButton button[kind="primary"] {
    background: linear-gradient(
        135deg,
        #B6E7D9,
        #70CDB5
    );

    color: #07100D !important;
    border: none;

    font-weight: 600;
    letter-spacing: 0.3px;

    box-shadow: 0 0 20px rgba(80, 205, 170, 0.08);
}

.stButton button[kind="primary"]:hover {
    background: linear-gradient(
        135deg,
        #D0F4E8,
        #8AE0C7
    );

    color: #07100D !important;

    box-shadow: 0 0 25px rgba(80, 205, 170, 0.20);
}


/* =========================
   DOWNLOAD BUTTON
========================= */

.stDownloadButton button {
    height: 46px;
    border-radius: 8px;

    background: #101715;
    color: #B6E7D9;

    border: 1px solid rgba(91, 201, 171, 0.30);

    font-family: 'Inter', sans-serif !important;
    font-weight: 500;

    transition: all 0.2s ease;
}

.stDownloadButton button:hover {
    background: #182520;
    border-color: #62CDB0;
    color: #D7F5EA;
}



/* =========================
   GLASS ALERTS
========================= */

div[data-testid="stAlert"] {
    background: rgba(15, 32, 46, 0.48) !important;

    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);

    border: 1px solid rgba(120, 195, 225, 0.20);
    border-radius: 12px;
}



/* =========================
   DIVIDERS
========================= */

hr {
    border-color: rgba(125, 166, 154, 0.12) !important;
}


/* =========================
   FOOTER
========================= */

.footer {
    color: #65756F;
    text-align: center;

    font-size: 11px;
    letter-spacing: 1.5px;
    line-height: 2;

    padding-top: 25px;
}


/* =========================
   SCROLLBAR
========================= */

::-webkit-scrollbar {
    width: 6px;
}

::-webkit-scrollbar-track {
    background: #050807;
}

::-webkit-scrollbar-thumb {
    background: #263B34;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #426B5D;
}


/* =========================
   RESPONSIVE
========================= */

@media (max-width: 768px) {

    .block-container {
        padding-top: 1.5rem;
    }

    .hero-topline {
        margin-bottom: 40px;
    }

    .hero-title {
        letter-spacing: -2px !important;
    }

    .hero-description {
        font-size: 14px;
    }

    .hero-bottomline {
        font-size: 9px;
        letter-spacing: 1px;
    }

}
/* SIDEBAR DESIGN */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #080D0B 0%,
        #0C1411 55%,
        #101B17 100%
    );
    border-right: 1px solid rgba(131, 205, 186, 0.15);
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #83CDBA !important;
    font-family: 'Space Grotesk', sans-serif;
}

[data-testid="stSidebar"] p {
    color: #B5C5BE;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(131, 205, 186, 0.15);
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
    color: #DCE8E2;
}

[data-testid="stSidebar"] small {
    color: #84948D;
}

/* COSMIC HERO DESIGN */

.cosmic-hero {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 30px;
    padding: 45px;
    min-height: 330px;
    background: linear-gradient(
        120deg,
        rgba(5, 15, 27, 0.92),
        rgba(10, 29, 43, 0.72)
    );
    border: 1px solid rgba(110, 205, 235, 0.15);
    border-radius: 18px;
    overflow: hidden;
}

.cosmic-hero h1 {
    font-size: clamp(32px, 4vw, 55px) !important;
    color: #F2F8FF !important;
    letter-spacing: -2px;
}

.cosmic-hero p {
    color: #8DD9E8;
    font-size: 16px;
}

.cosmic-globe {
    width: 260px;
    min-width: 180px;
    filter: drop-shadow(0 0 20px rgba(85, 200, 255, 0.45));
}

@media (max-width: 650px) {
    .cosmic-hero {
        flex-direction: column;
        text-align: center;
    }

    .cosmic-globe {
        width: 190px;
    }
}
/* Restore Streamlit's Material Icons */
[data-testid="stIconMaterial"] {
    font-family: "Material Symbols Rounded" !important;
    font-weight: normal !important;
    font-style: normal !important;
    white-space: nowrap;
    direction: ltr;
    -webkit-font-feature-settings: "liga";
    -webkit-font-smoothing: antialiased;
}
</style>
""", unsafe_allow_html=True)
# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("PII SHIELD")
    st.caption("PRIVACY PROTECTION SYSTEM")

    st.divider()

    st.subheader("NAVIGATION")

    st.markdown("›  **Text Scanner**")

    st.divider()

    st.subheader("DETECTION MODULES")

    st.markdown("""
    Email Addresses

    Phone Numbers

    PAN Numbers

    Aadhaar Numbers

    Passwords

    API Keys
    """)

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("Scanner Operational")

    st.divider()

    st.caption("PRIVACY FIRST")
    st.caption("SECURE • DETECT • REDACT")

# --------------------------------------------------
# HERO HEADER
# --------------------------------------------------

st.markdown(
    """
    <div style="padding: 30px; background-color: #101715; border-radius: 12px;">
        <h1 style="color: white;">Privacy Deserves Protection.</h1>
        <p style="color: #83CDBA;">
            Identify and secure sensitive information.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
st.divider()


# --------------------------------------------------
# TEXT SCANNER
# --------------------------------------------------

st.subheader("Text Scanner")

st.caption(
    "Enter text below to identify and protect sensitive information."
)
# --------------------------------------------------
# CLEAR FUNCTION
# --------------------------------------------------

def clear_scan():

    st.session_state["scanner_input"] = ""
    st.session_state["sanitized_text"] = ""
    st.session_state["counts"] = {}
    st.session_state["total"] = 0
    st.session_state["scan_completed"] = False
    st.session_state["scanned_input"] = ""

user_text = st.text_area(
    "Enter text to scan",
    placeholder="Paste your text here...",
    height=220,
    label_visibility="collapsed",
    key="scanner_input"
)


# Buttons

button_col1, button_col2 = st.columns([3, 1])

with button_col1:
    scan_clicked = st.button(
        "Scan & Protect",
        type="primary",
        use_container_width=True
    )

with button_col2:
    st.button(
        "Clear",
        use_container_width=True,
        on_click=clear_scan
    )





# --------------------------------------------------
# SCAN ACTION
# --------------------------------------------------

if scan_clicked:

    if not user_text.strip():

        st.warning("Please enter text before scanning.")

        st.session_state["scan_completed"] = False

    else:

        try:

            with st.spinner("Analyzing text..."):

                result = process_input(user_text)

            # Check backend response

            if not result.get("success", False):

                st.session_state["scan_completed"] = False

                st.error("The backend could not process the input.")

            else:

                sanitized_text = result["sanitized_text"]
                detections = result["detections"]

                # Count detections by category

                counts = Counter(
                    item["type"] for item in detections
                )

                total = result["total_detections"]

                # Save results

                st.session_state["sanitized_text"] = sanitized_text
                st.session_state["counts"] = dict(counts)
                st.session_state["total"] = total
                st.session_state["scan_completed"] = True
                st.session_state["scanned_input"] = user_text

                st.success("Scan completed successfully.")

        except Exception as error:

            st.session_state["scan_completed"] = False

            st.error(
                f"An error occurred during scanning: {error}"
            )
# --------------------------------------------------
# RESULTS
# --------------------------------------------------

# Only display results if they belong to the current input.

results_are_current = (
    st.session_state["scan_completed"]
    and st.session_state["scanned_input"] == user_text
)


if results_are_current:

    st.divider()

    st.subheader("Detection Results")

    # Summary metrics

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Total detections",
            st.session_state["total"]
        )

    with col2:

        if st.session_state["total"] > 0:

            st.metric(
                "Security status",
                "Sensitive data found"
            )

        else:

            st.metric(
                "Security status",
                "No PII detected"
            )


    # Detection breakdown

    counts = st.session_state["counts"]

    if counts:

        st.markdown("### Detection Breakdown")

        columns = st.columns(min(len(counts), 4))

        for index, (category, count) in enumerate(counts.items()):

            with columns[index % len(columns)]:

                st.metric(
                    category.replace("_", " ").title(),
                    count
                )

    else:

        st.info("No sensitive information was detected.")


    # Protected output

    st.divider()

    st.subheader("Protected Output")

    cleaned_text = st.session_state["sanitized_text"]

    st.text_area(
        "Sanitized text",
        value=cleaned_text,
        height=220,
        disabled=True,
        key="output_text"
    )


    # Download

    st.download_button(
        label="Download Protected File",
        data=cleaned_text,
        file_name="sanitized_text.txt",
        mime="text/plain",
        use_container_width=True
    )


elif st.session_state["scan_completed"] and user_text != st.session_state["scanned_input"]:

    st.info(
        "The input has changed. Scan again to generate updated results."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown(
    """
    <div class="footer">
        PII SHIELD | PRIVACY PROTECTION
        <br>
        CYBERSECURITY PROJECT
    </div>
    """,
    unsafe_allow_html=True
)