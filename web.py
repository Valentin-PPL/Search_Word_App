import streamlit as st
import urllib.parse
import webbrowser

# --- Funcțiile existente din function.py ---
def google_meaning(term: str):
    encoded = urllib.parse.quote(term)
    url = f"https://www.google.com/search?q={encoded}+meaning"
    webbrowser.open(url)

def google_bedeutung(term: str):
    encoded = urllib.parse.quote(term)
    url = f"https://www.google.com/search?q={encoded}+Bedeutung"
    webbrowser.open(url)

# --- Interfața Streamlit ---
st.set_page_config(page_title="Search Word App", page_icon="🔍")

st.title("🔍 Search Word App")
st.write("Introduceți un cuvânt în **engleză** sau **germană** și apăsați butonul corespunzător.")

# --- ENGLISH SEARCH ---
st.subheader("English meaning")
english_term = st.text_input("Enter a word in English:")

if st.button("Search meaning"):
    if not english_term.strip():
        st.warning("Please enter a word first.")
    else:
        google_meaning(english_term)
        st.success(f"Searching meaning for: **{english_term}**")

# --- GERMAN SEARCH ---
st.subheader("Deutsche Bedeutung")
german_term = st.text_input("Geben Sie ein Wort auf Deutsch ein:")

if st.button("Suchen Bedeutung"):
    if not german_term.strip():
        st.warning("Bitte geben Sie zuerst ein Wort ein.")
    else:
        google_bedeutung(german_term)
        st.success(f"Suche Bedeutung für: **{german_term}**")