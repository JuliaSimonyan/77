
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
    [Home,Chat, Ai, Login, Register],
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
/* Center the menu as a compact group */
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
.st-emotion-cache-zh2fnc{
width:100% !important;
}
[data-testid="stMainBlockContainer"] {
    padding-top: 1.5rem;
}
</style>
""", unsafe_allow_html=True)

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

pg.run()
