

import streamlit as st


# ---------------- CSS ----------------
st.markdown("""
<style>

.st-emotion-cache-r6kf2v {
max-width:1050px !important;}
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&display=swap');

* {
    box-sizing: border-box;
}

.stApp {
    background:
        radial-gradient(ellipse at 50% 0%, #10251a 0%, transparent 50%),
        #070d09;
    color: #f1fff5;
    font-family: 'Montserrat', sans-serif;
}

html {
    scroll-behavior: smooth;
}


header[data-testid="stHeader"] {
    background: transparent;
}

/* GENERAL TEXT */
h1, h2, h3, p, span {
    font-family: 'Montserrat', sans-serif;
}

/* NAVIGATION */
.top-menu {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    padding: 18px;
    background: rgba(11, 20, 14, 0.95);
    border: 1px solid rgba(46, 204, 113, 0.15);
    border-radius: 14px;
    margin-bottom: 25px;
}

.top-menu a {
    color: #c5e8d0 !important;
    text-decoration: none !important;
    padding: 11px 18px;
    border-radius: 9px;
    font-size: 13px;
    font-weight: 600;
    transition: 0.3s;
}

.top-menu a:hover {
    color: #07100a !important;
    background: #2ecc71;
    box-shadow: 0 0 15px #2ecc71;
}

/* HEADER */
.site-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 20px;
    padding: 25px 10px;
    border-bottom: 1px solid rgba(46, 204, 113, 0.2);
}

.logo {
    color: #2ecc71;
    font-size: 23px;
    font-weight: 800;
    letter-spacing: 1px;
}

.logo-icon {
    font-size: 32px;
    margin-right: 10px;
    filter: drop-shadow(0 0 8px #2ecc71);
}

.nav-label {
    color: #a8cbb4;
    font-size: 13px;
}


.badge {
    display: inline-block;
    padding: 9px 16px;
    color: #2ecc71;
    background: rgba(46, 204, 113, 0.1);
    border: 1px solid rgba(46, 204, 113, 0.3);
    border-radius: 30px;
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 25px;
    letter-spacing: 1px;
}

.dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    background: #2ecc71;
    border-radius: 50%;
    margin-right: 8px;
    box-shadow: 0 0 10px #2ecc71;
}

.hero h1 {
    color: #f1fff5;
    font-size: clamp(36px, 5vw, 62px);
    line-height: 1.25;
    font-weight: 800;
    margin-bottom: 25px;
}

.hero h1 span {
    color: #2ecc71;
    text-shadow: 0 0 20px rgba(46, 204, 113, 0.5);
}


.hero-description {
    color: #a8b8ad;
    font-size: 15px;
    line-height: 1.9;
    max-width: 600px;
    margin-bottom: 20px;
}

.hero-note {
    color: #2ecc71;
    font-size: 13px;
    margin-bottom: 28px;
}

/* TELEGRAM BUTTON */
.bot-button {
    display: inline-block;
    padding: 15px 27px;
    background: #2ecc71;
    color: #061008 !important;
    border-radius: 12px;
    font-size: 14px;
    font-weight: 800;
    text-decoration: none !important;
    transition: 0.3s;
}

.bot-button:hover {
    background: #65ff9b;
    transform: translateY(-4px);
    box-shadow: 0 0 25px rgba(46, 204, 113, 0.5);
}

/* SHIELD */
.visual {
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    min-width: 300px;
    min-height: 350px;
}

.halo {
    position: absolute;
    width: 290px;
    height: 290px;
    border: 1px solid rgba(46, 204, 113, 0.3);
    border-radius: 50%;
    box-shadow: 0 0 60px rgba(46, 204, 113, 0.1);
}

.shield-svg {
    width: 230px;
    position: relative;
    z-index: 2;
    filter: drop-shadow(0 0 25px rgba(46, 204, 113, 0.4));
}

.floating-icon {
    position: absolute;
    font-size: 28px;
    background: #10251a;
    padding: 14px;
    border: 1px solid #2ecc71;
    border-radius: 15px;
    box-shadow: 0 0 20px rgba(46, 204, 113, 0.2);
}

.lock {
    top: 20px;
    right: 5px;
}

.key {
    bottom: 20px;
    left: 5px;
}

/* SECTIONS */
.section {
    padding-top: 80px;
    padding-bottom: 35px;
    scroll-margin-top: 25px;
}

.section-head {
    text-align: center;
    max-width: 1050px;
    margin: 0 auto 45px;
}

.kicker {
    color: #2ecc71;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
}

.section-head h2 {
    color: #f1fff5;
    font-size: 30px;
    font-weight: 800;
    margin: 15px 0;
}

.section-head p {
    color: #9aafa0;
    font-size: 14px;
    line-height: 1.8;
}

/* ABOUT */
.about-box {
    display: grid;
    grid-template-columns: 1.3fr 1fr;
    gap: 30px;
    padding: 35px;
    background: #101b14;
    border: 1px solid #1c4c2d;
    border-radius: 20px;
    box-shadow: 0 0 30px rgba(46, 204, 113, 0.05);
}

.about-copy h3 {
    color: #2ecc71;
    margin-bottom: 15px;
}

.about-copy p {
    color: #b2c6b8;
    font-size: 14px;
    line-height: 2;
}

.about-aside {
    display: flex;
    flex-direction: column;
    gap: 15px;
}

.mini-line {
    padding: 17px;
    background: #14251a;
    border: 1px solid rgba(46, 204, 113, 0.12);
    border-radius: 12px;
    color: #d9ffe4;
    font-size: 13px;
}

.mini-icon {
    color: #2ecc71;
    margin-right: 10px;
}

/* FEATURES */
.features {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 22px;
}

.feature {
    padding: 30px;
    background: #101b14;
    border: 1px solid #1b4229;
    border-radius: 18px;
    transition: 0.3s;
}
.hero {
    display: grid;
    grid-template-columns: 1.1fr 0.9fr;
    align-items: center;
    gap: 45px;
    padding: 65px 10px;
    border-bottom: 1px solid rgba(46, 204, 113, 0.12);
}

.hero-content {
    min-width: 0;
    display: flex;
    flex-direction: column;
    align-items: flex-start;
}

.hero-note {
    width: 100%;
    max-width: 460px;
    height: 340px;
    margin: 0 auto;
    display: flex;
    justify-content: center;
    align-items: center;
    overflow: hidden;
    border-radius: 24px;
    border: 1px solid rgba(46, 204, 113, 0.3);
    background: #10251a;
    box-shadow: 0 15px 45px rgba(46, 204, 113, 0.12);
}

.hero-note img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    object-position: center;
    border-radius: 24px;
}
.st-emotion-cache-pkbazv {
color: white;}

.feature:hover {
    transform: translateY(-7px);
    border-color: #2ecc71;
    box-shadow: 0 10px 35px rgba(46, 204, 113, 0.12);
}
.feature-icon img {
width: 100%;}
.feature-icon {
width: 350px;
    font-size: 35px;
    margin-bottom: 15px;
}

.feature h3 {
    color: #2ecc71;
    font-size: 17px;
    margin-bottom: 12px;
}

.feature p {
    color: #a8b8ad;
    font-size: 13px;
    line-height: 1.8;
}

/* QUOTE */
.quote {
    padding: 55px 30px;
    text-align: center;
    background: linear-gradient(135deg, #10251a, #07110b);
    border: 1px solid #1d6036;
    border-radius: 22px;
}

.quote-mark {
    font-size: 65px;
    color: #2ecc71;
    line-height: 1;
}

.quote h2 {
    color: #f1fff5;
    font-size: 25px;
    line-height: 1.6;
    margin-bottom: 20px;
}

.quote p {
    color: #9aafa0;
    font-size: 14px;
}

/* FOOTER */
.footer {
    margin-top: 75px;
    padding: 35px 10px;
    background: #050a07;
    border-top: 1px solid #1c4c2d;
    text-align: center;
}

.footer strong {
    color: #2ecc71;
    font-size: 16px;
}

.footer p {
    color: #82988a;
    font-size: 12px;
    margin-top: 10px;
}

/* MOBILE */
@media (max-width: 768px) {
    .hero {
        flex-direction: column;
        text-align: center;
        padding: 55px 10px;
    }

    .visual {
        width: 100%;
    }

    .features {
        grid-template-columns: 1fr;
    }

    .about-box {
        grid-template-columns: 1fr;
        padding: 22px;
    }

    .section-head h2 {
        font-size: 24px;
    }

    .site-header {
        justify-content: center;
        text-align: center;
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
""")


