import streamlit as st
import requests
import json
from typing import List, Dict, Any

# Configure page
st.set_page_config(
    page_title="Ollama Chat Interface",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_model" not in st.session_state:
    st.session_state.selected_model = ""

# Ollama API configuration
OLLAMA_URL = "http://localhost:11434"

def get_available_models() -> List[str]:
    """Get list of available Ollama models"""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags")
        if response.status_code == 200:
            models = response.json()
            return [model["name"] for model in models.get("models", [])]
        else:
            return ["llama3", "gemma2", "phi3", "mistral"]  # Default models
    except requests.exceptions.RequestException:
        st.error("⚠️ Nepavyko prisijungti prie Ollama. Įsitikinkite, kad Ollama veikia.")
        return ["llama3", "gemma2", "phi3", "mistral"]  # Default models

def send_message_to_ollama(model: str, message: str) -> str:
    """Send message to Ollama and get response"""
    try:
        payload = {
            "model": model,
            "prompt": message,
            "stream": False
        }
        
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json=payload,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("response", "Atsakymas negautas.")
        else:
            return f"Klaida: {response.status_code} - {response.text}"
            
    except requests.exceptions.Timeout:
        return "Klaida: Užklausa baigėsi per ilgai (timeout)."
    except requests.exceptions.RequestException as e:
        return f"Klaida siunčiant užklausą: {str(e)}"

def chat_with_ollama(model: str, messages: List[Dict[str, str]]) -> str:
    """Send chat messages to Ollama using chat endpoint"""
    try:
        # Convert messages to Ollama format
        ollama_messages = []
        for msg in messages:
            ollama_messages.append({
                "role": msg["role"],
                "content": msg["content"]
            })
        
        payload = {
            "model": model,
            "messages": ollama_messages,
            "stream": False
        }
        
        response = requests.post(
            f"{OLLAMA_URL}/api/chat",
            json=payload,
            timeout=60
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("message", {}).get("content", "Atsakymas negautas.")
        else:
            return f"Klaida: {response.status_code} - {response.text}"
            
    except requests.exceptions.Timeout:
        return "Klaida: Užklausa baigėsi per ilgai (timeout)."
    except requests.exceptions.RequestException as e:
        return f"Klaida siunčiant užklausą: {str(e)}"

# Main UI
st.title("🤖 Ollama Chat Interface")
st.markdown("Paprasta sąsaja bendravimui su Ollama dirbtinio intelekto modeliais")

# Sidebar for model selection
with st.sidebar:
    st.header("⚙️ Nustatymai")
    
    # Get available models
    available_models = get_available_models()
    
    # Model selection
    selected_model = st.selectbox(
        "Pasirinkite modelį:",
        available_models,
        index=0 if available_models else 0,
        help="Pasirinkite Ollama modelį, kurį norite naudoti"
    )
    
    st.session_state.selected_model = selected_model
    
    st.markdown("---")
    
    # Model info
    st.markdown("### ℹ️ Informacija")
    st.write(f"**Pasirinktas modelis:** {selected_model}")
    st.write(f"**Ollama URL:** {OLLAMA_URL}")
    
    # Clear conversation button
    if st.button("🗑️ Išvalyti pokalbį", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Main chat area
col1, col2 = st.columns([1, 3])

with col1:
    st.markdown("### 💭 Pokalbio istorija")
    if st.session_state.messages:
        for i, msg in enumerate(st.session_state.messages):
            role_icon = "👤" if msg["role"] == "user" else "🤖"
            with st.expander(f"{role_icon} {msg['role'].capitalize()} #{i+1}"):
                st.write(msg["content"])
    else:
        st.info("Pokalbio istorija tuščia")

with col2:
    st.markdown("### 💬 Bendravimas")
    
    # Chat mode selection
    chat_mode = st.radio(
        "Pasirinkite bendravimo režimą:",
        ["Vienkartinis klausimas", "Pokalbio režimas"],
        horizontal=True
    )
    
    # Input form
    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_area(
            "Jūsų klausimas:",
            placeholder="Įveskite klausimą čia...",
            height=100,
            help="Įveskite klausimą arba komandą AI modeliui"
        )
        
        col_submit, col_info = st.columns([1, 2])
        with col_submit:
            submit_button = st.form_submit_button("📤 Siųsti", use_container_width=True)
        with col_info:
            if selected_model:
                st.info(f"Naudojamas modelis: {selected_model}")
            else:
                st.warning("Pasirinkite modelį!")
    
    # Process input
    if submit_button and user_input.strip() and selected_model:
        # Add user message to history if in chat mode
        if chat_mode == "Pokalbio režimas":
            st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Show user input
        st.markdown("#### 👤 Jūsų klausimas:")
        st.write(user_input)
        
        # Get AI response
        with st.spinner("🤔 AI galvoja..."):
            if chat_mode == "Pokalbio režimas" and st.session_state.messages:
                # Use chat endpoint with conversation history
                ai_response = chat_with_ollama(selected_model, st.session_state.messages)
            else:
                # Use simple generate endpoint
                ai_response = send_message_to_ollama(selected_model, user_input)
        
        # Display AI response
        st.markdown("#### 🤖 AI atsakymas:")
        st.write(ai_response)
        
        # Add AI response to history if in chat mode
        if chat_mode == "Pokalbio režimas":
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
    
    elif submit_button and not user_input.strip():
        st.warning("⚠️ Prašome įvesti klausimą!")
    elif submit_button and not selected_model:
        st.warning("⚠️ Prašome pasirinkti modelį!")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray; font-size: 0.8em;'>
    <p>🚀 Sukurta su Streamlit ir Ollama | 
    <a href='https://ollama.ai' target='_blank'>Ollama</a> | 
    <a href='https://streamlit.io' target='_blank'>Streamlit</a></p>
    </div>
    """,
    unsafe_allow_html=True
)