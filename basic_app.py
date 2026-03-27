import streamlit as st
import requests

st.title("My Basic Streamlit App")
st.write("Welcome to your starter template!")

# A simple user input field
name = st.text_input("What is your name?")
if name:
    st.write(f"Hello, {name}!")

# Example using the requests library
if st.button("Test Connection to GitHub"):
    with st.spinner("Connecting..."):
        try:
            response = requests.get("https://api.github.com")
            if response.status_code == 200:
                st.success("Successfully connected to GitHub API!")
            else:
                st.error(f"Failed to connect. Status code: {response.status_code}")
        except Exception as e:
            st.error(f"Error: {e}")
