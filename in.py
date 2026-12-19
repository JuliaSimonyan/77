
import os
import streamlit as st
import requests

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

DEFAULT_GROQ_MODEL = "openai/gpt-oss-20b"
DEFAULT_OLLAMA_MODEL = "llama3.2:1b"
DEFAULT_OLLAMA_URL = "http://localhost:11434"

PROVIDERS = ["Groq AI", "Ollama"]


class AIServiceError(Exception):
    pass


# =========================================================
# SECRET CONFIGURATION
# =========================================================

def get_secret(name, default=None):

    try:
        value = st.secrets.get(name)

        if value is not None:
            return value

    except Exception:
        pass

    return os.environ.get(name, default)


def get_api_key():

    key = get_secret("GROQ_API_KEY")

    if not key:
        return None

    return str(key).strip() or None


def get_groq_model():

    return str(
        get_secret("GROQ_MODEL", DEFAULT_GROQ_MODEL)
    ).strip()


def get_ollama_model():

    return str(
        get_secret("OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL)
    ).strip()


def get_ollama_url():

    return str(
        get_secret("OLLAMA_BASE_URL", DEFAULT_OLLAMA_URL)
    ).strip().rstrip("/")


# =========================================================
# GROQ AI REQUEST
# =========================================================

def groq_request(messages, max_tokens=1800):

    api_key = get_api_key()

    if not api_key:
        raise AIServiceError(
            "Groq API բանալին բացակայում է։ "
            "Կարգավորիր GROQ_API_KEY-ը Streamlit Secrets-ում։"
        )

    model = get_groq_model()

    if not model:
        raise AIServiceError("Groq մոդելի անունը նշված չէ։")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0.3,
        "max_completion_tokens": max_tokens,
        "stream": False
    }

    try:

        response = requests.post(
            GROQ_API_URL,
            headers=headers,
            json=payload,
            timeout=(15, 180)
        )

    except requests.exceptions.Timeout:
        raise AIServiceError(
            "Groq-ի պատասխանը ուշանում է։ Փորձիր կրկին։"
        )

    except requests.exceptions.ConnectionError:
        raise AIServiceError(
            "Չհաջողվեց միանալ Groq սերվերին։"
        )

    except requests.exceptions.RequestException:
        raise AIServiceError(
            "Groq կապի սխալ առաջացավ։"
        )

    if response.status_code == 401:
        raise AIServiceError(
            "Groq API բանալին սխալ է կամ անվավեր։"
        )

    if response.status_code == 403:
        raise AIServiceError(
            "Groq-ը մերժել է հարցումը։"
        )

    if response.status_code == 404:
        raise AIServiceError(
            f"Groq մոդելը չի գտնվել՝ {model}։"
        )

    if response.status_code == 429:
        raise AIServiceError(
            "Groq-ի հարցումների սահմանաչափը լրացել է։"
        )

    if not response.ok:
        raise AIServiceError(
            f"Groq API սխալ ({response.status_code})։"
        )

    try:
        data = response.json()
        answer = data["choices"][0]["message"]["content"]

    except (ValueError, KeyError, IndexError, TypeError):
        raise AIServiceError(
            "Groq-ը վերադարձրել է անվավեր պատասխան։"
        )

    if not isinstance(answer, str) or not answer.strip():
        raise AIServiceError("Groq-ի պատասխանը դատարկ է։")

    return answer.strip()


# =========================================================
# OLLAMA AI REQUEST
# =========================================================

def ollama_request(messages, max_tokens=1800):

    base_url = get_ollama_url()
    model = get_ollama_model()

    if not base_url or not model:
        raise AIServiceError(
            "Ollama-ի կարգավորումները լրացված չեն։"
        )

    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_predict": max_tokens
        }
    }

    try:

        response = requests.post(
            f"{base_url}/api/chat",
            json=payload,
            timeout=(15, 240)
        )

    except requests.exceptions.Timeout:
        raise AIServiceError(
            "Ollama-ի պատասխանը ուշանում է։"
        )

    except requests.exceptions.ConnectionError:
        raise AIServiceError(
            "Չհաջողվեց միանալ Ollama-ին։ "
            "Ստուգիր սերվերի հասցեն։"
        )

    except requests.exceptions.RequestException:
        raise AIServiceError(
            "Ollama կապի սխալ առաջացավ։"
        )

    if response.status_code == 404:
        raise AIServiceError(
            f"Ollama մոդելը չի գտնվել՝ {model}։"
        )

    if not response.ok:
        raise AIServiceError(
            f"Ollama API սխալ ({response.status_code})։"
        )

    try:
        data = response.json()
        answer = data["message"]["content"]

    except (ValueError, KeyError, TypeError):
        raise AIServiceError(
            "Ollama-ը վերադարձրել է անվավեր պատասխան։"
        )

    if not isinstance(answer, str) or not answer.strip():
        raise AIServiceError("Ollama-ի պատասխանը դատարկ է։")

    return answer.strip()


