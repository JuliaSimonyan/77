
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Սովորիր անսահման",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Define pages
Home = st.Page("home.py", title="Գլխավոր էջ", default=True)
Chat = st.Page("in.py", title="AI օգնական")
Ai = st.Page("bot.py", title="Bot օգնական")
Login = st.Page("login.py", title="Մուտք")
Register = st.Page("register.py", title="Գրանցում")

pages = [Home, Chat, Ai, Login, Register]

# Navigation
pg = st.navigation(pages, position="hidden")

# Custom styling
st.markdown("""
<style>

.stApp {
    background-color: #eaf6ff;
}

header[data-testid="stHeader"] {
    display: none;
}

[data-testid="stMainBlockContainer"] {
    padding-top: 1rem;
}

/* Desktop menu */

.desktop-menu {
    display: block;
}

[data-testid="stPageLink"] a {
    border-radius: 12px;
    transition: all 0.2s ease;
}

[data-testid="stPageLink"] a:hover {
    background-color: #d9efff;
    border-color: #9bcce9;
    transform: translateY(-2px);
}

/* Mobile menu */

.mobile-menu {
    display: none;
}

@media screen and (max-width: 768px) {

    .desktop-menu {
        display: none !important;
    }

    .mobile-menu {
        display: block !important;
    }

    [data-testid="stMainBlockContainer"] {
        padding: 0.8rem 1rem !important;
    }

}

</style>
""", unsafe_allow_html=True)


# Responsive navigation

desktop, mobile = st.columns([8, 1])

with desktop:

    st.markdown('<div class="desktop-menu">', unsafe_allow_html=True)

    columns = st.columns([1.5, 1.5, 1.5, 1, 1.5])

    with columns[0]:
        st.page_link(Home, label="Գլխավոր էջ", use_container_width=True)

    with columns[1]:
        st.page_link(Chat, label="AI օգնական", use_container_width=True)

    with columns[2]:
        st.page_link(Ai, label="Bot օգնական", use_container_width=True)

    with columns[3]:
        st.page_link(Login, label="Մուտք", use_container_width=True)

    with columns[4]:
        st.page_link(Register, label="Գրանցում", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)


with mobile:

    st.markdown('<div class="mobile-menu">', unsafe_allow_html=True)

    with st.popover("☰", use_container_width=True):

        st.page_link(Home, label="Գլխավոր էջ", use_container_width=True)
        st.page_link(Chat, label="AI օգնական", use_container_width=True)
        st.page_link(Ai, label="Bot օգնական", use_container_width=True)
        st.page_link(Login, label="Մուտք", use_container_width=True)
        st.page_link(Register, label="Գրանցում", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)


# Run selected page
pg.run()
