
import streamlit as st
import sqlite3
import hashlib
import secrets
import hmac
import re
from pathlib import Path



# =========================================================
# DATABASE CONFIGURATION
# =========================================================

DB_PATH = Path(__file__).resolve().parent / "users.db"

PBKDF2_ITERATIONS = 310000


def get_db_connection():

    return sqlite3.connect(
        DB_PATH,
        timeout=10
    )


def initialize_database():

    with get_db_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()


initialize_database()


# =========================================================
# EMAIL VALIDATION
# =========================================================

def valid_email(email):

    pattern = r"^[\w.+-]+@[\w-]+(?:\.[\w-]+)+$"

    return re.fullmatch(
        pattern,
        email,
        flags=re.IGNORECASE
    ) is not None


# =========================================================
# PASSWORD HASHING
# =========================================================

def hash_password(password, salt):

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        PBKDF2_ITERATIONS
    )

    return password_hash.hex()


def create_password_hash(password):

    salt = secrets.token_hex(16)

    password_hash = hash_password(
        password,
        salt
    )

    return password_hash, salt


def verify_password(password, stored_hash, salt):

    calculated_hash = hash_password(
        password,
        salt
    )

    return hmac.compare_digest(
        calculated_hash,
        stored_hash
    )


# =========================================================
# REGISTER USER
# =========================================================

def register_user(email, password):

    email = email.strip().lower()

    if not valid_email(email):
        return False, "Էլեկտրոնային փոստի հասցեն սխալ է։"

    if len(password) < 8:
        return False, "Գաղտնաբառը պետք է ունենա առնվազն 8 նիշ։"

    if len(password) > 256:
        return False, "Գաղտնաբառը չափազանց երկար է։"

    password_hash, salt = create_password_hash(password)

    try:

        with get_db_connection() as conn:

            conn.execute("""
                INSERT INTO users (
                    email,
                    password_hash,
                    salt
                )
                VALUES (?, ?, ?)
            """, (
                email,
                password_hash,
                salt
            ))

            conn.commit()

        return True, "Հաշիվը հաջողությամբ ստեղծվեց։"

    except sqlite3.IntegrityError:

        return False, "Այս էլեկտրոնային փոստով հաշիվ արդեն գոյություն ունի։"

    except sqlite3.Error:

        return False, "Տվյալների բազայի սխալ առաջացավ։"


# =========================================================
# AUTHENTICATE USER
# =========================================================

def authenticate_user(email, password):

    email = email.strip().lower()

    if not valid_email(email):
        return False

    try:

        with get_db_connection() as conn:

            user = conn.execute("""
                SELECT
                    id,
                    email,
                    password_hash,
                    salt
                FROM users
                WHERE email = ?
            """, (email,)).fetchone()

        if user is None:
            return False

        user_id, user_email, stored_hash, salt = user

        if verify_password(
            password,
            stored_hash,
            salt
        ):

            st.session_state.logged_in = True

            st.session_state.user = {
                "id": user_id,
                "email": user_email,
                "login": user_email
            }

            return True

        return False

    except sqlite3.Error:

        return False


# =========================================================
# SESSION STATE
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = {}


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --green: #39ff88;
    --green-dark: #13b85e;
    --green-soft: #8affb8;

    --bg: #050806;
    --card: #0c1510;
    --border: rgba(57,255,136,0.25);

    --text: #e8f5e9;
    --muted: #9eaaa1;
}

.st-emotion-cache-1rndm00 {
color:white !important;
}
/* GLOBAL */

html, body, [class*="css"],
.stApp, input, button, label {
    font-family: 'Montserrat',
                 'Noto Sans Armenian',
                 sans-serif !important;
}

.stApp {
    background:
        radial-gradient(
            circle at 50% 15%,
            rgba(0,230,118,0.10),
            transparent 35%
        ),
        #050806;

    color: var(--text);
}
div[data-testid="stAlert"] p {
color:#b62c2c !important;
}
header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu,
footer {
    visibility: hidden;
}

