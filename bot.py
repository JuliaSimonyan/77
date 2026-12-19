
import streamlit as st
import base64
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="ԿԻԲԵՐՊԱՇՏՊԱՆ | Թվային անվտանգություն",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- IMAGE LOADER ----------------

BASE_DIR = Path(__file__).parent
IMAGE_DIR = BASE_DIR

def get_image(filename):
    path = IMAGE_DIR / filename

    if not path.exists():
        st.warning(f"Image not found: {filename}")
        return ""

    extension = path.suffix.lower()

    mime_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp"
    }

    mime = mime_types.get(extension)

    if not mime:
        st.warning(f"Unsupported image format: {filename}")
        return ""

    encoded = base64.b64encode(
        path.read_bytes()
    ).decode("utf-8")

    return f"data:{mime};base64,{encoded}"


hero_image = get_image("hero.png")
feature1 = get_image("feature1.png")
feature2 = get_image("feature2.png")
feature3 = get_image("feature3.png")


# ---------------- CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #070e09;
    --surface: #101c14;
    --surface2: #14251a;
    --green: #35e887;
    --green-light: #8affb9;
    --text: #f2fff6;
    --muted: #a6b9ac;
    --border: rgba(53,232,135,.19);
}

* {
    box-sizing: border-box;
    scroll-behavior: smooth;
}

html {
    scroll-padding-top: 25px;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 50% 0%,
            #142c1d 0%,
            transparent 48%
        ),
        var(--bg);
    color: var(--text);
    font-family: 'Montserrat', sans-serif;
}

.block-container {
    max-width: 1180px !important;
    padding: 20px 35px 30px !important;
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer {
    display: none;
}

h1, h2, h3, p, span, a {
    font-family: 'Montserrat', sans-serif;
}

/* HEADER */

.site-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 15px;
    padding: 22px 0;
    border-bottom: 1px solid var(--border);
}

.logo {
    display: flex;
    align-items: center;
    gap: 12px;
    color: var(--green);
    font-size: 23px;
    font-weight: 800;
    letter-spacing: 1px;
}

.logo-icon {
    font-size: 32px;
    filter: drop-shadow(0 0 10px var(--green));
}

.nav-label {
    color: var(--muted);
    font-size: 13px;
}

/* NAVIGATION */

.top-menu {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    margin: 24px 0 10px;
    padding: 13px;
    background: rgba(16,28,20,.85);
    border: 1px solid var(--border);
    border-radius: 15px;
}

.top-menu a {
    display: inline-block;
    color: #d8f4e1 !important;
    text-decoration: none !important;
    padding: 11px 17px;
    border-radius: 9px;
    font-size: 12px;
    font-weight: 700;
    transition: .25s;
}

.top-menu a:hover {
    color: #06140b !important;
    background: var(--green);
    box-shadow: 0 0 18px rgba(53,232,135,.3);
}

/* HERO */

.hero {
    display: grid;
    grid-template-columns: 1.05fr .95fr;
    align-items: center;
    gap: 55px;
    padding: 75px 5px 85px;
    border-bottom: 1px solid var(--border);
}

.hero-content {
    min-width: 0;
}

.badge {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    padding: 10px 17px;
    margin-bottom: 25px;
    color: var(--green-light);
    background: rgba(53,232,135,.09);
    border: 1px solid var(--border);
    border-radius: 30px;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
}

.dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: var(--green);
    box-shadow: 0 0 12px var(--green);
}

.hero h1 {
    margin: 0 0 23px;
    color: var(--text);
    font-size: clamp(38px, 5vw, 65px);
    font-weight: 800;
    line-height: 1.22;
    letter-spacing: -2px;
}

.hero h1 span {
    color: var(--green);
    text-shadow: 0 0 22px rgba(53,232,135,.25);
}

.hero-description {
    max-width: 520px;
    margin-bottom: 25px;
    color: var(--muted);
    font-size: 14px;
    line-height: 2;
}

.hero-note {
    margin-bottom: 27px;
    color: var(--green-light);
    font-size: 12px;
    font-weight: 600;
}

.bot-button {
    display: inline-flex;
    justify-content: center;
    align-items: center;
    gap: 10px;
    padding: 16px 25px;
    background: var(--green);
    color: #06140b !important;
    border: 1px solid var(--green);
    border-radius: 12px;
    text-decoration: none !important;
    font-size: 13px;
    font-weight: 800;
    transition: .25s;
}

.bot-button:hover {
    background: var(--green-light);
    color: #06140b !important;
    transform: translateY(-4px);
    box-shadow: 0 10px 30px rgba(53,232,135,.25);
}

