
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

.stApp {
    background: #eaf6ff;
}

header[data-testid="stHeader"] {
    display: none;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1.5rem;
}

/* DESKTOP NAVIGATION */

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

/* MOBILE NAVIGATION - HIDDEN ON DESKTOP */

.st-key-mobile_nav {
    display: none;
}

/* MOBILE RESPONSIVE */

@media screen and (max-width: 768px) {

    /* Hide desktop navigation completely */
    .st-key-desktop_nav {
        display: none !important;
    }

    /* Show mobile navigation */
    .st-key-mobile_nav {
        display: flex !important;
        justify-content: flex-end;
        width: 100%;
    }

    /* Mobile menu button */
    .st-key-mobile_nav button {
        border-radius: 12px;
        background: white;
        color: #174b70;
        border: 1px solid #c8e2f3;
        min-height: 46px;
        font-size: 22px;
    }

    /* Dropdown width */
    .st-key-mobile_nav [data-testid="stPopover"] {
        width: auto;
    }

    .st-key-mobile_nav [data-testid="stPopoverBody"] {
        min-width: 210px;
        background: white;
        border-radius: 14px;
    }

    .st-key-mobile_nav [data-testid="stPageLink"] {
        width: 100%;
    }

    .st-key-mobile_nav [data-testid="stPageLink"] a {
        justify-content: flex-start;
        padding: 12px;
    }

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 0.8rem;
    }
}

</style>
""", unsafe_allow_html=True)


# =================================
# DESKTOP NAVIGATION
# =================================

with st.container(key="desktop_nav"):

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


# =================================
# MOBILE NAVIGATION
# =================================

with st.container(key="mobile_nav"):

    with st.popover("☰", use_container_width=False):

        st.page_link(Home, label="Գլխավոր էջ")
        st.page_link(Chat, label="AI օգնական")
        st.page_link(Ai, label="Bot օգնական")
        st.page_link(Login, label="Մուտք")
        st.page_link(Register, label="Գրանցում")


# RUN APPLICATION
pg.run()
