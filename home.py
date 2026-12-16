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