.hero-visual {
    width: 100%;
    height: 390px;
    overflow: hidden;
    border: 1px solid rgba(53,232,135,.35);
    border-radius: 25px;
    background: var(--surface);
    box-shadow: 0 20px 55px rgba(0,0,0,.3);
    position: relative;
}

.hero-visual img {
    width: 100%;
    height: 100%;
    display: block;
    object-fit: cover;
    object-position: center;
}

.hero-visual::after {
    content: "";
    position: absolute;
    inset: 55% 0 0;
    background: linear-gradient(transparent, rgba(4,15,8,.4));
    pointer-events: none;
}

/* SECTIONS */

.section {
    padding: 85px 0 35px;
    scroll-margin-top: 30px;
}

.section-head {
    text-align: center;
    max-width: 720px;
    margin: 0 auto 45px;
}

.kicker {
    color: var(--green);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.section-head h2 {
    margin: 15px 0;
    color: var(--text);
    font-size: clamp(24px, 3vw, 34px);
    font-weight: 800;
    line-height: 1.4;
}

.section-head p {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.9;
}

/* ABOUT */

.about-box {
    display: grid;
    grid-template-columns: 1.2fr .8fr;
    align-items: center;
    gap: 35px;
    padding: 38px;
    background: linear-gradient(135deg,#122219,#0d1811);
    border: 1px solid var(--border);
    border-radius: 22px;
    box-shadow: 0 15px 40px rgba(0,0,0,.15);
}

.about-copy h3 {
    margin-bottom: 18px;
    color: var(--green);
    font-size: 21px;
}

.about-copy p {
    color: #b6c9bc;
    font-size: 13px;
    line-height: 2.1;
}

.about-aside {
    display: flex;
    flex-direction: column;
    gap: 14px;
}

.mini-line {
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 18px;
    color: #dff8e7;
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 12px;
    font-size: 12px;
    font-weight: 600;
}

.mini-icon {
    color: var(--green);
    font-size: 20px;
}

/* FEATURES */

.features {
    display: grid;
    grid-template-columns: repeat(3,minmax(0,1fr));
    gap: 23px;
}

.feature {
    overflow: hidden;
    background: linear-gradient(145deg,#13251a,#0e1912);
    border: 1px solid var(--border);
    border-radius: 20px;
    transition: .3s;
}

.feature:hover {
    transform: translateY(-7px);
    border-color: var(--green);
    box-shadow: 0 15px 35px rgba(53,232,135,.1);
}

.feature-image {
    width: 100%;
    height: 205px;
    overflow: hidden;
    background: #14251a;
}

.feature-image img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
    transition: transform .4s;
}

.feature:hover .feature-image img {
    transform: scale(1.06);
}

.feature-content {
    padding: 24px;
}

.feature h3 {
    color: var(--green);
    font-size: 16px;
    margin: 0 0 12px;
}

.feature p {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.9;
    margin: 0;
}

/* HOW TO USE */

.steps {
    display: grid;
    grid-template-columns: repeat(3,1fr);
    gap: 18px;
}

.step {
    padding: 25px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 16px;
    text-align: center;
}

.step-number {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 45px;
    height: 45px;
    margin: 0 auto 17px;
    border-radius: 13px;
    background: rgba(53,232,135,.13);
    color: var(--green);
    font-size: 18px;
    font-weight: 800;
}

.step h3 {
    color: var(--text);
    font-size: 14px;
    margin-bottom: 10px;
}

.step p {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.8;
}

/* QUOTE */

.quote {
    padding: 55px 30px;
    text-align: center;
    background: linear-gradient(135deg,#142a1c,#09130c);
    border: 1px solid rgba(53,232,135,.3);
    border-radius: 23px;
}

.quote-mark {
    color: var(--green);
    font-size: 65px;
    line-height: 1;
}

.quote h2 {
    max-width: 800px;
    margin: 12px auto 20px;
    color: var(--text);
    font-size: clamp(20px,3vw,29px);
    line-height: 1.6;
}

.quote p {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.8;
}

/* CALL TO ACTION */

.cta {
    margin-top: 65px;
    padding: 48px 25px;
    text-align: center;
    background: #12241a;
    border: 1px solid var(--border);
    border-radius: 22px;
}

.cta h2 {
    color: var(--text);
    font-size: clamp(22px,3vw,32px);
    margin-bottom: 13px;
}

.cta p {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.8;
    margin-bottom: 25px;
}

/* FOOTER */

.footer {
    margin-top: 85px;
    padding: 38px 10px;
    text-align: center;
    border-top: 1px solid var(--border);
}

.footer strong {
    color: var(--green);
    font-size: 17px;
}

.footer p {
    color: #91a498;
    font-size: 11px;
    line-height: 1.9;
    margin-top: 10px;
}

/* RESPONSIVE */

@media(max-width:850px) {
    .hero {
        grid-template-columns: 1fr;
        gap: 35px;
        padding: 55px 0;
    }

    .hero-content {
        text-align: center;
    }

    .hero-description {
        margin-left: auto;
        margin-right: auto;
    }

    .about-box {
        grid-template-columns: 1fr;
    }

    .features {
        grid-template-columns: repeat(2,minmax(0,1fr));
    }
}

@media(max-width:600px) {
    .block-container {
        padding: 12px 18px 25px !important;
    }

    .site-header {
        justify-content: center;
        text-align: center;
    }

    .logo {
        font-size: 19px;
    }

    .top-menu {
        gap: 5px;
        padding: 9px;
    }

    .top-menu a {
        padding: 9px 11px;
        font-size: 10px;
    }

    .hero h1 {
        font-size: 40px;
    }

    .hero-visual {
        height: 270px;
    }

    .features,
    .steps {
        grid-template-columns: 1fr;
    }

    .about-box {
        padding: 24px;
    }

    .section {
        padding-top: 65px;
    }

    .quote {
        padding: 35px 20px;
    }

    .bot-button {
        width: 100%;
        max-width: 300px;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.html("""
<div class="site-header">
    <div class="logo">
        <span class="logo-icon">🛡</span>
        ԿԻԲԵՐՊԱՇՏՊԱՆ
    </div>

    <div class="nav-label">
        Քո թվային անվտանգության ուղեկիցը
    </div>
</div>

<div class="top-menu">
    <a href="#home">ԳԼԽԱՎՈՐ</a>
    <a href="#about">ՄԵՐ ՄԱՍԻՆ</a>
    <a href="#features">ՀՆԱՐԱՎՈՐՈՒԹՅՈՒՆՆԵՐ</a>
    <a href="#steps">ԻՆՉՊԵՍ ՕԳՏՎԵԼ</a>
    <a href="#contact">ԿԱՊ</a>
</div>
""")


# ---------------- HERO ----------------

st.html(f"""
<section class="hero" id="home">

    <div class="hero-content">

        <div class="badge">
            <span class="dot"></span>
            ԹՎԱՅԻՆ ԱՆՎՏԱՆԳՈՒԹՅՈՒՆ
        </div>

        <h1>
            Պաշտպանի՛ր<br>
            քո թվային <span>աշխարհը</span>
        </h1>

        <p class="hero-description">
            Ծանոթացի՛ր մեր Telegram բոտին, որը կօգնի
            ստեղծել ուժեղ և դժվար գուշակվող գաղտնաբառեր։
            Քո առցանց անվտանգության առաջին քայլը
            սկսվում է այստեղ։
        </p>

        <p class="hero-note">
            ✓ Պարզ օգտագործում &nbsp; ✓ Արագ արդյունք
        </p>

        <a href="https://t.me/aipassword_bot"
           target="_blank"
           rel="noopener noreferrer"
           class="bot-button">
            ✈ Բացել Telegram բոտը
        </a>

    </div>

    <div class="hero-visual">
        <img src="{hero_image}" alt="Կիբեռանվտանգության պատկեր">
    </div>

</section>
""")


# ---------------- ABOUT ----------------

st.html("""
<section class="section" id="about">

    <div class="section-head">
        <span class="kicker">ՄԵՐ ՄԱՍԻՆ</span>

        <h2>
            Անվտանգությունը սկսվում է ճիշտ ընտրությունից
        </h2>

        <p>
            Ծանոթացիր ԿիբերՊաշտպանին և իմացիր,
            թե ինչպես կարող է այն օգնել քեզ։
        </p>
    </div>

    <div class="about-box">

        <div class="about-copy">
            <h3>Ի՞նչ է ԿիբերՊաշտպանը</h3>

            <p>
                ԿիբերՊաշտպանը Telegram բոտ է, որի հիմնական
                նպատակը օգտատերերին ուժեղ գաղտնաբառեր
                ստեղծելու հարցում օգնելն է։

                Այն նախատեսված է թվային անվտանգության
                կարևորության մասին իրազեկվածությունը
                բարձրացնելու և անձնական հաշիվների
                պաշտպանությունն ավելի հասանելի դարձնելու համար։
            </p>
        </div>

        <div class="about-aside">

            <div class="mini-line">
                <span class="mini-icon">⌘</span>
                Գաղտնաբառերի անհատական կարգավորում
            </div>

            <div class="mini-line">
                <span class="mini-icon">◇</span>
                Տարբեր տեսակի նշանների համադրում
            </div>

            <div class="mini-line">
                <span class="mini-icon">✓</span>
                Ավելի ուժեղ պաշտպանություն առցանց
            </div>

        </div>

    </div>

</section>
""")


# ---------------- FEATURES ----------------

st.html(f"""
<section class="section" id="features">

    <div class="section-head">
        <span class="kicker">ՀՆԱՐԱՎՈՐՈՒԹՅՈՒՆՆԵՐ</span>

        <h2>
            Այն ամենը, ինչ պետք է ուժեղ գաղտնաբառի համար
        </h2>

        <p>
            Բոտի հիմնական առանձնահատկությունները՝
            ներկայացված պարզ և հասկանալի ձևով։
        </p>
    </div>

    <div class="features">

        <div class="feature">
            <div class="feature-image">
                <img src="{feature1}" alt="Ուժեղ գաղտնաբառեր">
            </div>
            <div class="feature-content">
                <h3>Ուժեղ գաղտնաբառեր</h3>
                <p>
                    Ստեղծիր բարդ համադրություններ,
                    որոնք դժվար է գուշակել։
                </p>
            </div>
        </div>

        <div class="feature">
            <div class="feature-image">
                <img src="{feature2}" alt="Անհատական ընտրություն">
            </div>
            <div class="feature-content">
                <h3>Անհատական ընտրություն</h3>
                <p>
                    Ընտրիր գաղտնաբառի երկարությունն
                    ու նախընտրած նշանները։
                </p>
            </div>
        </div>

        <div class="feature">
            <div class="feature-image">
                <img src="{feature3}" alt="Տարբեր նշաններ">
            </div>
            <div class="feature-content">
                <h3>Տարբեր նշաններ</h3>
                <p>
                    Համադրիր մեծատառեր, փոքրատառեր,
                    թվեր և հատուկ նշաններ։
                </p>
            </div>
        </div>

    </div>

</section>
""")


# ---------------- HOW TO USE ----------------

st.html("""
<section class="section" id="steps">

    <div class="section-head">
        <span class="kicker">ՍԿՍԻՐ ԱՅՍՏԵՂԻՑ</span>

        <h2>Ինչպե՞ս օգտվել բոտից</h2>

        <p>
            Ընդամենը երեք պարզ քայլ՝
            քո գաղտնաբառը ստեղծելու համար։
        </p>
    </div>

    <div class="steps">

        <div class="step">
            <div class="step-number">1</div>
            <h3>Բացի՛ր բոտը</h3>
            <p>
                Անցիր մեր Telegram բոտ և սկսիր
                օգտագործել դրա հնարավորությունները։
            </p>
        </div>

        <div class="step">
            <div class="step-number">2</div>
            <h3>Ընտրի՛ր կարգավորումները</h3>
            <p>
                Նշիր գաղտնաբառի ցանկալի երկարությունն
                ու օգտագործվող նշանները։
            </p>
        </div>

        <div class="step">
            <div class="step-number">3</div>
            <h3>Ստացի՛ր արդյունքը</h3>
            <p>
                Ստեղծիր նոր գաղտնաբառ և պահպանիր
                այն անվտանգ վայրում։
            </p>
        </div>

    </div>

</section>
""")


# ---------------- QUOTE ----------------

st.html("""
<section class="section">

    <div class="quote">

        <div class="quote-mark">“</div>

        <h2>
            Քո գաղտնաբառը քո թվային աշխարհի բանալին է։
            Պահպանի՛ր այն խելամտորեն։
        </h2>

        <p>
            Մի՛ օգտագործիր նույն գաղտնաբառը տարբեր հաշիվների համար։
        </p>

    </div>

</section>
""")


# ---------------- CALL TO ACTION ----------------

st.html("""
<section class="cta" id="contact">

    <h2>Պատրա՞ստ ես պաշտպանել քո թվային աշխարհը</h2>

    <p>
        Սկսիր հենց հիմա և կատարիր առաջին քայլը
        դեպի ավելի անվտանգ առցանց միջավայր։
    </p>

    <a href="https://t.me/aipassword_bot"
       target="_blank"
       rel="noopener noreferrer"
       class="bot-button">
        ✈ Միանալ Telegram բոտին
    </a>

</section>
""")


# ---------------- FOOTER ----------------

st.html("""
<div class="footer">

    <strong>🛡 ԿԻԲԵՐՊԱՇՏՊԱՆ</strong>

    <p>
        Թվային անվտանգությունը սկսվում է քեզնից։
    </p>

    <p>
        © 2026 Բոլոր իրավունքները պաշտպանված են։
    </p>

</div>
""")