# =========================================================
# COMMON AI FUNCTION
# =========================================================

def ai_request(provider, messages, max_tokens=1800):

    if provider == "Groq AI":
        return groq_request(messages, max_tokens)

    if provider == "Ollama":
        return ollama_request(messages, max_tokens)

    raise AIServiceError(
        "Ընտրված AI ծառայությունը ճանաչված չէ։"
    )


# =========================================================
# CYBERSECURITY AI
# =========================================================

def solve_cybersecurity_question(question, provider):

    messages = [
        {
            "role": "system",
            "content": """
You are CYBERDEFENDER, an expert cybersecurity
education assistant.

You must answer the user's questions in natural,
clear and grammatically correct EASTERN ARMENIAN.

YOUR SPECIALIZATION:

1. Password protection.
2. Phishing and suspicious links.
3. Online scams and fraud prevention.
4. Personal information protection.
5. Social media security.
6. Device and network security.
7. Safe internet habits.
8. Account protection and recovery.
9. Cybersecurity awareness.
10. Basic digital safety education.

ANSWER STRUCTURE:

When appropriate, organize your answer using:

Բացատրություն:
Explain the topic simply.

Հնարավոր վտանգներ:
Explain relevant security risks.

Ինչպե՞ս պաշտպանվել:
Give practical defensive advice.

Հաջորդ քայլեր:
Give clear recommendations.

IMPORTANT RULES:

- Always answer in Armenian.
- Use simple and understandable language.
- Be helpful, respectful and educational.
- Focus on prevention and protection.
- Never provide instructions for breaking into
  accounts, stealing passwords or compromising devices.
- Never help create phishing attacks or malware.
- Never request passwords, verification codes,
  API keys or other confidential information.
- Do not claim that you have inspected a device,
  account or website when you have not.
- Do not invent facts.
- For suspicious messages, explain how to verify
  them safely without opening suspicious links.
- If the question is unrelated to cybersecurity,
  politely explain your specialization.
- If the question is unclear, ask for clarification.
- Encourage users to involve a trusted adult
  when appropriate.
- Never present guesses as verified facts.

Return the answer in ARMENIAN only.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    return ai_request(provider, messages, 2200)


# =========================================================
# PROCESS QUESTION
# =========================================================

def process_question(question, provider):

    question = question.strip()

    if not question:
        raise AIServiceError("Հարցը դատարկ է։")

    return solve_cybersecurity_question(
        question,
        provider
    )


# =========================================================
# CUSTOM DESIGN
# =========================================================

st.html("""
<style>

/* =====================================================
   ORIGINAL CYBERDEFENDER COLOR PALETTE
===================================================== */

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --green: #39ff88;
    --green-dark: #13b85e;
    --green-soft: #8affb8;

    --bg: #050807;
    --card: #0c1410;
    --card-light: #101d15;

    --border: rgba(57, 255, 136, 0.25);

    --text: #ecfff3;
    --muted: #a3b8aa;
}


/* =====================================================
   GLOBAL
===================================================== */

html, body, [class*="css"],
.stApp, input, textarea, button, label {
    font-family: 'Montserrat',
                 'Noto Sans Armenian',
                 sans-serif !important;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 50% 0%,
            #10251a 0%,
            transparent 48%
        ),
        var(--bg);

    color: var(--text);
}

