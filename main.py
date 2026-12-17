
import streamlit as st

st.set_page_config(
    page_title="Եղիր կիբեռանվտանգ",
    layout="wide",
    initial_sidebar_state="collapsed"
)

Home = st.Page("home.py", title="Գլխավոր էջ", default=True)
Chat = st.Page("in.py", title="AI օգնական")
Ai = st.Page("bot.py", title="Bot օգնական")
Login = st.Page("login.py", title="Մուտք")
Register = st.Page("register.py", title="Գրանցում")

pg = st.navigation(
    [Home, Chat, Ai, Login, Register],
    position="hidden"
)

st.markdown("""
<style>

/* General page */
.stApp {
    background: #eaf6ff;
}

header[data-testid="stHeader"] {
    display: none;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1.5rem;
}

/* Desktop navigation */
[data-testid="stPageLink"] {
    display: flex;
    justify-content: center;
}

[data-testid="stPageLink"] a {
    width: 100%;
    min-width: max-content;
    min-height: 44px;
    padding: 10px 16px;
    border-radius: 12px;
    white-space: nowrap;
    justify-content: center;
    box-sizing: border-box;
}

[data-testid="stPageLink"] a:hover {
    background: #d9efff;
    border-color: #9bcce9;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(40, 100, 150, 0.13);
}

/* Hide mobile menu on desktop */
.mobile-menu {
    display: none;
}

/* Small screens */
@media screen and (max-width: 768px) {

    /* Hide desktop navigation */
    .desktop-menu {
        display: none !important;
    }

    /* Show mobile navigation */
    .mobile-menu {
        display: block !important;
        position: relative;
        width: 100%;
        z-index: 999;
    }

    /* Menu button */
    .mobile-menu summary {
        list-style: none;
        cursor: pointer;
        width: 46px;
        height: 46px;
        margin-left: auto;
        border-radius: 12px;
        background: #ffffff;
        border: 1px solid #c8e2f3;
        color: #174b70;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 25px;
        font-weight: bold;
        box-shadow: 0 3px 10px rgba(40, 100, 150, 0.10);
    }

    .mobile-menu summary::-webkit-details-marker {
        display: none;
    }

    /* Dropdown menu */
    .mobile-menu .menu-content {
        position: absolute;
        right: 0;
        top: 55px;
        width: 220px;
        background: white;
        border: 1px solid #d5e9f7;
        border-radius: 14px;
        padding: 10px;
        box-shadow: 0 8px 25px rgba(40, 100, 150, 0.15);
        z-index: 1000;
    }

    .mobile-menu .menu-content a {
        display: flex;
        width: 100%;
        padding: 12px;
        margin: 3px 0;
        border-radius: 9px;
        color: #174b70;
        text-decoration: none;
        font-size: 15px;
        box-sizing: border-box;
    }

    .mobile-menu .menu-content a:hover {
        background: #eaf6ff;
    }

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 0.8rem;
    }
}

</style>
""", unsafe_allow_html=True)


# DESKTOP NAVIGATION
st.markdown('<div class="desktop-menu">', unsafe_allow_html=True)

left, home_col, chat_col, ai_col, login_col, register_col, right = st.columns(
    [5, 1.5, 1.5, 1.5, 1.2, 1.5, 5],
    gap="small",
    vertical_alignment="center"
)

with home_col:
    st.page_link(Home, label="Գլխավոր էջ")

with chat_col:
    st.page_link(Chat, label="AI օգնական")

with ai_col:
    st.page_link(Ai, label="Bot օգնական")

with login_col:
    st.page_link(Login, label="Մուտք")

with register_col:
    st.page_link(Register, label="Գրանցում")

st.markdown('</div>', unsafe_allow_html=True)


# MOBILE NAVIGATION
st.markdown("""
<div class="mobile-menu">
    <details>
        <summary>☰</summary>
        <div class="menu-content">
            <a href="?page=home">Գլխավոր էջ</a>
            <a href="?page=chat">AI օգնական</a>
            <a href="?page=bot">Bot օգնական</a>
            <a href="?page=login">Մուտք</a>
            <a href="?page=register">Գրանցում</a>
        </div>
    </details>
</div>
""", unsafe_allow_html=True)


pg.run()
