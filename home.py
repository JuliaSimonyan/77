import streamlit as st
import streamlit.components.v1 as components
import base64
from pathlib import Path

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], .stApp {
            margin: 0;
            padding: 0;
            background: #eeeedf;
        }
        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        [data-testid="stDecoration"],
        footer {
            display: none !important;
        }
        .block-container {
            max-width: 100% !important;
            padding: 0 !important;
            margin: 0 !important;
        }
        iframe {
            display: block;
            width: 100%;
            border: 0;
        }
    </style>
    """,
    unsafe_allow_html=True,
)
def get_image_base64(filename):
    image_path = Path(__file__).parent / filename

    with open(image_path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("utf-8")

    extension = image_path.suffix.lower()

    mime_types = {
        ".png": "image/png",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
        ".webp": "image/webp"
    }

    mime = mime_types.get(extension, "image/png")

    return f"data:{mime};base64,{encoded}"


image1 = get_image_base64("image1.png")
image2 = get_image_base64("image2.png")
image3 = get_image_base64("image3.png")
website_html = r"""
<!DOCTYPE html>
<html lang="hy">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ԱՆՎՏԱՆԳ ԳՈՏԻ | COAF SMART</title>

<style>
:root {
    --ink: #071522;
    --navy: #061b2b;
    --blue: #1267d5;
    --cyan: #70e2f2;
    --cream: #f1f0e5;
    --white: #ffffff;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background: var(--cream);
    color: var(--ink);
}

section {
    width: 100%;
    min-height: 100vh;
    position: relative;
    overflow: hidden;
}

nav {
    position: absolute;
    top: 28px;
    right: 5%;
    z-index: 5;
    display: flex;
    align-items: center;
    gap: clamp(14px, 2.2vw, 30px);
}

nav a {
    color: var(--white);
    text-decoration: none;
    font-weight: 700;
    font-size: 13px;
    letter-spacing: .5px;
    transition: color .2s ease;
}

nav a:hover {
    color: var(--cyan);
}

.home {
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 120px 24px 90px;
    color: var(--cream);
    background:
        linear-gradient(
            115deg,
            rgba(2, 15, 27, .96),
            rgba(4, 47, 72, .84)
        ),
        url('https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=2000&q=85')
        center/cover;
}

.home-content {
    max-width: 1100px;
}

.home .small {
    margin-bottom: 28px;
    color: var(--cyan);
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 3px;
}

.home h1 {
    font-size: clamp(42px, 8vw, 108px);
    line-height: 1.08;
    letter-spacing: -2px;
}

.home p {
    margin-top: 28px;
    color: var(--cyan);
    font-size: clamp(14px, 2vw, 21px);
    letter-spacing: 3px;
    font-weight: 700;
}

.home .scroll {
    position: absolute;
    bottom: 32px;
    color: rgba(255,255,255,.75);
    font-size: 12px;
    letter-spacing: 2px;
}

.about {
    padding: 90px 7%;
    background: #5d7ff0;
    color: #071b40;
}

.about h1 {
    text-align: center;
    margin-bottom: 65px;
    color: #071b40;
    font-size: clamp(40px, 6vw, 72px);
}

.about-content {
    max-width: 1300px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: 1.15fr .85fr;
    gap: clamp(35px, 6vw, 90px);
    align-items: center;
}

.about-text {
    font-size: clamp(21px, 2.3vw, 31px);
    line-height: 1.55;
}

.about-list {
    padding: 30px 34px;
    background: rgba(255,255,255,.16);
    border: 1px solid rgba(255,255,255,.3);
    border-radius: 22px;
    color: #102d68;
    font-size: clamp(17px, 1.7vw, 23px);
    font-weight: 700;
    line-height: 1.45;
}

.about-list p {
    margin: 0 0 20px;
}

.about-list p:last-child {
    margin-bottom: 0;
}