.block-container {
    max-width: 1380px !important;
    padding: 2rem 5% 3rem 5% !important;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu,
footer {
    display: none;
}


/* =====================================================
   HERO
===================================================== */

.hero {
    position: relative;
    overflow: hidden;

    text-align: center;

    padding: 75px 25px 65px;

    margin-bottom: 40px;

    border-bottom: 1px solid var(--border);

    background:
        radial-gradient(
            ellipse at center,
            rgba(57, 255, 136, 0.13),
            transparent 68%
        );
}

.hero::before {
    content: "";

    position: absolute;

    width: 220px;
    height: 220px;

    border: 1px solid rgba(57,255,136,.12);
    border-radius: 50%;

    top: -130px;
    left: calc(50% - 110px);
}

.hero-icon {
    font-size: 43px;
    margin-bottom: 15px;

    filter: drop-shadow(
        0 0 15px rgba(57,255,136,.35)
    );
}

.hero h1 {
    color: var(--green);

    font-size: clamp(34px, 5vw, 55px);

    font-weight: 800;

    letter-spacing: 1px;

    text-shadow:
        0 0 12px rgba(57,255,136,.25),
        0 0 25px rgba(57,255,136,.25);

    margin-bottom: 15px;
}

.hero p {
    color: #b7d3c1;

    font-size: 16px;

    line-height: 1.9;

    max-width: 700px;

    margin: auto;
}


/* =====================================================
   SECTION HEADINGS
===================================================== */

h1, h2, h3 {
    color: var(--green) !important;
    font-weight: 800 !important;
}

h2 {
    font-size: 25px !important;
}

h3 {
    font-size: 19px !important;
}

p {
    color: var(--text);
    line-height: 1.8;
}

label {
    font-weight: 600 !important;
}


/* =====================================================
   INTRODUCTION CARD
===================================================== */

.intro-card {
    background: linear-gradient(
        145deg,
        #101b14,
        #080e0b
    );

    border: 1px solid var(--border);

    border-radius: 18px;

    padding: 25px 28px;

    margin-bottom: 25px;

    box-shadow:
        0 0 25px rgba(57,255,136,.045);
}

.intro-card p {
    color: #b7d3c1;
    margin-bottom: 0;
}


/* =====================================================
   FORM
===================================================== */

[data-testid="stForm"] {
    background: linear-gradient(
        145deg,
        #101b14,
        #080e0b
    );

    border: 1px solid var(--border);

    border-radius: 20px;

    padding: 30px;

    box-shadow:
        0 0 35px rgba(57,255,136,.07);
}

[data-testid="stForm"]:hover {
    border-color: rgba(57,255,136,.4);
}

label p {
    color: var(--green-soft) !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}


/* =====================================================
   SELECT BOX
===================================================== */

[data-baseweb="select"] > div {
    background: #050a07 !important;

    border: 1px solid #246b40 !important;

    border-radius: 12px !important;

    color: white !important;
}

[data-baseweb="select"] span {
    color: white !important;
}


/* =====================================================
   TEXT AREA
===================================================== */

div[data-testid="stTextArea"] textarea {
    background: #050a07 !important;

    color: #ffffff !important;

    border: 1px solid #246b40 !important;

    border-radius: 13px !important;

    caret-color: var(--green);

    transition: .25s;
}

div[data-testid="stTextArea"] textarea::placeholder {
    color: #82998a !important;
}

div[data-testid="stTextArea"] textarea:focus {
    border: 1px solid var(--green) !important;

    box-shadow:
        0 0 15px rgba(57,255,136,.18) !important;
}


/* =====================================================
   BUTTONS
===================================================== */

div.stButton > button,
div.stFormSubmitButton > button,
[data-testid="stFormSubmitButton"] button {

    background: var(--green) !important;

    color: #031008 !important;

    border: 1px solid var(--green) !important;

    border-radius: 12px !important;

    font-weight: 800 !important;

    min-height: 48px;

    transition: all .25s ease;

    box-shadow:
        0 3px 12px rgba(57,255,136,.08);
}

div.stButton > button *,
div.stFormSubmitButton > button *,
[data-testid="stFormSubmitButton"] button * {
    color: #031008 !important;
    font-weight: 800 !important;
}

div.stButton > button:hover,
div.stFormSubmitButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {

    background: var(--green-soft) !important;

    border-color: var(--green-soft) !important;

    box-shadow:
        0 0 22px rgba(57,255,136,.35);

    transform: translateY(-2px);
}

div.stButton > button:focus,
div.stFormSubmitButton > button:focus {
    outline: 2px solid var(--green) !important;
    outline-offset: 3px;
}


/* =====================================================
   CHAT MESSAGES
===================================================== */

[data-testid="stChatMessage"] {

    background: linear-gradient(
        120deg,
        #101d15,
        #0a110d
    );

    border: 1px solid #205c37;

    border-radius: 15px;

    padding: 20px;

    margin: 16px 0;

    box-shadow:
        0 5px 20px rgba(0,0,0,.20);
}

[data-testid="stChatMessage"] p {
    color: #e5ffed;
    line-height: 1.8;
}


/* =====================================================
   ALERTS
===================================================== */

div[data-testid="stAlert"] {

    background: #101b14;

    border: 1px solid var(--border);

    border-radius: 12px;

    color: white;
}


/* =====================================================
   DIVIDER
===================================================== */

hr {
    border-color: rgba(57,255,136,.2) !important;
    margin: 32px 0 !important;
}


/* =====================================================
   FOOTER
===================================================== */

.footer {

    text-align: center;

    color: #82998a;

    padding: 40px 10px 20px;

    margin-top: 45px;

    border-top: 1px solid var(--border);

    font-size: 12px;

    letter-spacing: 1px;
}

.footer strong {
    color: var(--green);
    font-size: 15px;
}


/* =====================================================
   MOBILE
===================================================== */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 4% 2rem 4% !important;
    }

    .hero {
        padding: 50px 12px 40px;
    }

    .hero p {
        font-size: 14px;
    }

    [data-testid="stForm"] {
        padding: 18px;
    }

    .intro-card {
        padding: 20px;
    }

    [data-testid="stChatMessage"] {
        padding: 14px;
    }
}

