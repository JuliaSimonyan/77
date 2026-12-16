
import streamlit as st
import html

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Հարց ու պատասխան",
    page_icon="💬",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "questions" not in st.session_state:
    st.session_state.questions = []

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');

:root {
    --green: #39ff88;
    --green-dark: #13b85e;
    --bg: #050807;
    --card: #0c1410;
    --border: rgba(57, 255, 136, 0.25);
    --text: #ecfff3;
    --muted: #a3b8aa;
}

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, #10251a 0%, transparent 48%),
        var(--bg);
    color: var(--text);
    font-family: 'Montserrat', sans-serif;
}

html, body, [class*="css"] {
    font-family: 'Montserrat', sans-serif;
}

/* Hide header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Hero */
.hero {
    text-align: center;
    padding: 75px 20px 55px;
    margin-bottom: 35px;
    border-bottom: 1px solid var(--border);
    background: radial-gradient(
        ellipse at center,
        rgba(57, 255, 136, 0.12),
        transparent 68%
    );
}

.hero h1 {
    color: var(--green);
    font-size: clamp(34px, 5vw, 55px);
    font-weight: 800;
    letter-spacing: 1px;
    text-shadow: 0 0 25px rgba(57,255,136,0.35);
    margin-bottom: 12px;
}

.hero p {
    color: #b7d3c1;
    font-size: 16px;
}

/* Main card */
.main-card {
    background: linear-gradient(145deg, #101b14, #080e0b);
    border: 1px solid var(--border);
    border-radius: 22px;
    padding: 35px;
    box-shadow: 0 0 35px rgba(57,255,136,0.07);
}

h2, h3 {
    color: var(--green) !important;
    font-weight: 700 !important;
}

p, span, label {
    color: var(--text);
}

label {
    font-weight: 600 !important;
}

/* Text area */
div[data-testid="stTextArea"] textarea {
    background: #050a07 !important;
    color: #ffffff !important;
    border: 1px solid #246b40 !important;
    border-radius: 13px !important;
    caret-color: var(--green);
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #82998a !important;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid var(--green) !important;
    box-shadow: 0 0 15px rgba(57,255,136,0.18) !important;
}

/* All buttons, including form submit */
div.stButton > button,
div.stFormSubmitButton > button,
.stForm button {
    background: var(--green) !important;
    color: #031008 !important;
    border: 1px solid var(--green) !important;
    border-radius: 12px !important;
    font-weight: 800 !important;
    min-height: 48px;
    transition: all 0.25s ease;
}

/* Button text */
div.stButton > button *,
div.stFormSubmitButton > button *,
.stForm button * {
    color: #031008 !important;
    font-weight: 800 !important;
}

/* Button hover */
div.stButton > button:hover,
div.stFormSubmitButton > button:hover,
.stForm button:hover {
    background: #8affb8 !important;
    border-color: #8affb8 !important;
    color: #031008 !important;
    box-shadow: 0 0 22px rgba(57,255,136,0.4);
    transform: translateY(-2px);
}

/* Button focus */
div.stButton > button:focus,
div.stFormSubmitButton > button:focus {
    outline: 2px solid var(--green) !important;
    outline-offset: 3px;
}

/* Question cards */
.question-card {
    background: linear-gradient(120deg, #101d15, #0a110d);
    border: 1px solid #205c37;
    border-left: 4px solid var(--green);
    border-radius: 14px;
    padding: 22px;
    margin: 16px 0;
    box-shadow: 0 5px 20px rgba(0,0,0,0.25);
    overflow-wrap: anywhere;
}

.question-card p {
    color: #e5ffed;
    font-size: 15px;
    line-height: 1.7;
    margin: 0;
}

.question-number {
    color: var(--green);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

/* Divider */
hr {
    border-color: rgba(57,255,136,0.2) !important;
}

/* Alerts */
div[data-testid="stAlert"] {
    background: #101b14;
    border: 1px solid var(--border);
    border-radius: 12px;
    color: white;
}

/* Footer */
.footer {
    text-align: center;
    color: #82998a;
    padding: 40px 10px 20px;
    font-size: 12px;
    letter-spacing: 1px;
}

/* Mobile */
@media (max-width: 700px) {
    .hero {
        padding: 50px 10px 35px;
    }

    .main-card {
        padding: 20px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------------- HERO ----------------
st.markdown("""
<div class="hero">
    <h1>Հարց ու պատասխան</h1>
    <p>Տուր հարցդ և ստացիր պատասխան։</p>
</div>
""", unsafe_allow_html=True)


# ---------------- MAIN CARD ----------------
st.markdown('<div class="main-card">', unsafe_allow_html=True)

st.markdown(
    "<h2 style='text-align:center;'>Տուր քո հարցը</h2>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center; color:#a3b8aa;'>"
    "Գրիր քո հարցը ստորև։"
    "</p>",
    unsafe_allow_html=True
)

# ---------------- QUESTION FORM ----------------
with st.form("question_form", clear_on_submit=True):

    question = st.text_area(
        "Քո հարցը",
        placeholder="Գրիր քո հարցը...",
        height=160,
        label_visibility="collapsed"
    )

    submitted = st.form_submit_button(
        "✉ Ուղարկել հարցը",
        use_container_width=True
    )

# ---------------- PROCESS QUESTION ----------------
if submitted:
    if not question.strip():
        st.error("Գրիր քո հարցը։")
    else:
        st.session_state.questions.insert(0, question.strip())
        st.success("Հարցը հաջողությամբ ուղարկվեց։")


# ---------------- QUESTION HISTORY ----------------
st.markdown("---")
st.markdown("### 💬 Հարցերի պատմություն")

if st.session_state.questions:

    st.markdown(
        f"<p style='color:#a3b8aa;'>"
        f"Ընդհանուր հարցեր՝ {len(st.session_state.questions)}"
        f"</p>",
        unsafe_allow_html=True
    )

    for index, q in enumerate(st.session_state.questions, start=1):
        st.markdown(
            f"""
            <div class="question-card">
                <div class="question-number">
                    ՀԱՐՑ № {index}
                </div>
                <p>{html.escape(q)}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("🗑 Մաքրել բոլոր հարցերը", use_container_width=True):
        st.session_state.questions = []
        st.rerun()

else:
    st.info("Դեռ հարցեր չկան։ Գրիր քո առաջին հարցը։")


st.markdown('</div>', unsafe_allow_html=True)


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    © 2026 ՀԱՐՑ ՈՒ ՊԱՏԱՍԽԱՆ | ԿԻԲԵՌԱՆՎՏԱՆԳՈՒԹՅՈՒՆ
</div>
""", unsafe_allow_html=True)
