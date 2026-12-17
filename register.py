
import streamlit as st
import re

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Գրանցում | ԿիբերՊաշտպան",
    page_icon="💻",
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
header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1250px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}

/* Header */
.register-icon {
    text-align: center;
    font-size: 48px;
    margin-bottom: 10px;
    filter: drop-shadow(0 0 12px rgba(46, 204, 113, 0.6));
}

.register-title {
    text-align: center;
    color: #2ecc71;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 8px;
    text-shadow: 0 0 15px rgba(46, 204, 113, 0.4);
}

.register-subtitle {
    text-align: center;
    color: #9eaaa1;
    font-size: 14px;
    margin-bottom: 30px;
}

/* Form card */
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

/* Text inputs */
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea {
    background-color: #101a13 !important;
    color: #ffffff !important;
    border: 1px solid #236b3d !important;
    border-radius: 9px !important;
    font-family: 'Montserrat', sans-serif !important;
}

div[data-baseweb="input"] input:focus,
div[data-baseweb="textarea"] textarea:focus {
    border: 1px solid #2ecc71 !important;
    box-shadow: 0 0 10px rgba(46, 204, 113, 0.2) !important;
}

div[data-baseweb="input"] input::placeholder,
div[data-baseweb="textarea"] textarea::placeholder {
    color: #75877a !important;
}

/* Number input */
div[data-testid="stNumberInput"] input {
    background-color: #101a13 !important;
    color: #ffffff !important;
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

/* Section headings */
h3 {
    color: #2ecc71 !important;
    font-weight: 700 !important;
}

/* Code display */
div[data-testid="stCode"] {
    border: 1px solid #236b3d;
    border-radius: 10px;
    background: #080d0a;
}

/* Success and error messages */
div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #236b3d !important;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* Footer */
.register-footer {
    text-align: center;
    color: #64756a;
    font-size: 12px;
    margin-top: 35px;
}

.register-footer span {
    color: #2ecc71;
}
</style>
""", unsafe_allow_html=True)


# ---------------- EMAIL VALIDATION ----------------
def valid_email(email):
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return re.match(pattern, email) is not None


# ---------------- PAGE HEADER ----------------
st.markdown("""
<div class="register-icon">🛡️</div>
<div class="register-title">Գրանցում</div>
<div class="register-subtitle">
    Մուտքագրեք ձեր տվյալները
    <br>
    ԿիբերՊաշտպան — Պաշտպանի՛ր քո թվային աշխարհը
</div>
""", unsafe_allow_html=True)


# ---------------- REGISTRATION FORM ----------------
with st.form("registration_form", clear_on_submit=False):

    name = st.text_input(
        "Անուն",
        placeholder="Մուտքագրեք անունը"
    )

    surname = st.text_input(
        "Ազգանուն",
        placeholder="Մուտքագրեք ազգանունը"
    )

    age = st.number_input(
        "Տարիք",
        min_value=1,
        max_value=120,
        value=None,
        placeholder="Մուտքագրեք տարիքը"
    )

    email = st.text_input(
        "Էլ․ փոստ",
        placeholder="name@example.com"
    )

    code = st.text_area(
        "Գաղտնաառ",
        placeholder="Գրեք գաղտնաբառը այստեղ...",
        height=180
    )

    submitted = st.form_submit_button("ՀԱՍՏԱՏԵԼ")


# ---------------- FORM PROCESSING ----------------
if submitted:

    errors = []

    if not name.strip():
        errors.append("Մուտքագրեք անունը։")

    if not surname.strip():
        errors.append("Մուտքագրեք ազգանունը։")

    if age is None:
        errors.append("Մուտքագրեք տարիքը։")

    if not email.strip():
        errors.append("Մուտքագրեք էլեկտրոնային փոստը։")
    elif not valid_email(email.strip()):
        errors.append("Էլեկտրոնային փոստի հասցեն սխալ է։")

    if not code.strip():
        errors.append("Մուտքագրեք գաղտնաբառը։")

    if errors:
        for error in errors:
            st.error(error)

    else:
        st.success("Տվյալները հաջողությամբ հաստատվել են։")

        st.markdown("---")
        st.markdown("### Մուտքագրված տվյալներ")

        st.write("**Անուն:**", name)
        st.write("**Ազգանուն:**", surname)
        st.write("**Տարիք:**", age)
        st.write("**Էլ․ փոստ:**", email)

        st.markdown("### Ձեր մուտքագրած գաղտնաբառը")
        st.code(code, language=None)


# ---------------- FOOTER ----------------
st.markdown("""
<div class="register-footer">
    © 2026 <span>ԿիբերՊաշտպան</span> |
    Ձեր թվային անվտանգությունը՝ մեր առաջնահերթությունն է։
</div>
""", unsafe_allow_html=True)