.cyber {
    min-height: 100vh;
    padding: 90px 6%;
    display: grid;
    grid-template-columns:
        minmax(220px, .8fr)
        minmax(280px, 1.05fr)
        minmax(300px, 1.15fr);
    gap: clamp(24px, 3vw, 48px);
    align-items: center;
    background:
        linear-gradient(
            145deg,
            #dce7ff 0%,
            #f1f0e5 58%,
            #e4edff 100%
        );
}

.cyber-title {
    align-self: stretch;
    display: flex;
    align-items: center;
}

.cyber-title h1 {
    font-size: clamp(34px, 20px, 66px);
    line-height: 1.12;
    font-weight: 800;
    letter-spacing: -2px;
}

.image-grid {
    display: grid;
    grid-template-rows: repeat(2, minmax(230px, 1fr));
    gap: 22px;
    align-self: stretch;
    min-height: 560px;
}

.image-card {
    position: relative;
    overflow: hidden;
    min-height: 230px;
    border-radius: 22px;
    background: #092c4c;
    box-shadow: 0 16px 35px rgba(5, 35, 75, .16);
}

.image-card img {
    display: block;
    width: 100%;
    height: 100%;
    min-height: 230px;
    object-fit: cover;
    transition: transform .45s ease;
}

.image-card:hover img {
    transform: scale(1.045);
}

.image-card::after {
    content: "";
    position: absolute;
    inset: 35% 0 0;
    background: linear-gradient(
        transparent,
        rgba(2, 15, 31, .78)
    );
}

.image-caption {
    position: absolute;
    z-index: 1;
    left: 22px;
    right: 18px;
    bottom: 20px;
    color: white;
    font-size: 19px;
    font-weight: 700;
}

.info-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 18px;
    align-content: center;
}

.info-card {
    min-height: 235px;
    padding: 24px 21px;
    border-radius: 20px;
    background: rgba(255,255,255,.83);
    border: 1px solid rgba(18, 103, 213, .12);
    box-shadow: 0 12px 28px rgba(20, 55, 105, .08);
    transition: transform .25s ease, box-shadow .25s ease;
}

.info-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 18px 35px rgba(20, 55, 105, .14);
}

.number {
    width: 38px;
    height: 38px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 18px;
    border-radius: 12px;
    background: #0d4da5;
    color: white;
    font-size: 17px;
    font-weight: 800;
}

.info-card h2 {
    margin-bottom: 11px;
    color: #0b356c;
    font-size: 17px;
    line-height: 1.3;
}

.info-card p {
    color: #34465d;
    font-size: 14px;
    line-height: 1.55;
}

.safe {
    padding: 65px 6% 100px;
    background: var(--cream);
}

.address {
    display: flex;
    flex-wrap: wrap;
    gap: 55px;
    font-size: 15px;
    font-weight: 700;
    line-height: 1.8;
}

.address-block {
    min-width: 230px;
}

.address-title {
    display: block;
    margin-bottom: 8px;
    color: #0d4da5;
    letter-spacing: 1px;
}

.shield {
    width: min(390px, 38vw);
    height: 300px;
    margin: 50px 0 0 auto;
    overflow: hidden;
    border-radius: 24px;
    background: #061b2b;
    box-shadow: 0 18px 40px rgba(5, 35, 75, .18);
}

.shield img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.safe h2 {
    max-width: 850px;
    margin-top: 42px;
    font-size: clamp(25px, 3.7vw, 54px);
    line-height: 1.2;
    font-weight: 500;
}

.safe h3 {
    margin-top: 115px;
    text-align: center;
    color: #0d4da5;
    font-size: clamp(24px, 4vw, 52px);
    letter-spacing: 7px;
}

.safe h1 {
    margin-top: 12px;
    text-align: center;
    font-size: clamp(45px, 9vw, 125px);
    line-height: 1;
    letter-spacing: -5px;
    color: #061b2b;
}

footer {
    position: absolute;
    bottom: 22px;
    left: 6%;
    right: 6%;
    color: #526071;
    font-size: 13px;
    line-height: 1.6;
}

@media (max-width: 1050px) {
    .cyber {
        grid-template-columns: 1fr 1fr;
        padding: 75px 5%;
    }

    .cyber-title {
        grid-column: 1 / -1;
    }

    .cyber-title h1 br {
        display: none;
    }

    .image-grid {
        min-height: 520px;
    }

    .info-grid {
        grid-template-columns: 1fr;
    }

    .info-card {
        min-height: 0;
    }
}

