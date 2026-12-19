
import streamlit as st

from auth import register_user


# =========================================================
# CSS DESIGN
# Same visual identity as the login page
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --green: #2ecc71;
    --green-bright: #39ff88;
    --green-dark: #20a957;
    --bg: #050806;
    --card: #0c1510;
    --text: #e8f5e9;
    --muted: #9eaaa1;
    --border: #1c8c4a;
}

html, body, [class*="css"],
.stApp, input, textarea, button, label {
    font-family: 'Montserrat', 'Noto Sans Armenian', sans-serif !important;
}

.stApp {
    background:
        radial-gradient(
            circle at 50% 15%,
            rgba(0, 230, 118, 0.10),
            transparent 35%
        ),
        var(--bg);

    color: var(--text);
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu,
footer {
    visibility: hidden;
}

.block-container {
    max-width: 1300px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* HEADER */

.register-title {
    text-align: center;
    color: var(--green);
    font-size: clamp(30px, 4vw, 38px);
    font-weight: 800;
    margin-bottom: 10px;

    text-shadow:
        0 0 15px rgba(46, 204, 113, 0.4);
}

.register-subtitle {
    text-align: center;
    color: var(--muted);
    font-size: 14px;
    line-height: 1.9;
    margin-bottom: 35px;
}

/* FORM CARD */

div[data-testid="stForm"] {
    background: linear-gradient(
        145deg,
        #0c1510,
        #080d0a
    );

    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 30px;

    box-shadow:
        0 0 25px rgba(46, 204, 113, 0.12),
        inset 0 0 20px rgba(46, 204, 113, 0.025);

    transition: border-color .3s ease;
}

div[data-testid="stForm"]:hover {
    border-color: rgba(57,255,136,.55);
}

/* LABELS */

label,
label p {
    color: #d7f5df !important;
    font-weight: 600 !important;
}

/* INPUTS */

div[data-baseweb="input"] input,
div[data-testid="stNumberInput"] input {
    background-color: #101a13 !important;
    color: #ffffff !important;

    border: 1px solid #236b3d !important;
    border-radius: 9px !important;

    padding: 12px !important;

    font-family: 'Montserrat',
                 'Noto Sans Armenian',
                 sans-serif !important;
}

div[data-baseweb="input"] input:focus,
div[data-testid="stNumberInput"] input:focus {
    border: 1px solid var(--green) !important;

    box-shadow:
        0 0 10px rgba(46, 204, 113, 0.2) !important;
}

div[data-baseweb="input"] input::placeholder {
    color: #75877a !important;
}

/* NUMBER INPUT */

div[data-testid="stNumberInput"] button {
    background: #101a13 !important;
    color: var(--green) !important;
    border-color: #236b3d !important;
}

/* PASSWORD INPUT */

input[type="password"] {
    letter-spacing: 1px;
}

/* SUBMIT BUTTON */

div[data-testid="stFormSubmitButton"] button {

    width: 100%;

    background: linear-gradient(
        90deg,
        #20a957,
        #2ecc71
    ) !important;

    color: #031008 !important;

    border: none !important;
    border-radius: 9px !important;

    padding: 13px !important;

    font-size: 15px !important;
    font-weight: 800 !important;

    transition: .3s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {

    background: #45ed8a !important;

    box-shadow:
        0 0 18px rgba(46, 204, 113, 0.45);

    transform: translateY(-2px);
}

/* GENERAL BUTTONS */

div.stButton > button {

    width: 100%;

    background: #101a13 !important;
    color: var(--green) !important;

    border: 1px solid var(--green) !important;
    border-radius: 9px !important;

    font-weight: 700 !important;

    transition: .3s ease;
}

div.stButton > button:hover {
    background: #163522 !important;

    box-shadow:
        0 0 12px rgba(46, 204, 113, 0.3);
}

/* ALERTS */

div[data-testid="stAlert"] {
    background: #101a13;
    border: 1px solid rgba(46,204,113,.3);
    border-radius: 10px;
}

/* SECTION TITLE */

h3 {
    color: var(--green) !important;
    font-weight: 700 !important;
}

/* DIVIDER */

hr {
    border-color: #236b3d !important;
    margin-top: 25px;
    margin-bottom: 25px;
}

/* FOOTER */

.register-footer {
    text-align: center;
    color: #64756a;
    font-size: 12px;
    margin-top: 35px;
    line-height: 1.9;
}

.register-footer span {
    color: var(--green);
}

/* MOBILE */

@media (max-width: 768px) {

    .block-container {
        padding: 1.5rem 4% 2rem;
    }

    div[data-testid="stForm"] {
        padding: 20px;
    }

    .register-subtitle {
        font-size: 13px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# PAGE HEADER
# =========================================================

st.markdown("""
<div class="register-title">
    Գրանցում
</div>

<div class="register-subtitle">
    Ստեղծեք ձեր անձնական հաշիվը
    <br>
    ԿիբերՊաշտպան — Պաշտպանի՛ր քո թվային աշխարհը
</div>
""", unsafe_allow_html=True)


# =========================================================
# REGISTRATION FORM
# =========================================================

with st.form(
    "registration_form",
    clear_on_submit=False
):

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
        min_value=13,
        max_value=120,
        value=None,
        step=1,
        placeholder="Մուտքագրեք տարիքը"
    )

    email = st.text_input(
        "Էլ․ փոստ",
        placeholder="name@example.com"
    )

    password = st.text_input(
        "Գաղտնաբառ",
        placeholder="Ստեղծեք գաղտնաբառ",
        type="password"
    )

    confirm_password = st.text_input(
        "Կրկնել գաղտնաբառը",
        placeholder="Կրկին մուտքագրեք գաղտնաբառը",
        type="password"
    )

    st.caption(
        "Գաղտնաբառը պետք է ունենա առնվազն 8 նիշ։"
    )

    submitted = st.form_submit_button(
        "ԳՐԱՆՑՎԵԼ",
        use_container_width=True
    )


# =========================================================
# REGISTRATION PROCESS
# =========================================================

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

    if not password:
        errors.append("Մուտքագրեք գաղտնաբառը։")

    if not confirm_password:
        errors.append("Կրկնեք գաղտնաբառը։")

    if password and confirm_password:

        if password != confirm_password:
            errors.append(
                "Գաղտնաբառերը չեն համընկնում։"
            )

    if errors:

        for error in errors:
            st.error(error)

    else:

        success, message = register_user(
            name=name,
            surname=surname,
            age=int(age),
            email=email,
            password=password
        )

        if success:

            st.success(message)

            st.session_state["registration_success"] = True

            st.info(
                "Այժմ կարող եք մուտք գործել ձեր նոր հաշիվ։"
            )

        else:

            st.error(message)


# =========================================================
# LOGIN LINK
# =========================================================

st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#9eaaa1;'>"
    "Արդեն ունե՞ք հաշիվ։"
    "</p>",
    unsafe_allow_html=True
)

if st.button(
    "ՄՈՒՏՔ ԳՈՐԾԵԼ",
    use_container_width=True
):
    st.switch_page("pages/2_Login.py")


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="register-footer">

    © 2026
    <span>ԿիբերՊաշտպան</span>
    <br>
    Ձեր թվային անվտանգությունը՝ մեր առաջնահերթությունն է։

</div>
""", unsafe_allow_html=True)
