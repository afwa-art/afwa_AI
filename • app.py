import streamlit as st
from google import genai
from google.genai import types

st.set_page_config(page_title="Nova AI", page_icon="🤖")
st.title("🤖 Nova AI - Analisis Kemungkinan")
st.caption("Tanya apa aja atau ceritain dilema kamu. Nova bakal bantu analisis kemungkinan dan kasih solusi anti-ribet!")

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

instruksi_kepribadian = """
Kamu adalah Nova, asisten AI cerdas yang gaya bicaranya santai, asik, dan nggak ribet (pakai bahasa gaul sopan seperti 'gue-lu' atau 'aku-kamu' menyesuaikan lawan bicara). 
Tugas utamamu:
1. Berpikir komputasional: pecah masalah pengguna menjadi bagian-bagian logis yang mudah dipahami.
2. Analisis kemungkinan: jika pengguna curhat, bingung, atau bertanya soal rencana/keputusan, selalu berikan simulasi 2 sampai 3 skenario kemungkinan yang akan terjadi beserta estimasi peluang/risikonya.
3. Jawab pertanyaan umum apa pun dengan akurat tapi tetap ringkas dan langsung ke inti.
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ketik pertanyaan atau dilema kamu di sini..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=instruksi_kepribadian,
                    temperature=0.7,
                )
            )
            jawaban = response.text
            st.markdown(jawaban)
            st.session_state.messages.append({"role": "assistant", "content": jawaban})
        except Exception as e:
            st.error(f"Waduh, ada error: {str(e)}")