# ---------------- HERO ----------------
st.html("""
<section class="hero">

    <!-- LEFT SIDE: TEXT -->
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
            Ծանոթացի՛ր Telegram բոտի հետ,
            որը կօգնի ստեղծել ուժեղ և դժվար գուշակվող
            գաղտնաբառեր։ Քո առցանց անվտանգության
            առաջին քայլը սկսվում է այստեղ։
        </p>

        <a href="https://t.me/aipassword_bot"
           target="_blank"
           class="bot-button">
            ✈ Բացել Telegram բոտը
        </a>

    </div>

    <!-- RIGHT SIDE: IMAGE -->
    <div class="hero-note">
        <img src="https://i.pinimg.com/736x/b9/0a/b2/b90ab2bda22c4cbf26735030bcba1ee7.jpg">
    </div>

</section>
      
    </div>

            <path d="M110 10 197 43v61c0 57-36 101-87 130-51-29-87-73-87-130V43l87-33Z"
                fill="#0D2B20"
                stroke="url(#shieldGrad)"
                stroke-width="3"/>

            <path d="M110 28 181 55v49c0 46-28 82-71 108-43-26-71-62-71-108V55l71-27Z"
                fill="url(#shieldGrad)"
                fill-opacity=".10"
                stroke="#79FFC0"
                stroke-opacity=".45"/>

            <path d="m76 124 23 23 47-51"
                stroke="#9CFFD0"
                stroke-width="10"
                stroke-linecap="round"
                stroke-linejoin="round"/>

            <circle cx="110" cy="125" r="65"
                stroke="#79FFC0"
                stroke-opacity=".15"
                stroke-width="1.5"/>

        </svg>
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
            Պարզ ներկայացում այն մասին, թե ինչու է ստեղծվել
            բոտը և ինչով կարող է օգտակար լինել։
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
st.html("""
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
            <div class="feature-icon"> <img src="https://v1.padlet.pics/3/image.webp?t=c_limit%2Cdpr_1%2Ch_768%2Cw_1376&url=https%3A%2F%2Fu1.padletusercontent.com%2Fuploads%2Fpadlet-uploads-usc1%2F6801601751%2F09f60c368a3b7e9105bdb53fe27aaf14%2Fimage.png%3Fexpiry_token%3D5WaHZRdGG3LkUVQGy3SZ-zdRtq89aJeottSBaF_Hii8dmxJqYDvE2-MDbblcM-ZrVekXW99RReKkJFIoMoKio9ItVdh0QWdzcSp9YgUxAAJMICPHDnjBfre5BAmKkXgTfAhK4l2AExx3QJgd3tdZ56w8LTltnVBAuWZzVFhGtXVzO5L1LptatxpkhebqggWEXbPxQZQ9WvsIc4nYMx4Zbw%3D%3D"></div>
            <h3>Ուժեղ գաղտնաբառեր</h3>
            <p>
                Ստեղծիր բարդ համադրություններ,
                որոնք դժվար է գուշակել։
            </p>
        </div>

        <div class="feature">
            <div class="feature-icon"> <img src="https://v1.padlet.pics/3/image.webp?t=c_limit%2Cdpr_1%2Ch_768%2Cw_1408&url=https%3A%2F%2Fu1.padletusercontent.com%2Fuploads%2Fpadlet-uploads-usc1%2F6801601751%2F7f87bfcdb231dae5f5d82469383dce06%2Fimage.png%3Fexpiry_token%3D5WaHZRdGG3LkUVQGy3SZ-zdRtq89aJeottSBaF_Hii8dmxJqYDvE2-MDbblcM-ZrVekXW99RReKkJFIoMoKio9ItVdh0QWdzcSp9YgUxAALacpMjlJ4UAjkSKsB3Othrg2xlGVOhHAgSGPa7ndWJKw_j1QOq6woiEXB7myvjby1duMAM5LdYfw77zs00NN1cXVFR8u-D0movendS0FkznQ%3D%3D"></div>
            <h3>Անհատական ընտրություն</h3>
            <p>
                Ընտրիր գաղտնաբառի երկարությունն
                ու նախընտրած նշանները։
            </p>
        </div>

        <div class="feature">
            <div class="feature-icon"> <img src="https://v1.padlet.pics/3/image.webp?t=c_limit%2Cdpr_1%2Ch_768%2Cw_1408&url=https%3A%2F%2Fu1.padletusercontent.com%2Fuploads%2Fpadlet-uploads-usc1%2F6801601751%2F1e4ceae7885a015ac7e27bcc1fc869de%2Fimage.png%3Fexpiry_token%3D5WaHZRdGG3LkUVQGy3SZ-zdRtq89aJeottSBaF_Hii8dmxJqYDvE2-MDbblcM-ZrVekXW99RReKkJFIoMoKio9ItVdh0QWdzcSp9YgUxAAI75k7Bv_5HspVPmFMQL3hrgVFAzKouEup0RSQCiWrEUDeZelew_Dg0cQddVZ0Wf6Y4RbOJ1XkM170r7sSWYnyX9Aoke32tuVlG6G8ULnhdVg%3D%3D"></div>
            <h3>Տարբեր նշաններ</h3>
            <p>
                Համադրիր մեծատառեր, փոքրատառեր,
                թվեր և հատուկ նշաններ։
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
            Մի՛ օգտագործիր նույն գաղտնաբառը
            տարբեր հաշիվների համար։
        </p>

    </div>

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

    