.block-container {
    max-width: 1380px !important;
    padding: 2.5rem 5% 3rem !important;
}


/* TITLE */

.login-title {
    text-align: center;

    color: var(--green);

    font-size: clamp(32px, 5vw, 42px);

    font-weight: 800;

    margin-bottom: 12px;

    text-shadow:
        0 0 15px rgba(46,204,113,0.35);
}

.login-subtitle {
    text-align: center;

    color: #a3b8aa;

    font-size: 14px;

    line-height: 1.9;

    margin-bottom: 35px;
}


/* LOGIN CARD */

div[data-testid="stForm"] {

    background: linear-gradient(
        145deg,
        #0c1510,
        #080d0a
    );

    border: 1px solid #1c8c4a;

    border-radius: 18px;

    padding: 30px;

    box-shadow:
        0 0 25px rgba(46,204,113,0.12),
        inset 0 0 20px rgba(46,204,113,0.025);
}


/* LABELS */

label,
label p {
    color: #d7f5df !important;

    font-weight: 600 !important;
}


/* INPUTS */

div[data-baseweb="input"] input {

    background-color: #101a13 !important;

    color: #ffffff !important;

    border: 1px solid #236b3d !important;

    border-radius: 9px !important;

    padding: 12px !important;

    font-family: 'Montserrat',
                 'Noto Sans Armenian',
                 sans-serif !important;
}

div[data-baseweb="input"] input:focus {

    border: 1px solid var(--green) !important;

    box-shadow:
        0 0 10px rgba(46,204,113,0.2) !important;
}

div[data-baseweb="input"] input::placeholder {
    color: #75877a !important;
}


/* PRIMARY BUTTON */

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

    transition: 0.3s ease;
}

div[data-testid="stFormSubmitButton"] button:hover {

    background: #45ed8a !important;

    box-shadow:
        0 0 18px rgba(46,204,113,0.45);

    transform: translateY(-2px);
}


/* SECONDARY BUTTON */

div.stButton > button {

    width: 100%;

    background: #101a13 !important;

    color: var(--green) !important;

    border: 1px solid var(--green) !important;

    border-radius: 9px !important;

    font-weight: 700 !important;

    transition: 0.3s ease;
}

div.stButton > button:hover {

    background: #163522 !important;

    box-shadow:
        0 0 12px rgba(46,204,113,0.3);
}


/* TABS */

button[data-baseweb="tab"] {
    color: #a3b8aa !important;
    font-weight: 700 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--green) !important;
}

div[data-baseweb="tab-highlight"] {
    background: var(--green) !important;
}


/* ALERTS */

div[data-testid="stAlert"] {

    background: #101b14 !important;

    border: 1px solid var(--border) !important;

    border-radius: 10px !important;
}

div[data-testid="stAlert"] p {
    color: #e8f5e9 !important;
}


/* LOGGED IN CARD */

.account-card {

    background: linear-gradient(
        145deg,
        #0c1510,
        #080d0a
    );

    border: 1px solid #1c8c4a;

    border-radius: 18px;

    padding: 30px;

    text-align: center;

    box-shadow:
        0 0 25px rgba(46,204,113,0.12);
}

.account-card h2 {
    color: var(--green);
}

.account-card p {
    color: #c4d8c9;
}


/* FOOTER */

.login-footer {

    text-align: center;

    color: #64756a;

    font-size: 12px;

    margin-top: 40px;

    line-height: 1.8;
}

.login-footer span {
    color: var(--green);
}


/* MOBILE */

@media (max-width: 700px) {

    .block-container {
        padding: 1.5rem 4% 2rem !important;
    }

    div[data-testid="stForm"] {
        padding: 20px;
    }

}

</style>
""", unsafe_allow_html=True)


# =========================================================
# PAGE TITLE
# =========================================================

st.markdown("""
<div class="login-title">
    Մուտք գործել
</div>

<div class="login-subtitle">
    Բարի գալուստ ԿիբերՊաշտպան
    <br>
    Պաշտպանի՛ր քո թվային աշխարհը