/* ==========================================
   CYBERDEFENDER COLOR AND CONTRAST FIX
========================================== */

/* Information and alert boxes */
div[data-testid="stAlert"],
div[data-testid="stAlert"] > div,
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] {
    background: #101d15 !important;
    color: #ecfff3 !important;
    border: 1px solid rgba(57,255,136,0.35) !important;
    border-radius: 13px !important;
}

div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span,
div[data-testid="stAlert"] div {
    color: #dfffea !important;
}

/* AI chat message background */
[data-testid="stChatMessage"] {
    background: linear-gradient(
        145deg,
        #101d15,
        #0a110d
    ) !important;

    border: 1px solid rgba(57,255,136,0.28) !important;
    border-radius: 17px !important;
    padding: 22px !important;

    box-shadow: 0 5px 22px rgba(0,0,0,0.22) !important;
}

/* All AI response text */
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] * {
    color: #e5ffed !important;
}

/* Paragraphs */
[data-testid="stChatMessage"] p {
    color: #e5ffed !important;
    line-height: 1.85 !important;
}

/* Headings */
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4 {
    color: #39ff88 !important;
    font-weight: 800 !important;
    margin-top: 22px !important;
    margin-bottom: 12px !important;
}

/* Lists and bullet points */
[data-testid="stChatMessage"] ul,
[data-testid="stChatMessage"] ol {
    padding-left: 27px !important;
    margin-top: 12px !important;
    margin-bottom: 18px !important;
}

[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] li p {
    color: #d8f5e2 !important;
    line-height: 1.9 !important;
    margin-bottom: 7px !important;
}

/* Bold text */
[data-testid="stChatMessage"] strong,
[data-testid="stChatMessage"] b {
    color: #8affb8 !important;
    font-weight: 800 !important;
}

/* Inline code */
[data-testid="stChatMessage"] code {
    background: #14271b !important;
    color: #8affb8 !important;
    border: 1px solid #205c37 !important;
    border-radius: 5px !important;
    padding: 3px 6px !important;
}

/* Code blocks */
[data-testid="stChatMessage"] pre {
    background: #050a07 !important;
    border: 1px solid #205c37 !important;
    border-radius: 12px !important;
}

[data-testid="stChatMessage"] pre code {
    color: #dfffea !important;
    border: none !important;
}

/* Chat captions */
[data-testid="stChatMessage"] [data-testid="stCaptionContainer"],
[data-testid="stChatMessage"] [data-testid="stCaptionContainer"] * {
    color: #91b69d !important;
}

/* Form labels */
[data-testid="stForm"] label,
[data-testid="stForm"] label p {
    color: #8affb8 !important;
}

/* Select box */
[data-baseweb="select"] > div {
    background: #0c1710 !important;
    border: 1px solid #246b40 !important;
    color: #ecfff3 !important;
}

[data-baseweb="select"] * {
    color: #ecfff3 !important;
}

/* Dropdown menu */
[data-baseweb="popover"] {
    background: #101d15 !important;
}

[data-baseweb="menu"] {
    background: #101d15 !important;
}

[data-baseweb="menu"] * {
    color: #ecfff3 !important;
}

/* Text input */
[data-testid="stTextArea"] textarea {
    background: #050a07 !important;
    color: #ecfff3 !important;
    border: 1px solid #246b40 !important;
}

