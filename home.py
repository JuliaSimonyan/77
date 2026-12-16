import streamlit as st
import streamlit.components.v1 as components

st.markdown(
    """
    <style>
        html, body, [data-testid="stAppViewContainer"], .stApp {
            margin: 0;
            padding: 0;
            background: #071827;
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

website_html = r"""
<!DOCTYPE html>
<html lang="hy">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Եղիր կիբեռանվտանգ | COAF SMART</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;500;600;700;800;900&display=swap');

:root {
    --navy: #071827;
    --blue: #0c3d5d;
    --cyan: #66d9f2;
    --cream: #f2f3e9;
    --ink: #102333;
    --muted: #547080;
}
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}
body {
    font-family: 'Noto Sans Armenian', Arial, sans-serif;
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
    right: 6%;
    z-index: 10;
    display: flex;
    gap: 28px;
}
nav a {
    color: #eafaff;
    text-decoration: none;
    font-size: 14px;
    font-weight: 700;
    transition: color .2s ease;
}
nav a:hover {
    color: var(--cyan);
}
.home {
    min-height: 100vh;
    background:
        radial-gradient(circle at 78% 48%, rgba(36, 145, 190, .24), transparent 28%),
        linear-gradient(125deg, #061522 0%, #0a3550 55%, #071827 100%);
    color: #f4f7f2;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 50px;
    padding: 110px 9% 80px;
}
.home-copy {
    max-width: 760px;
    position: relative;
    z-index: 1;
}
.eyebrow {
    display: inline-block;
    color: var(--cyan);
    font-size: 14px;
    font-weight: 800;
    letter-spacing: 1.5px;
    margin-bottom: 25px;
}
.home h1 {
    font-size: clamp(42px, 6.4vw, 88px);
    line-height: 1.18;
    font-weight: 900;
    letter-spacing: -2px;
}
.home p {
    max-width: 610px;
    color: #c4e7f1;
    font-size: clamp(17px, 1.6vw, 21px);
    line-height: 1.8;
    margin-top: 28px;
}
.home-image {
    width: min(39%, 480px);
    min-width: 280px;
    aspect-ratio: 1 / 1;
    object-fit: cover;
    border-radius: 36px;
    border: 1px solid rgba(132, 226, 250, .4);
    box-shadow: 0 25px 80px rgba(0, 0, 0, .35);
}
.scroll {
    position: absolute;
    bottom: 30px;
    left: 9%;
    color: #a8dbe9;
    font-size: 13px;
    font-weight: 600;
}
.about {
    background: #dce8f5;
    padding: 95px 9%;
}
.section-kicker {
    color: #17628b;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 1.6px;
    margin-bottom: 14px;
}
.about h2, .safe h2 {
    font-size: clamp(36px, 5vw, 65px);
    line-height: 1.2;
    font-weight: 900;
}
.about-content {
    display: grid;
    grid-template-columns: 1.1fr .9fr;
    gap: clamp(35px, 7vw, 100px);
    align-items: center;
    margin-top: 55px;
}
.about-text {
    font-size: clamp(18px, 1.8vw, 24px);
    line-height: 1.9;
    color: #203d51;
}
.topic-list {
    display: grid;
    gap: 14px;
}
.topic {
    padding: 19px 22px;
    border-radius: 16px;
    background: rgba(255,255,255,.72);
    border: 1px solid rgba(18, 83, 122, .12);
    color: #173d58;
    font-size: 16px;
    line-height: 1.6;
    font-weight: 700;
    box-shadow: 0 8px 25px rgba(25, 69, 97, .06);
}
.cyber {
    background: #f5f5ec;
    padding: 95px 8%;
}
.cyber-heading {
    max-width: 800px;
    margin-bottom: 55px;
}
.cyber-heading h2 {
    font-size: clamp(36px, 5vw, 66px);
    line-height: 1.2;
    font-weight: 900;
    color: #102c40;
}
.cyber-heading p {
    color: var(--muted);
    font-size: 18px;
    line-height: 1.8;
    margin-top: 18px;
}
.cyber-layout {
    display: grid;
    grid-template-columns: .85fr 1.15fr;
    gap: 45px;
    align-items: stretch;
}
.image-stack {
    display: grid;
    grid-template-rows: 1fr 1fr;
    gap: 18px;
}
.image-stack img {
    width: 100%;
    height: 245px;
    object-fit: cover;
    border-radius: 22px;
    box-shadow: 0 15px 35px rgba(14, 43, 61, .14);
}
.info-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 17px;
}
.info-card {
    background: #fff;
    border: 1px solid #e2e8e6;
    border-radius: 20px;
    padding: 25px 23px;
    min-height: 205px;
    box-shadow: 0 12px 30px rgba(22, 54, 70, .06);
}
.number {
    width: 38px;
    height: 38px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    background: #0c5278;
    color: white;
    font-size: 16px;
    font-weight: 800;
    margin-bottom: 17px;
}
.info-card h3 {
    font-size: 18px;
    line-height: 1.45;
    color: #123b55;
    margin-bottom: 10px;
}
.info-card p {
    font-size: 14px;
    line-height: 1.8;
    color: #597080;
}
.safe {
    min-height: 90vh;
    background: linear-gradient(135deg, #071827, #0a3c59);
    color: #f4f7f2;
    padding: 90px 9% 115px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}
.safe-content {
    display: grid;
    grid-template-columns: 1.1fr .9fr;
    gap: 60px;
    align-items: center;
}
.safe .section-kicker {
    color: var(--cyan);
}
.safe h2 {
    max-width: 750px;
}
.safe p {
    max-width: 680px;
    color: #c4dce5;
    font-size: 18px;
    line-height: 1.9;
    margin-top: 25px;
}
.safe-image {
    width: 100%;
    max-height: 390px;
    object-fit: cover;
    border-radius: 28px;
    border: 1px solid rgba(132, 226, 250, .3);
}
.final-line {
    margin-top: 65px;
    padding-top: 28px;
    border-top: 1px solid rgba(220, 245, 255, .2);
    color: #75dff5;
    font-size: clamp(26px, 4vw, 48px);
    font-weight: 900;
    text-align: center;
}
footer {
    position: absolute;
    bottom: 22px;
    left: 9%;
    right: 9%;
    color: #a9c8d5;
    font-size: 12px;
    line-height: 1.7;
    text-align: center;
}
@media (max-width: 850px) {
    nav {
        position: relative;
        top: auto;
        right: auto;
        justify-content: center;
        flex-wrap: wrap;
        padding: 22px 18px;
        gap: 16px 22px;
        background: #071827;
    }
    .home {
        flex-direction: column;
        align-items: flex-start;
        padding: 65px 7% 90px;
        gap: 35px;
    }
    .home-image {
        width: 100%;
        max-width: 520px;
        min-width: 0;
        align-self: center;
    }
    .scroll {
        left: 7%;
    }
    .about, .cyber, .safe {
        padding: 70px 7%;
    }
    .about-content, .cyber-layout, .safe-content {
        grid-template-columns: 1fr;
        gap: 30px;
    }
    .image-stack {
        grid-template-columns: 1fr 1fr;
        grid-template-rows: auto;
    }
    .image-stack img {
        height: 190px;
    }
}
@media (max-width: 560px) {
    .home h1 {
        letter-spacing: -1px;
    }
    .info-grid {
        grid-template-columns: 1fr;
    }
    .image-stack {
        grid-template-columns: 1fr;
    }
    .image-stack img {
        height: 220px;
    }
    .topic {
        font-size: 14px;
    }
    footer {
        left: 7%;
        right: 7%;
    }
}
</style>
</head>
<body>

<nav>
    <a href="#home">Գլխավոր</a>
    <a href="#about">Մեր մասին</a>
    <a href="#cyber">Կիբեռանվտանգություն</a>
    <a href="#safe">Անվտանգության գոտի</a>
</nav>

<section class="home" id="home">
    <div class="home-copy">
        <span class="eyebrow">COAF SMART · ԾՐԱԳՐԱՎՈՐՈՒՄ 77</span>
        <h1>ԵՂԻ՛Ր ԿԻԲԵՌԱՆՎՏԱՆԳ</h1>
        <p>Սովորի՛ր ճանաչել թվային վտանգները, պաշտպանել անձնական տվյալներդ և անվտանգ գործել համացանցում։</p>
    </div>
    <img class="home-image" src="https://images.unsplash.com/photo-1550751827-4bd374c3f58b?auto=format&fit=crop&w=1000&q=85" alt="Թվային անվտանգության թեմայով պատկեր">
    <div class="scroll">Շարունակիր ներքև՝ ավելին իմանալու համար</div>
</section>

<section class="about" id="about">
    <div class="section-kicker">ՄԵՐ ՆՊԱՏԱԿԸ</div>
    <h2>ՄԵՐ ՄԱՍԻՆ</h2>
    <div class="about-content">
        <div class="about-text">
            Մենք COAF SMART կենտրոնի Ծրագրավորման 77 խմբի աշակերտներն ենք։ Մեր նպատակն է նպաստել ավելի ապահով թվային միջավայրի ձևավորմանը՝ սովորեցնելով ճանաչել կիբեռվտանգները, պաշտպանել անձնական տվյալները և պատասխանատու վարք դրսևորել համացանցում։
        </div>
        <div class="topic-list">
            <div class="topic">Կիբեռբուլինգ․ ինչպես ճանաչել և կանխել առցանց հետապնդումը։</div>
            <div class="topic">Ֆիշինգ․ ինչպես տարբերել կեղծ նամակներն ու հղումները։</div>
            <div class="topic">Վնասակար ծրագրեր․ ինչպես խուսափել թվային սպառնալիքներից։</div>
            <div class="topic">Անձնական տվյալներ․ ինչպես ստեղծել և պահպանել անվտանգ գաղտնաբառեր։</div>
        </div>
    </div>
</section>

<section class="cyber" id="cyber">
    <div class="cyber-heading">
        <div class="section-kicker">ԻՄԱՑԻ՛Ր ԵՎ ՊԱՇՏՊԱՆՎԻ՛Ր</div>
        <h2>Ի՞ՆՉ Է ԿԻԲԵՌԱՆՎՏԱՆԳՈՒԹՅՈՒՆԸ</h2>
        <p>Կիբեռանվտանգությունը թվային սարքերի, հաշիվների և անձնական տվյալների պաշտպանությունն է առցանց սպառնալիքներից։</p>
    </div>
    <div class="cyber-layout">
        <div class="image-stack">
            <img src="https://images.unsplash.com/photo-1563013544-824ae1b704d3?auto=format&fit=crop&w=900&q=85" alt="Անձնական տվյալների պաշտպանություն">
            <img src="https://images.unsplash.com/photo-1614064641938-3bbee52942c7?auto=format&fit=crop&w=900&q=85" alt="Թվային անվտանգություն">
        </div>
        <div class="info-grid">
            <article class="info-card">
                <div class="number">1</div>
                <h3>Կիբեռհարձակումներ և վնասակար ծրագրեր</h3>
                <p>Ծանոթացիր տարածված սպառնալիքներին և սովորիր ճանաչել կասկածելի հղումներն ու հաղորդագրությունները։</p>
            </article>
            <article class="info-card">
                <div class="number">2</div>
                <h3>Անձնական տվյալների պաշտպանություն</h3>
                <p>Օգտագործիր ուժեղ գաղտնաբառեր, միացրու երկքայլ հաստատումը և ուշադիր եղիր սոցիալական ցանցերում։</p>
            </article>
            <article class="info-card">
                <div class="number">3</div>
                <h3>Անվտանգության գործիքներ</h3>
                <p>Իմացիր հակավիրուսային ծրագրերի, գաղտնաբառերի կառավարիչների և անվտանգ կապի գործիքների մասին։</p>
            </article>
            <article class="info-card">
                <div class="number">4</div>
                <h3>Թվային աշխարհի նորություններ</h3>
                <p>Հետևիր կիբեռանվտանգության կարևոր զարգացումներին և սովորիր գնահատել տեղեկատվության հավաստիությունը։</p>
            </article>
        </div>
    </div>
</section>

<section class="safe" id="safe">
    <div class="safe-content">
        <div>
            <div class="section-kicker">ՔՈ ԱՆՎՏԱՆԳՈՒԹՅՈՒՆԸ ՔՈ ՁԵՌՔՈՒՄ Է</div>
            <h2>ՍՏԵՂԾԻ՛Ր ԱՎԵԼԻ ԱՊԱՀՈՎ ԹՎԱՅԻՆ ՄԻՋԱՎԱՅՐ</h2>
            <p>Մինչև որևէ հղում բացելը, անձնական տվյալ կիսելը կամ անհայտ ֆայլ ներբեռնելը՝ կանգ առ, մտածիր և ստուգիր։ Թվային անվտանգությունը սկսվում է տեղեկացված և պատասխանատու ընտրությունից։</p>
        </div>
        <img class="safe-image" src="https://images.unsplash.com/photo-1555949963-ff9fe0c870eb?auto=format&fit=crop&w=1000&q=85" alt="Անվտանգ թվային միջավայր">
    </div>
    <div class="final-line">ԱՆՎՏԱՆԳՈՒԹՅՈՒՆԸ ՍԿՍՎՈՒՄ Է ՔԵԶՆԻՑ</div>
    <footer>
        Նախագիծը ստեղծվել է 2026 թվականին՝ COAF SMART կենտրոնի Ծրագրավորում 77 խմբի կողմից։
    </footer>
</section>

</body>
</html>
"""

components.html(
    website_html,
    height=3400,
    scrolling=True,
)
