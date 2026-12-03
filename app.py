import streamlit as st
from google import genai

st.set_page_config(page_title="Mi IA", page_icon="🤖", layout="centered")

st.title("🤖 MI IA")
st.caption("Asistente inteligente de preguntas tipo test")

st.write("Escribe tu pregunta y las tres opciones. Tu IA te ayudará a identificar la respuesta correcta.")

pregunta = st.text_area("Pregunta", placeholder="Escribe aquí la pregunta...")
op1 = st.text_input("Opción 1")
op2 = st.text_input("Opción 2")
op3 = st.text_input("Opción 3")

if st.button("RESPONDER", type="primary", use_container_width=True):
    if not pregunta.strip() or not op1.strip() or not op2.strip() or not op3.strip():
        st.warning("Completa la pregunta y las tres opciones.")
    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
            client = genai.Client(api_key=api_key)

            contenido = (
                "Resuelve esta pregunta tipo test. Elige la opción correcta "
                "entre las tres y explica brevemente por qué. Si falta información "
                "o no se puede determinar con seguridad, indícalo.\n\n"
                f"Pregunta: {pregunta}\n"
                f"Opción 1: {op1}\n"
                f"Opción 2: {op2}\n"
                f"Opción 3: {op3}"
            )

            with st.spinner("La IA está pensando..."):
                respuesta = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=contenido,
                )

            st.subheader("Respuesta de la IA")
            st.markdown(respuesta.text or "No se recibió una respuesta de texto.")
            client.close()
        except KeyError:
            st.error("Falta configurar GEMINI_API_KEY en los secretos de la aplicación.")
        except Exception as error:
            st.error(f"Ha ocurrido un error: {error}")
