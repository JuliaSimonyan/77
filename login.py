
import streamlit as st
import re

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Մուտք գործել | ԿիբերՊաշտպան",
    page_icon="🔐",
    layout="centered"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(circle at 50% 15%, rgba(0, 230, 118, 0.10), transparent 35%),
        #050806;
    color: #e8f5e9;
    font-family: 'Montserrat', sans-serif;
}
.st-emotion-cache-pkbazv {
color: white;}
/* Hide Streamlit default header */
header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

/* Main container */
.block-container {
    max-width: 1300px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Login title */
.login-title {
    text-align: center;
    color: #2ecc71;
    font-size: 36px;
    font-weight: 800;
    margin-bottom: 8px;
    text-shadow: 0 0 15px rgba(46, 204, 113, 0.4);
}

.login-subtitle {
    text-align: center;
    color: #9eaaa1;
    font-size: 14px;
    margin-bottom: 30px;
}

/* Shield icon */
.shield {
    text-align: center;
    font-size: 48px;
    margin-bottom: 12px;
    filter: drop-shadow(0 0 12px rgba(46, 204, 113, 0.6));
}

/* Login card */
div[data-testid="stForm"] {
    background: linear-gradient(145deg, #0c1510, #080d0a);
    border: 1px solid #1c8c4a;
    border-radius: 18px;
    padding: 30px;
    box-shadow:
        0 0 25px rgba(46, 204, 113, 0.12),
        inset 0 0 20px rgba(46, 204, 113, 0.025);
}

/* Labels */
label {
    color: #d7f5df !important;
    font-weight: 600 !important;
    font-family: 'Montserrat', sans-serif !important;
}

/* Inputs */
div[data-baseweb="input"] input {
    background-color: #101a13 !important;
    color: #ffffff !important;
    border: 1px solid #236b3d !important;
    border-radius: 9px !important;
    padding: 12px !important;
    font-family: 'Montserrat', sans-serif !important;
}

div[data-baseweb="input"] input:focus {
    border: 1px solid #2ecc71 !important;
    box-shadow: 0 0 10px rgba(46, 204, 113, 0.2) !important;
}

/* Input placeholder */
div[data-baseweb="input"] input::placeholder {
    color: #75877a !important;
}

/* Submit button */
div[data-testid="stFormSubmitButton"] button {
    width: 100%;
    background: linear-gradient(90deg, #20a957, #2ecc71) !important;
    color: #031008 !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 13px !important;
    font-size: 15px !important;
    font-weight: 800 !important;
    font-family: 'Montserrat', sans-serif !important;
    transition: 0.3s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #45ed8a !important;
    box-shadow: 0 0 18px rgba(46, 204, 113, 0.45);
    transform: translateY(-2px);
}

/* Logout button */
div.stButton > button {
    width: 100%;
    background: #101a13 !important;
    color: #2ecc71 !important;
    border: 1px solid #2ecc71 !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    transition: 0.3s ease;
}

div.stButton > button:hover {
    background: #163522 !important;
    box-shadow: 0 0 12px rgba(46, 204, 113, 0.3);
}

/* Messages */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Footer */
.login-footer {
    text-align: center;
    color: #64756a;
    font-size: 12px;
    margin-top: 35px;
}

.login-footer span {
    color: #2ecc71;
}
</style>
""", unsafe_allow_html=True)


# ---------------- EMAIL VALIDATION ----------------
def valid_email(email):
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return re.match(pattern, email) is not None


# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False


# ---------------- LOGIN PAGE ----------------
st.markdown("""
<div class="shield">🛡️</div>
<div class="login-title">Մուտք գործել</div>
<div class="login-subtitle">
    Բարի գալուստ ԿիբերՊաշտպան
    <br>
    Պաշտպանի՛ր քո թվային աշխարհը
</div>
""", unsafe_allow_html=True)


# ---------------- LOGIN FORM ----------------
with st.form("login_form"):

    email = st.text_input(
        "Էլ․ փոստ",
        placeholder="name@example.com"
    )

    password = st.text_input(
        "Գաղտնաբառ",
        placeholder="Մուտքագրեք գաղտնաբառը...",
        type="password"
    )

    submitted = st.form_submit_button("ՄՈՒՏՔ ԳՈՐԾԵԼ")


# ---------------- LOGIN PROCESS ----------------
if submitted:

    if not email.strip() or not password:
        st.error("Լրացրեք բոլոր դաշտերը։")

    elif not valid_email(email.strip()):
        st.error("Էլեկտրոնային փոստի հասցեն սխալ է։")

    else:
        # This only checks that the fields are filled.
        # Connect a database to verify real user accounts.
        st.success("Մուտքագրման տվյալները ընդունվել են։")
        st.session_state.logged_in = True


# ---------------- LOGGED IN MESSAGE ----------------
if st.session_state.logged_in:

    st.markdown("---")
    st.success("Դուք հաջողությամբ մուտք եք գործել։")

    if st.button("ԴՈՒՐՍ ԳԱԼ"):
        st.session_state.logged_in = False
        st.rerun()


# ---------------- FOOTER ----------------
st.markdown("""
<div class="login-footer">
    © 2026 <span>ԿիբերՊաշտպան</span> | Ձեր թվային անվտանգությունը՝ մեր առաջնահերթությունն է։
</div>
""", unsafe_allow_html=True)
