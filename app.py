""" 
Al desplegar tu proyecto en Streamlit Cloud la plataforma te entregará una URL pública (tipo tu-app.streamlit.app) desde donde
cualquier persona podrá usarla.
Sin embargo, hay una diferencia importante en cuanto a los modos: en Streamlit Cloud solo funcionará el Modo Nube (Groq/OpenRouter), 
ya que el servidor remoto de Streamlit no tiene acceso a tu computadora ni a tu Ollama local (localhost:11434). 
Por eso es clave configurar tus Secrets en la nube para que siempre entre en el if "API_KEY" in st.secrets:

 """


import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Asistente IA - Diplomado", page_icon="🚀")
st.title("Asistente IA: Local (Ollama) y Nube")

# 1. Detectar si existe una API Key en st.secrets (Nube con Groq) o usar Ollama (Local)
if "API_KEY" in st.secrets:
    # Modo Nube (Streamlit Cloud)
    client = OpenAI(
        api_key=st.secrets["API_KEY"],
        base_url=st.secrets.get("BASE_URL", "https://api.groq.com/openai/v1")
    )
    modelo = st.secrets.get("MODELO", "openai/gpt-oss-120b")
    st.sidebar.success(f"  Modo Nube activo con modelo: ({modelo})")
else:
    # Modo Local (Ollama)
    client = OpenAI(
        api_key="ollama", # Ollama no requiere clave real, pero el SDK pide un string
        base_url="http://localhost:11434/v1"
    )
    modelo = "qwen2.5:3b"
    st.sidebar.info(f"  Modo Local activo ({modelo})")

# 2. Interfaz de chat estándar
prompt = st.text_input("Escribe tu consulta (sobre Informatica e IA) para el modelo:")

if prompt:
    with st.spinner("Generando respuesta..."):
        response = client.chat.completions.create(
            model=modelo,
            messages=[
                {
                    "role": "system", 
                    "content": "Eres un experto en inteligencia artificial. Responde de forma clara y precisa."
                },
                {
                    "role": "user", 
                    "content": prompt
                }
            ],
            temperature=0.3
        )
        
        #st.sidebar.success(f"  Modelo usado para respuesta: ({response.model})")

        # 1. RESPUESTA 
        st.write(response.choices[0].message.content)

        # 2. Mostrar el modelo real que respondió (útil para openrouter/free)
        #st.caption(f"Modelo utilizado en esta respuesta: **{response.model}**")
        #st.caption(f"Modelo utilizado en esta respuesta: :blue-background[**{response.model}**]")
        st.markdown(f"**Modelo utilizado en esta respuesta:** :blue-background[**{response.model}**]")