</div>
""", unsafe_allow_html=True)


# =========================================================
# ALREADY LOGGED IN
# =========================================================

if st.session_state.logged_in:

    current_user = st.session_state.get("user", {})

    user_email = current_user.get(
        "email",
        "Օգտատեր"
    )

    st.html(f"""
    <div class="account-card">

        <h2>Դուք արդեն մուտք եք գործել</h2>

        <p>
            Հաշիվ՝ {user_email}
        </p>

        <p>
            Ձեր հաշիվը ակտիվ է։
        </p>

    </div>
    """)

    st.write("")

    if st.button("ԴՈՒՐՍ ԳԱԼ", use_container_width=True):

        st.session_state.logged_in = False
        st.session_state.user = {}

        st.rerun()


# =========================================================
# LOGIN AND REGISTRATION
# =========================================================

else:

    login_tab, register_tab = st.tabs([
        "ՄՈՒՏՔ ԳՈՐԾԵԼ",
        "ՍՏԵՂԾԵԼ ՀԱՇԻՎ"
    ])


    # =====================================================
    # LOGIN
    # =====================================================

    with login_tab:

        st.write("")

        with st.form("login_form"):

            email = st.text_input(
                "Էլեկտրոնային փոստ",
                placeholder="name@example.com"
            )

            password = st.text_input(
                "Գաղտնաբառ",
                placeholder="Մուտքագրեք գաղտնաբառը",
                type="password"
            )

            login_submitted = st.form_submit_button(
                "ՄՈՒՏՔ ԳՈՐԾԵԼ",
                use_container_width=True
            )


        if login_submitted:

            if not email.strip() or not password:

                st.error("Լրացրեք բոլոր դաշտերը։")

            elif not valid_email(email.strip()):

                st.error(
                    "Էլեկտրոնային փոստի հասցեն սխալ է։"
                )

            elif authenticate_user(email, password):

                st.success("Դուք հաջողությամբ մուտք եք գործել։")

                st.rerun()

            else:

                st.error(
                    "Էլեկտրոնային փոստը կամ գաղտնաբառը սխալ է։"
                )


    # =====================================================
    # REGISTRATION
    # =====================================================

    with register_tab:

        st.write("")

        with st.form("register_form"):

            new_email = st.text_input(
                "Էլեկտրոնային փոստ",
                placeholder="name@example.com"
            )

            new_password = st.text_input(
                "Ստեղծեք գաղտնաբառ",
                placeholder="Առնվազն 8 նիշ",
                type="password"
            )

            confirm_password = st.text_input(
                "Կրկնեք գաղտնաբառը",
                placeholder="Կրկին մուտքագրեք գաղտնաբառը",
                type="password"
            )

            register_submitted = st.form_submit_button(
                "ՍՏԵՂԾԵԼ ՀԱՇԻՎ",
                use_container_width=True
            )


        if register_submitted:

            if not new_email.strip() or not new_password or not confirm_password:

                st.error("Լրացրեք բոլոր դաշտերը։")

            elif not valid_email(new_email.strip()):

                st.error(
                    "Էլեկտրոնային փոստի հասցեն սխալ է։"
                )

            elif len(new_password) < 8:

                st.error(
                    "Գաղտնաբառը պետք է ունենա առնվազն 8 նիշ։"
                )

            elif len(new_password) > 256:

                st.error(
                    "Գաղտնաբառը չափազանց երկար է։"
                )

            elif new_password != confirm_password:

                st.error(
                    "Գաղտնաբառերը չեն համընկնում։"
                )

            else:

                success, message = register_user(
                    new_email,
                    new_password
                )

                if success:

                    st.success(
                        message + " Այժմ կարող եք մուտք գործել։"
                    )

                else:

                    st.error(message)


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div class="login-footer">

    © 2026 <span>Եղիր Կիբեռանվտանգ</span>

    <br>

    Ձեր թվային անվտանգությունը՝ մեր առաջնահերթությունն է։

</div>
""")
