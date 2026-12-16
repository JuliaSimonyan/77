import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Եղիր Կիբեռանվտանգ",
    
    layout="wide",
    initial_sidebar_state="collapsed",
)
# Remove Streamlit's page padding so the website can use the full browser width.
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

# Original website source. The HTML and CSS below are kept intact.
website_html = r"""
<!DOCTYPE html>
<html lang="hy">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>THE SAFE ZONE | COAF SMART</title>

<style>
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    font-family: Georgia, serif;
    background: #eeeedf;
    color: #080808;
}

section {
    width: 100%;
    min-height: 100vh;
    position: relative;
    overflow: hidden;
}

/* NAVIGATION */

nav {
    position: absolute;
    top: 20px;
    right: 35px;
    z-index: 10;
    display: flex;
    gap: 25px;
}

nav a {
    color: white;
    text-decoration: none;
    font-family: Arial, sans-serif;
    font-weight: bold;
    font-size: 14px;
}

nav a:hover {
    color: #55caff;
}

/* SECTION 1 - HOME */

.home {
    background: linear-gradient(120deg, #00131d, #063b55, #020b14);
    color: #f1efdc;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 50px 20px;
}

.home h1 {
    font-size: clamp(45px, 8vw, 110px);
    line-height: 1.1;
    text-transform: uppercase;
}

.home p {
    font-size: 22px;
    margin-top: 30px;
    letter-spacing: 4px;
    color: #75dfff;
}

.home .small {
    position: absolute;
    top: 90px;
    left: 40px;
    font-size: 17px;
}

.home .scroll {
    position: absolute;
    bottom: 35px;
    font-size: 15px;
}

/* SECTION 2 - ABOUT */

.about {
    background: #5878f5;
    padding: 45px 5%;
}

.about h1 {
    text-align: center;
    font-size: clamp(45px, 6vw, 75px);
    margin-bottom: 80px;
}

.about-content {
    display: grid;
    grid-template-columns: 1.3fr 1fr;
    gap: 70px;
    align-items: center;
}

.about-text {
    font-size: clamp(23px, 2.5vw, 36px);
    line-height: 1.4;
}

.about-list {
    color: #173778;
    font-size: clamp(19px, 2vw, 29px);
    font-style: italic;
    font-weight: bold;
    line-height: 1.25;
}

.about-list p {
    margin-bottom: 18px;
}

/* SECTION 3 - CYBERSECURITY */

.cyber {
    background: linear-gradient(to bottom, #7894f7, #eeeedf 45%);
    display: grid;
    grid-template-columns: 26% 27% 24% 23%;
}

.cyber-title {
    display: flex;
    align-items: center;
    padding: 15px;
}

.cyber-title h1 {
    font-size: clamp(35px, 4.2vw, 70px);
    font-weight: normal;
    line-height: 1.15;
}

.images {
    border-left: 1px solid white;
    border-right: 1px solid white;
    padding: 20px;
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    gap: 25px;
}

.art {
    height: 42%;
    min-height: 180px;
    background: radial-gradient(circle, #0879df, #00112f);
    display: flex;
    justify-content: center;
    align-items: center;
    color: #55dfff;
    font-size: 100px;
    border: 2px solid #174d91;
}

.info {
    border-right: 1px solid white;
    padding: 25px 15px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 35px;
}

.item {
    display: flex;
    gap: 15px;
    align-items: flex-start;
}

.number {
    background: black;
    color: white;
    min-width: 30px;
    height: 28px;
    border-radius: 50%;
    display: flex;
    justify-content: center;
    align-items: center;
    font-family: Arial;
    font-weight: bold;
}

.item p {
    font-size: clamp(13px, 1.1vw, 20px);
    font-weight: bold;
    line-height: 1.4;
}

/* SECTION 4 - SAFE ZONE */

.safe {
    background: #eeeedf;
    padding: 35px 25px;
}

.address {
    display: flex;
    gap: 15%;
    margin-top: 55px;
    font-family: Arial, sans-serif;
    font-size: 19px;
    font-weight: bold;
    line-height: 1.4;
}

.shield {
    position: absolute;
    top: 40px;
    right: 0;
    width: 25%;
    height: 400px;
    background: radial-gradient(circle, #0755c9, #00102e);
    display: flex;
    align-items: center;
    justify-content: center;
}

.shield span {
    font-size: 150px;
    color: #54dfff;
    text-shadow: 0 0 30px #00aaff;
}

.safe h2 {
    margin-top: 45px;
    font-size: clamp(25px, 4vw, 65px);
    font-weight: normal;
}

.safe h3 {
    text-align: center;
    margin-top: 60px;
    font-size: 75px;
    font-weight: 900;
}

.safe h1 {
    text-align: center;
    margin-top: 50px;
    font-family: Arial, sans-serif;
    font-size: clamp(45px, 8.5vw, 145px);
    font-weight: 1000;
    letter-spacing: -5px;
}

footer {
    position: absolute;
    bottom: 15px;
    left: 5px;
    font-family: Arial, sans-serif;
    font-size: 17px;
    line-height: 1.7;
}

/* MOBILE */

@media(max-width: 800px) {

    nav {
        position: relative;
        right: auto;
        top: auto;
        padding: 20px;
        flex-wrap: wrap;
        justify-content: center;
    }

    .home {
        display: flex;
        flex-direction: column;
    }

    .about-content {
        grid-template-columns: 1fr;
        gap: 35px;
    }

    .about h1 {
        margin-bottom: 35px;
    }

    .cyber {
        grid-template-columns: 1fr;
    }

    .cyber-title {
        min-height: 300px;
    }

    .images {
        min-height: 500px;
    }

    .art {
        height: 220px;
    }

    .info {
        min-height: 400px;
    }

    .item p {
        font-size: 17px;
    }

    .address {
        flex-direction: column;
        gap: 25px;
        font-size: 14px;
    }

    .shield {
        position: relative;
        width: 100%;
        height: 250px;
        margin-top: 30px;
    }

    .safe h2 {
        font-size: 30px;
    }

    .safe h3 {
        font-size: 45px;
    }

    .safe h1 {
        font-size: 55px;
        letter-spacing: -2px;
    }

    footer {
        position: relative;
        margin-top: 40px;
    }
}
</style>
</head>

<body>

<!-- SECTION 1: HOME -->

<section class="home" id="home">

    
    <div>
        <div class="small">COAF SMART | 
ԾՐԱԳՐԱՎՈՐՈՒՄ 77</div>

        <h1>
            ԵՂԻՐ ԿԻԲԵՐԱՆՎՏԱՆԳ
        </h1>

        
    </div>

    <div class="scroll">Իջեք ներքև ավելին իմանալու համար ↓</div>

</section>


<!-- SECTION 2: ABOUT US -->

<section class="about" id="about">

    <h1>ՄԵՐ ՄԱՍԻՆ</h1>

    <div class="about-content">

        <div class="about-text">
            Մենք COAF SMART կենտրոնի
            Ծրագրավորման 77 խմբի աշակերտներն ենք։
            Մեր նպատակն է ստեղծել ապահով
            թվայնացված միջավայր բոլորի համար՝
            սովորեցնելով պաշտպանվել
            կիբեռհանցագործությունից, ֆիշինգից
            և համակարգչային վտանգներից։
        </div>

        <div class="about-list">

            <p>1) Կիբերբուլինգ — Ինչ է դա և ինչպես ճանաչել։</p>

            <p>2) Ֆիշինգ (Phishing) — Ինչպես ճանաչել կեղծ հղումները։</p>

            <p>3) Վիրուսներ և վնասակար ծրագրեր — Ինչպես պաշտպանվել։</p>

            <p>4) Անձնական տվյալներ — Գաղտնաբառերի ապահովություն։</p>

        </div>

    </div>

</section>


<!-- SECTION 3: WHAT IS CYBERSECURITY -->

<section class="cyber" id="cyber">

    <div class="cyber-title">
        <h1>
            Ի՞ՆՉ Է<br>
            ԿԻԲԵՐ<br>
            ԱՆՎՏԱՆԳՈՒԹՅՈՒՆԸ
        </h1>
    </div>

    <div class="images">

        <div class="art">🛡️</div>

        <div class="art">🔐</div>

    </div>

    <div class="info">

        <div class="item">
            <span class="number">1</span>
            <p>
                Կիբերհարձակումներ և վիրուսներ –
                Սպառնալիքները, տարածված
                սպառնալիքների մասին
                (օրինակ՝ վիրուսներ, ֆիշինգ,
                ransomware) և ինչպես ճանաչել
                վտանգավոր հղումներն ու նամակները։
            </p>
        </div>

        <div class="item">
            <span class="number">3</span>
            <p>
                Օնլայն անանունության գործիքներ
                և հավելվածներ – Անվտանգության
                ծրագրեր, VPN ծառայություններ և
                գաղտնաբառերի կառավարիչներ։
            </p>
        </div>

    </div>

    <div class="info">

        <div class="item">
            <span class="number">2</span>
            <p>
                Անձնական տվյալների
                պաշտպանություն – Գործնական
                խորհուրդներ, ուժեղ գաղտնաբառեր,
                երկքայլ նույնականացում (2FA) և
                սոցիալական ցանցերի անվտանգություն։
            </p>
        </div>

        <div class="item">
            <span class="number">4</span>
            <p>
                Կիբերհանցագործության
                նորություններ և վերլուծություններ –
                Տվյալների արտահոսքերի և թվային
                աշխարհի նորությունների մասին։
            </p>
        </div>

    </div>

</section>


<!-- SECTION 4: THE SAFE ZONE -->

<section class="safe" id="safe">

    <div class="address">

        <div>
            NEW YORK, USA<br>
            149 5TH AVE., SUITE 500<br>
            NEW YORK, NY 10010<br>
            +1 (212) 994-8234<br>
            COAF@COAF.ORG
        </div>

        <div>
            YEREVAN, ARMENIA<br>
            2/2 MELIK ADAMYAN<br>
            YEREVAN 0010, RA<br>
            +374 10 502076
        </div>

    </div>

    <div class="shield">
        <span>🛡️</span>
    </div>

    <h2>Այսուհետև դուք կիբեռանվանգ եք.</h2>

    <h3>WITH</h3>

    <h1>Անվտանգ զոնա</h1>

    <footer>
        Ստեղծվել է 2026 թվականին COAF SMART բարեգործական հիմնադրամի Ծրագրավորում 77 խմբի կողմից
    </footer>

</section>

</body>
</html>
"""

# Keep the embedded browser viewport close to a normal desktop viewport.
# The website itself scrolls inside this frame; each section's 100vh
# therefore remains one screen high instead of becoming thousands of pixels.
components.html(
    website_html,
    height=900,
    scrolling=True,
)
