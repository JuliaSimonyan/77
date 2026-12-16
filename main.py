
import streamlit as st

st.set_page_config(
    page_title="Սովորիր անսահման",
    page_icon="🎓",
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

/* Desktop navigation */

.st-key-desktop_navigation {
    display: block;
}

.st-key-desktop_navigation [data-testid="stPageLink"] {
    display: flex;
    justify-content: center;
}

.st-key-desktop_navigation [data-testid="stPageLink"] a {
    width: 100%;
    min-width: max-content;
    min-height: 44px;
    padding: 10px 16px;
    border-radius: 12px;
    white-space: nowrap;
    justify-content: center;
    box-sizing: border-box;
    transition: all .2s ease;
}

.st-key-desktop_navigation [data-testid="stPageLink"] a:hover {
    background: #d9efff;
    border-color: #9bcce9;
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(40, 100, 150, 0.13);
}

/* Mobile navigation */

.st-key-mobile_navigation {
    display: none;
}

@media screen and (max-width: 768px) {

    .st-key-desktop_navigation {
        display: none !important;
    }

    .st-key-mobile_navigation {
        display: flex !important;
        justify-content: flex-end;
        margin-bottom: 15px;
    }

    .st-key-mobile_navigation [data-testid="stPopover"] {
        margin-left: auto;
    }

    .st-key-mobile_navigation button {
        border-radius: 10px;
        background: #ffffff;
        border: 1px solid #c6e1f3;
        color: #123c5a;
        font-size: 25px;
        min-height: 45px;
        min-width: 48px;
    }

    .st-key-mobile_navigation [data-testid="stPopoverBody"] {
        background: white;
        border-radius: 14px;
        padding: 12px;
    }

    .st-key-mobile_navigation [data-testid="stPageLink"] {
        width: 100%;
    }

    .st-key-mobile_navigation [data-testid="stPageLink"] a {
        width: 100%;
        padding: 12px;
        border-radius: 9px;
        justify-content: flex-start;
    }

    [data-testid="stMainBlockContainer"] {
        padding: 1rem 1rem !important;
    }
}
</style>
""", unsafe_allow_html=True)


# Desktop navigation

with st.container(key="desktop_navigation"):

    st.write("")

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


# Mobile hamburger navigation

with st.container(key="mobile_navigation"):

    with st.popover("☰", help="Բացել ընտրացանկը"):

        st.page_link(Home, label="Գլխավոր էջ")
        st.page_link(Chat, label="AI օգնական")
        st.page_link(Ai, label="Bot օգնական")
        st.page_link(Login, label="Մուտք")
        st.page_link(Register, label="Գրանցում")


pg.run()
