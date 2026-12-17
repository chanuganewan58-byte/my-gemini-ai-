import streamlit as st
from google import genai

# 1. API Key එක සම්බන්ධ කිරීම
client = genai.Client(api_key="client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
")

st.title("මගේ Gemini AI වෙබ් අඩවිය")

# 2. පරිශීලකයාගෙන් ප්‍රශ්නය ලබා ගැනීම
user_input = st.text_input("ඔබේ ප්‍රශ්නය මෙතැන ටයිප් කරන්න:")

if st.button("පිළිතුර ලබාගන්න"):
    if user_input:
        with st.spinner("සිතමින් සිටී..."):
            # 3. Gemini Model එකෙන් පිළිතුර ලබා ගැනීම (නොමිලේ භාවිතා කළ හැකි Flash model එක)
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=user_input,
            )
            st.write(response.text)
    else:
        st.warning("කරුණාකර යමක් ටයිප් කරන්න.")

import streamlit as st
from google import genai

# API Key එක ආරක්ෂිතව ලබා ගැනීම
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("මගේ Gemini AI වෙබ් අඩවිය")

user_input = st.text_input("ඔබේ ප්‍රශ්නය මෙතැන ටයිප් කරන්න:")

if st.button("පිළිතුර ලබාගන්න"):
    if user_input:
        with st.spinner("සිතමින් සිටී..."):
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=user_input,
            )
            st.write(response.text)
    else:
        st.warning("කරුණාකර යමක් ටයිප් කරන්න.")