@media (max-width: 700px) {
    section {
        min-height: auto;
    }

    .home {
        min-height: 100vh;
        padding-top: 150px;
    }

    nav {
        top: 20px;
        left: 15px;
        right: 15px;
        justify-content: center;
        flex-wrap: wrap;
        gap: 12px 18px;
    }

    nav a {
        font-size: 11px;
    }

    .home .small {
        font-size: 12px;
        letter-spacing: 2px;
    }

    .home h1 {
        letter-spacing: -1px;
    }

    .home p {
        letter-spacing: 1.5px;
    }

    .about {
        padding: 65px 7%;
    }

    .about h1 {
        margin-bottom: 35px;
    }

    .about-content {
        grid-template-columns: 1fr;
        gap: 28px;
    }

    .about-list {
        padding: 24px;
    }

    .cyber {
        grid-template-columns: 1fr;
        padding: 65px 6%;
        gap: 25px;
    }

    .cyber-title {
        grid-column: auto;
    }

    .cyber-title h1 {
        font-size: 42px;
    }

    .image-grid {
        min-height: 0;
        grid-template-rows: repeat(2, 230px);
    }

    .info-grid {
        grid-template-columns: 1fr 1fr;
        gap: 12px;
    }

    .info-card {
        padding: 18px 15px;
    }

    .info-card h2 {
        font-size: 15px;
    }

    .info-card p {
        font-size: 13px;
    }

    .safe {
        padding: 55px 7% 95px;
    }

    .address {
        gap: 25px;
        font-size: 13px;
    }

    .shield {
        width: 100%;
        height: 220px;
        margin: 35px 0 0;
    }

    .safe h2 {
        margin-top: 35px;
    }

    .safe h3 {
        margin-top: 65px;
        letter-spacing: 4px;
    }

    .safe h1 {
        letter-spacing: -2px;
    }

    footer {
        position: relative;
        display: block;
        margin-top: 45px;
        left: auto;
        right: auto;
        bottom: auto;
    }
}

@media (max-width: 420px) {
    .info-grid {
        grid-template-columns: 1fr;
    }

    .info-card {
        min-height: 0;
    }
}
</style>
</head>

<body>

<section class="home" id="home">
   

    <div class="home-content">
        <div class="small">
            COAF SMART | ԾՐԱԳՐԱՎՈՐՄԱՆ 77 ԽՈՒՄԲ
        </div>

        <h1>ԵՂԻ՛Ր ԿԻԲԵՌԱՆՎՏԱՆԳ</h1>

        <p>ԿԻԲԵՌԱՆՎՏԱՆԳՈՒԹՅԱՆ ԾՐԱԳԻՐ</p>
    </div>

    <div class="scroll">
       ՍԵՂՄԻՐ ՝ ԲԱՑԱՀԱՅՏԵԼՈՒ ՀԱՄԱՐ
    </div>
</section>

<section class="about" id="about">
    <h1>ՄԵՐ ՄԱՍԻՆ</h1>

    <div class="about-content">
        <div class="about-text">
            Մենք COAF SMART կենտրոնի Ծրագրավորման 77 խմբի
            աշակերտներն ենք։ Մեր նպատակն է ստեղծել ապահով
            թվային միջավայր բոլորի համար՝ սովորեցնելով
            պաշտպանվել կիբեռհանցագործություններից,
            խաբեություններից և համակարգչային վտանգներից։
        </div>

        <div class="about-list">
            <p>1. Կիբերբուլինգ․ ինչպես ճանաչել և կանխել այն։</p>
            <p>2. Ֆիշինգ․ ինչպես տարբերել կեղծ հղումներն ու նամակները։</p>
            <p>3. Վիրուսներ և վնասակար ծրագրեր․ ինչպես պաշտպանվել։</p>
            <p>4. Անձնական տվյալներ․ ինչպես ապահով պահել գաղտնաբառերը։</p>
        </div>
    </div>
