import streamlit as st

# Read your HTML file
with open("joel-lms (2).html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Streamlit App
st.set_page_config(
    page_title="Rise AI Lab — Joel Grimaldo",
    page_icon="⬛",
    layout="wide"
)

st.title("Joel Grimaldo — Rise AI Lab")
st.markdown("### AI Web Solutions for Local Business")

# Display the full HTML dashboard
st.components.v1.html(
    html_content,
    height=1200,      # Adjust this height as needed
    scrolling=True
)
