import streamlit as s


with s.container(border=True):
   nav1, nav2, nav3, nav4, = s.columns (
       [1.8, 0.8, 0.9,1])
   with nav1:
       s.button("Be CyberSafe")
   with nav2:
       s.button("Home")
   with nav3:
       s.button("About Us")
s.image ("https://cybersecurityasia.net/wp-content/uploads/2024/10/Cybersecurity-Awareness-Month.png")

