
import os
import streamlit as st
import requests


# =========================================================
# AI CONFIGURATION
# =========================================================

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

DEFAULT_GROQ_MODEL = "openai/gpt-oss-20b"
DEFAULT_OLLAMA_MODEL = "llama3.2:1b"
DEFAULT_OLLAMA_URL = "http://localhost:11434"

PROVIDERS = ["Groq AI", "Ollama"]


class AIServiceError(Exception):
    pass


# =========================================================
# SECRETS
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
# GROQ AI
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
        raise AIServiceError("Groq-ի պատասխանը ուշանում է։")

    except requests.exceptions.ConnectionError:
        raise AIServiceError("Չհաջողվեց միանալ Groq սերվերին։")

    except requests.exceptions.RequestException:
        raise AIServiceError("Groq կապի սխալ առաջացավ։")

    if response.status_code == 401:
        raise AIServiceError("Groq API բանալին սխալ է։")

    if response.status_code == 403:
        raise AIServiceError("Groq-ը մերժել է հարցումը։")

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
# OLLAMA AI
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
        raise AIServiceError("Ollama-ի պատասխանը ուշանում է։")

    except requests.exceptions.ConnectionError:
        raise AIServiceError(
            "Չհաջողվեց միանալ Ollama-ին։ Ստուգիր սերվերը։"
        )

    except requests.exceptions.RequestException:
        raise AIServiceError("Ollama կապի սխալ առաջացավ։")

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

    raise AIServiceError("Ընտրված AI ծառայությունը ճանաչված չէ։")


# =========================================================
# ARMENIAN TO ENGLISH TRANSLATION
# =========================================================

