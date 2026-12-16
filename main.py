
import streamlit as st
import ast
from pathlib import Path

st.set_page_config(
    page_title="Եղիր կիբեռանվտանգ",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# --------------------------------
# CHECK PAGE FILES FOR SYNTAX ERRORS
# --------------------------------

page_files = [
    "home.py",
    "in.py",
    "bot.py",
    "login.py",
    "register.py"
]

base_dir = Path(__file__).parent

for filename in page_files:
    file_path = base_dir / filename

    if not file_path.exists():
        st.error(f"Ֆայլը չի գտնվել՝ {filename}")
        st.stop()

    try:
        source = file_path.read_text(encoding="utf-8")
        ast.parse(source, filename=filename)

    except SyntaxError as error:
        st.error(f"Python-ի շարահյուսական սխալ՝ {filename}")
        st.code(
            f"Տող՝ {error.lineno}\n"
            f"Սյունակ՝ {error.offset}\n"
            f"Սխալ՝ {error.msg}\n"
            f"Կոդ՝ {error.text or ''}"
        )
        st.stop()


# --------------------------------
# PAGES
# --------------------------------

home = st.Page("home.py", title="Գլխավոր էջ", default=True)
ai = st.Page("in.py", title="AI օգնական")
bot = st.Page("bot.py", title="Bot օգնական")
login = st.Page("login.py", title="Մուտք")
register = st.Page("register.py", title="Գրանցում")

pg = st.navigation(
    [home, ai, bot, login, register],
    position="hidden"
)


# --------------------------------
# RESPONSIVE NAVBAR CSS
# --------------------------------

st.markdown("""
<style>

/* Hide mobile menu on desktop */
.st-key-mobile_navigation {
    display: none !important;
}

/* Desktop navigation */
.st-key-desktop_navigation {
    display: block !important;
}

/* Mobile navigation */
@media screen and (max-width: 768px) {

    .st-key-desktop_navigation {
        display: none !important;
    }

    .st-key-mobile_navigation {
        display: block !important;
        width: 100%;
    }

}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# DESKTOP NAVBAR
# --------------------------------

with st.container(key="desktop_navigation"):

    col1, col2, col3, col4, col5 = st.columns(
        [1.3, 1.3, 1.3, 1, 1.3],
        gap="small"
    )

    with col1:
        st.page_link(home, label="Գլխավոր էջ")

    with col2:
        st.page_link(ai, label="AI օգնական")

    with col3:
        st.page_link(bot, label="Bot օգնական")

    with col4:
        st.page_link(login, label="Մուտք")

    with col5:
        st.page_link(register, label="Գրանցում")


# --------------------------------
# MOBILE NAVBAR
# --------------------------------

with st.container(key="mobile_navigation"):

    with st.popover("☰", use_container_width=False):

        st.page_link(home, label="Գլխավոր էջ")
        st.page_link(ai, label="AI օգնական")
        st.page_link(bot, label="Bot օգնական")
        st.page_link(login, label="Մուտք")
        st.page_link(register, label="Գրանցում")


# --------------------------------
# RUN SELECTED PAGE
# --------------------------------

pg.run()