/* Better section separation */
hr {
    border-color: rgba(57,255,136,0.22) !important;
    margin: 35px 0 !important;
}

/* Success, warning and error messages */
[data-testid="stAlert"][kind="success"] {
    background: #102519 !important;
    border-color: #267a46 !important;
}

[data-testid="stAlert"][kind="warning"] {
    background: #282012 !important;
    border-color: #9b7732 !important;
}

[data-testid="stAlert"][kind="error"] {
    background: #291414 !important;
    border-color: #a74747 !important;
}

</style>
""")

st.html("""
<div class="hero">

    <h1>ՀԱՐՑ ՈՒ ՊԱՏԱՍԽԱՆ</h1>

    <p>
        Քո անձնական AI օգնականը կիբերանվտանգության աշխարհում։
        <br>
        Տուր հարցդ և ստացիր պատասխան ու օգտակար խորհուրդներ։
    </p>

</div>
""")

st.html("""
<div class="intro-card">

    <h3>Բարի գալուստ ԿԻԲԵՐՊԱՇՏՊԱՆ</h3>

    <p>
        Հարցրու ամեն ինչ կիբերանվտանգության մասին։
        Մեր AI օգնականը կօգնի հասկանալ առցանց վտանգները,
        ճանաչել խարդախությունները և պաշտպանել քո
        անձնական տվյալները։
    </p>

</div>
""")


st.info(
    "Գրիր հայերենով։ Մի՛ ուղարկիր գաղտնաբառեր, "
    "հաստատման կոդեր կամ անձնական գաղտնի տվյալներ։"
)


# =========================================================
# SESSION STATE
# =========================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# =========================================================
# CHAT HISTORY
# =========================================================

st.markdown("Մեր զրույցը")

if not st.session_state.chat_history:

    st.info(
        "Դեռ հարցեր չկան։ Գրիր քո առաջին հարցը։"
    )

else:

    for item in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(item["question"])

        with st.chat_message("assistant"):
            st.markdown(item["answer"])

            st.caption(
                f"AI ծառայություն՝ {item['provider']}"
            )


# =========================================================
# QUESTION FORM
# =========================================================

st.markdown("---")

st.markdown("## ✉ Ներկայացրու քո հարցը")

with st.form(
    "cyberdefender_question_form",
    clear_on_submit=True
):

    provider = st.selectbox(
        "Ընտրիր AI ծառայությունը",
        options=PROVIDERS,
        index=0
    )

    question = st.text_area(
        "Քո հարցը",
        placeholder=(
            "Օրինակ՝ Ինչպե՞ս կարող եմ պաշտպանել իմ "
            "սոցիալական ցանցի հաշիվը։"
        ),
        height=160,
        label_visibility="visible"
    )

    submitted = st.form_submit_button(
        "✉ Ուղարկել հարցը",
        use_container_width=True
    )


# =========================================================
# PROCESS QUESTION
# =========================================================

if submitted:

    if not question or not question.strip():

        st.error("Խնդրում ենք գրել ձեր հարցը։")

    elif len(question.strip()) > 2000:

        st.warning(
            "Հարցը չափազանց երկար է։ Խնդրում ենք կարճացնել։"
        )

    else:

        try:

            with st.spinner(
                f"{provider}-ը պատրաստում է պատասխանը..."
            ):

                answer = process_question(
                    question.strip(),
                    provider
                )

            st.session_state.chat_history.append({
                "question": question.strip(),
                "answer": answer,
                "provider": provider
            })

            st.success("Պատասխանը պատրաստ է։")

            st.rerun()

        except AIServiceError as error:

            st.error(str(error))

        except Exception:

            st.error(
                "Անսպասելի սխալ առաջացավ։ "
                "Ստուգիր կարգավորումները և կրկին փորձիր։"
            )


# =========================================================
# CLEAR CHAT
# =========================================================

if st.session_state.chat_history:

    st.markdown("---")

    if st.button(
        "🗑 Մաքրել զրույցը",
        use_container_width=True
    ):

        st.session_state.chat_history = []

        st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div class="footer">

    <strong>🛡 ԿԻԲԵՐՊԱՇՏՊԱՆ</strong>

    <p>
        Իմացիր։ Պաշտպանիր։ Մնա անվտանգ։
    </p>

    © 2026 ԿԻԲԵՐՊԱՇՏՊԱՆ | ԿԻԲԵՐԱՆՎՏԱՆԳՈՒԹՅՈՒՆ

</div>
""")