def translate_to_english(question, provider):

    messages = [
        {
            "role": "system",
            "content": """
You are a professional Armenian-to-English translator.

Translate the user's Armenian text into clear English.

Rules:
- Preserve the original meaning.
- Do not answer the question.
- Do not add explanations.
- Return only the English translation.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    return ai_request(provider, messages, 1000)


# =========================================================
# CYBERSECURITY AI ASSISTANT
# =========================================================

def solve_cybersecurity_question(question, provider):

    messages = [
        {
            "role": "system",
            "content": """
You are CYBERDEFENDER, a helpful cybersecurity education
assistant.

Your task is to help users understand cybersecurity
and protect themselves online.

SPECIALIZATION:

1. Password safety and account protection.
2. Phishing emails and suspicious links.
3. Online scams and fraud prevention.
4. Personal information and privacy.
5. Social media security.
6. Device and network safety.
7. Safe internet habits.
8. Recognizing suspicious messages and websites.
9. What to do if an account may be compromised.
10. Basic cybersecurity education.

RESPONSE STRUCTURE:

Explanation:
Explain the topic in simple language.

Possible risks:
Describe the relevant security risks.

Recommended protection:
Give practical defensive recommendations.

What to do next:
Provide clear and safe next steps.

IMPORTANT SAFETY RULES:

- Focus on prevention, education and defense.
- Never provide instructions for breaking into accounts,
  stealing passwords, bypassing security or compromising
  other people's devices.
- Do not help create malware, phishing campaigns or
  credential-stealing tools.
- Do not request passwords, API keys, verification codes
  or other secret information.
- Never claim that a website or file is safe without
  sufficient evidence.
- Do not invent facts or claim to have checked a device.
- Encourage users to involve a trusted adult when they
  encounter suspicious or upsetting online activity.
- If the question is unrelated to cybersecurity,
  politely explain your specialization.
- If the question is unclear, ask for clarification.
- Use simple, understandable English.

Return the complete answer in ENGLISH only.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    return ai_request(provider, messages, 2200)


# =========================================================
# ENGLISH TO ARMENIAN TRANSLATION
# =========================================================

def translate_to_armenian(answer, provider):

    messages = [
        {
            "role": "system",
            "content": """
You are a professional English-to-Armenian translator.

Translate the entire English response into natural,
fluent and grammatically correct Eastern Armenian.

Rules:
- Preserve the complete meaning.
- Do not summarize or omit information.
- Keep headings and numbered lists.
- Use natural Armenian terminology.
- Do not add explanations.
- Return Armenian text only.
"""
        },
        {
            "role": "user",
            "content": answer
        }
    ]

    return ai_request(provider, messages, 2500)


# =========================================================
# COMPLETE AI PIPELINE
# =========================================================

def process_question(question, provider):

    question = question.strip()

    if not question:
        raise AIServiceError("Հարցը դատարկ է։")

    english_question = translate_to_english(
        question,
        provider
    )

    english_answer = solve_cybersecurity_question(
        english_question,
        provider
    )

    armenian_answer = translate_to_armenian(
        english_answer,
        provider
    )

    if not armenian_answer.strip():
        raise AIServiceError(
            "Չհաջողվեց ստանալ վերջնական պատասխանը։"
        )

    return armenian_answer


# =========================================================
# DESIGN
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #e5ebdf;
    --banner: #e9e1ce;
    --card: #f8f6ef;
    --border: #d9dfd2;
    --green: #2a5a40;
    --green-dark: #234b34;
    --green-title: #285239;
    --text: #25372b;
    --muted: #657568;
}

html, body, [class*="css"],
.stApp, input, textarea, button, label {
    font-family: 'Noto Sans Armenian', sans-serif !important;
}

.stApp {
    background: var(--bg);
    color: var(--text);
}

header[data-testid="stHeader"],
#MainMenu,
footer {
    display: none;
}

.block-container {
    max-width: 1250px !important;
    padding: 2rem 5% 3rem 5% !important;
}

/* HERO */

.hero {
    background: var(--banner);
    border: 1px solid #d8cfb8;
    border-radius: 20px;
    padding: 55px 30px;
    text-align: center;
    margin-bottom: 35px;
    box-shadow: 0 5px 20px rgba(42,90,64,.05);
}

.hero-icon {
    font-size: 43px;
    margin-bottom: 12px;
}

.hero h1 {
    color: var(--green-title);
    font-size: clamp(30px, 5vw, 48px);
    font-weight: 800;
    margin-bottom: 12px;
}

.hero p {
    color: #526052;
    font-size: 16px;
    line-height: 1.8;
}

/* HEADINGS */

h1, h2, h3 {
    color: var(--green-title) !important;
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

/* INFO CARD */

.info-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 22px;
    margin: 20px 0;
}

/* FORM */

[data-testid="stForm"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 28px;
    box-shadow: 0 6px 20px rgba(42,90,64,.05);
}

label p {
    color: var(--green-title) !important;
    font-weight: 700 !important;
}

[data-baseweb="select"] > div {
    background: #edf1eb !important;
    border-color: #d9dfd2 !important;
    border-radius: 10px !important;
}

[data-testid="stTextArea"] textarea {
    background: #edf1eb !important;
    color: #25372b !important;
    border: 1px solid #d9dfd2 !important;
    border-radius: 12px !important;
}

[data-testid="stTextArea"] textarea:focus {
    border-color: var(--green) !important;
    box-shadow: 0 0 0 2px rgba(42,90,64,.12) !important;
}

/* BUTTONS */

div.stButton > button,
[data-testid="stFormSubmitButton"] button {
    background: var(--green) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 20px !important;
    min-height: 45px;
    font-weight: 700 !important;
    transition: .2s;
}

div.stButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    background: var(--green-dark) !important;
    transform: translateY(-2px);
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 18px;
    margin-bottom: 15px;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* DIVIDER */

hr {
    border-color: #c7d4c1 !important;
    margin: 30px 0 !important;
}

/* FOOTER */

.custom-footer {
    text-align: center;
    padding: 35px 20px;
    margin-top: 45px;
    background: var(--banner);
    border-radius: 16px;
}

.custom-footer h3 {
    color: var(--green-title);
}

.custom-footer p {
    color: #526052;
}

/* MOBILE */

@media (max-width: 768px) {

    .block-container {
        padding: 1rem 4% 2rem 4% !important;
    }

    .hero {
        padding: 35px 18px;
    }

    [data-testid="stForm"] {
        padding: 18px;
    }
}

/* DARK MODE */

@media (prefers-color-scheme: dark) {

    :root {
        --bg: #18231c;
        --banner: #26372b;
        --card: #202e24;
        --border: #3b5140;
        --green: #477c5a;
        --green-dark: #376448;
        --green-title: #c3dec6;
        --text: #e5eee6;
        --muted: #b4c5b7;
    }

    .stApp {
        background: var(--bg);
        color: var(--text);
    }

    .hero p,
    .custom-footer p {
        color: #d0ddd2;
    }

    [data-testid="stTextArea"] textarea,
    [data-baseweb="select"] > div {
        background: #29392e !important;
        color: #edf5ee !important;
    }

    [data-testid="stChatMessage"] {
        color: #edf5ee;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero">

    <div class="hero-icon">🛡️</div>

    <h1>ԿԻԲԵՐՊԱՇՏՊԱՆ</h1>

    <p>
        Քո անձնական AI օգնականը կիբերանվտանգության աշխարհում։
        <br>
        Տուր հարցդ և ստացիր օգտակար խորհուրդներ հայերենով։
    </p>

</div>
""", unsafe_allow_html=True)


# =========================================================
# INTRODUCTION
# =========================================================

st.markdown("## Հարց ու պատասխան")

st.write("""
Ունե՞ս հարց կիբերանվտանգության վերաբերյալ։

Մեր AI օգնականը կօգնի հասկանալ առցանց վտանգները,
ճանաչել կասկածելի հաղորդագրությունները և պաշտպանել
քո անձնական տվյալներն ու հաշիվները։
""")

st.info(
    "Գրիր հայերենով։ AI-ն կմշակի հարցդ և պատասխանը "
    "կներկայացնի հայերենով։ Մի՛ ուղարկիր գաղտնաբառեր, "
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

st.divider()

st.header("💬 Մեր զրույցը")

if not st.session_state.chat_history:

    st.info(
        "Դեռ հարցեր չկան։ Գրիր քո առաջին հարցը և սկսիր զրույցը։"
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

st.divider()

st.header("Ներկայացրու քո հարցը")

with st.form("cyber_ai_form", clear_on_submit=True):

    provider = st.selectbox(
        "Ընտրիր AI ծառայությունը",
        options=PROVIDERS,
        index=0,
        help="Կարող ես ընտրել Groq AI կամ Ollama։"
    )

    question = st.text_area(
        "Քո հարցը",
        placeholder=(
            "Օրինակ՝ Ինչպե՞ս կարող եմ ճանաչել ֆիշինգային նամակը։"
        ),
        height=150
    )

    submitted = st.form_submit_button(
        "✉ Հարցնել AI օգնականին",
        use_container_width=True
    )


# =========================================================
# PROCESS QUESTION
# =========================================================

if submitted:

    if not question or not question.strip():

        st.warning("Խնդրում ենք գրել ձեր հարցը։")

    elif len(question.strip()) > 2000:

        st.warning(
            "Հարցը չափազանց երկար է։ Փորձիր այն կարճացնել։"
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

    st.divider()

    if st.button(
        "🗑 Մաքրել զրույցը",
        use_container_width=True
    ):

        st.session_state.chat_history = []
        st.rerun()


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="custom-footer">

    <h3>🛡️ ԿԻԲԵՐՊԱՇՏՊԱՆ</h3>

    <p>
        Իմացիր։ Պաշտպանիր։ Մնա անվտանգ։
    </p>

    <small>
        © 2026 ԿԻԲԵՐՊԱՇՏՊԱՆ | Կիբերանվտանգություն
    </small>

</div>
""", unsafe_allow_html=True)