</section>

<section class="cyber" id="cyber">
    <div class="cyber-title">
        <h1>
            Ի՞ՆՉ Է<br>
            ԿԻԲԵՌ<br>
            ԱՆՎՏԱՆԳՈՒԹՅՈՒՆԸ
        </h1>
    </div>

    <div class="image-grid">
        <div class="image-card">
           <img src="IMAGE1_PLACEHOLDER" alt="Թվային անվտանգություն">
            <div class="image-caption">
                Թվային անվտանգություն
            </div>
        </div>

        <div class="image-card">
            <img src="IMAGE2_PLACEHOLDER" alt="Անձնական տվյալների պաշտպանություն">

            <div class="image-caption">
                Տվյալների պաշտպանություն
            </div>
        </div>
    </div>

    <div class="info-grid">
        <article class="info-card">
            <div class="number">1</div>
            <h2>Կիբեռհարձակումներ և վիրուսներ</h2>
            <p>
                Ծանոթացիր տարածված սպառնալիքներին,
                սովորիր ճանաչել վտանգավոր հղումներն
                ու կասկածելի նամակները։
            </p>
        </article>

        <article class="info-card">
            <div class="number">2</div>
            <h2>Անձնական տվյալների պաշտպանություն</h2>
            <p>
                Օգտագործիր ուժեղ գաղտնաբառեր,
                երկքայլ հաստատում և սոցիալական
                ցանցերի անվտանգության կարգավորումներ։
            </p>
        </article>

        <article class="info-card">
            <div class="number">3</div>
            <h2>Անվտանգության գործիքներ</h2>
            <p>
                Իմացիր հակավիրուսային ծրագրերի,
                անվտանգ կապի և գաղտնաբառերի
                կառավարիչների նշանակությունը։
            </p>
        </article>

        <article class="info-card">
            <div class="number">4</div>
            <h2>Թվային աշխարհի նորություններ</h2>
            <p>
                Հետևիր տվյալների արտահոսքերի,
                նոր սպառնալիքների և կիբեռանվտանգության
                կարևոր զարգացումների մասին տեղեկություններին։
            </p>
        </article>
    </div>
</section>

<section class="safe" id="safe">
    <div class="address">
        <div class="address-block">
            <span class="address-title">
           - ՄԵՐ ՆՊԱՏԱԿԸ — Ստեղծել ավելի ապահով թվային միջավայր։
           </span>
- ՄԵՐ ԱՌԱՔԵԼՈՒԹՅՈՒՆԸ — Տարածել կիբեռանվտանգության մասին գիտելիքներ։
- ՄԵՐ ԿԱՐԾԻՔԸ — Անվտանգությունը սկսվում է գիտակցված ընտրությունից։
        </div>

        <div class="address-block">
            <span class="address-title">
        - Մի՛ տարածիր անձնական տվյալներդ։
            </span>
- Օգտագործի՛ր ուժեղ գաղտնաբառեր։
- Մի՛ բացիր կասկածելի հղումներ։
- Մի՛ վստահիր անծանոթ հաղորդագրություններին։
        </div>
    </div>

    <div class="shield">
       <img src="IMAGE3_PLACEHOLDER" alt="Կիբեռանվտանգություն">
    </div>

    <h2>
        Այսուհետ դու կարող ես ավելի ապահով լինել թվային աշխարհում։
    </h2>

    <h3>ԵՂԻ՛Ր</h3>

    <h1>ԿԻԲԵՌԱՆՎՏԱՆԳ</h1>

    <footer>
        2026 թ․ COAF SMART։ Կայքը ստեղծվել է
        Ծրագրավորման 77 խմբի աշակերտների կողմից։
    </footer>
</section>

</body>
</html>
"""
website_html = (
    website_html
    .replace("IMAGE1_PLACEHOLDER", image1)
    .replace("IMAGE2_PLACEHOLDER", image2)
    .replace("IMAGE3_PLACEHOLDER", image3)
)
components.html(
    website_html,
    height=900,
    scrolling=True,
)
