
import sqlite3
import hashlib
import secrets
import hmac
from auth import authenticate_user

# Inside your existing login page,
# after the login form has been submitted:

if submitted:

    if not email.strip() or not password:

        st.error("Լրացրեք բոլոր դաշտերը։")

    else:

        user = authenticate_user(
            email,
            password
        )

        if user:

            st.session_state["logged_in"] = True
            st.session_state["user"] = user

            st.success("Դուք հաջողությամբ մուտք եք գործել։")

            st.switch_page("main.py")

        else:

            st.error(
                "Էլ․ փոստը կամ գաղտնաբառը սխալ է։"
            )
