#!/usr/bin/env python3
"""
Ollama patikrinimo skriptas
Patikrina ar Ollama veikia ir rodo prieinamus modelius
"""

import requests
import json
import sys

OLLAMA_URL = "http://localhost:11434"

def check_ollama_status():
    """Patikrina ar Ollama servisas veikia"""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/version", timeout=5)
        if response.status_code == 200:
            version_info = response.json()
            print("✅ Ollama veikia!")
            print(f"   Versija: {version_info.get('version', 'Nežinoma')}")
            return True
        else:
            print(f"❌ Ollama nepasiekiamas (status: {response.status_code})")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Nepavyko prisijungti prie Ollama: {e}")
        print("   Patikrinkite ar Ollama servisas paleistas: 'ollama serve'")
        return False

def get_available_models():
    """Gauna prieinamų modelių sąrašą"""
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=10)
        if response.status_code == 200:
            models_data = response.json()
            models = models_data.get("models", [])
            
            if models:
                print(f"\n📋 Rasti {len(models)} modeliai:")
                for i, model in enumerate(models, 1):
                    name = model.get("name", "Nežinomas")
                    size = model.get("size", 0)
                    size_gb = size / (1024**3) if size > 0 else 0
                    modified = model.get("modified", "")
                    
                    print(f"   {i}. {name}")
                    if size_gb > 0:
                        print(f"      Dydis: {size_gb:.1f} GB")
                    if modified:
                        print(f"      Atnaujintas: {modified}")
                    print()
            else:
                print("\n📭 Nerasta jokių modelių")
                print("   Instaliuokite modelį: 'ollama pull llama3'")
            
            return models
        else:
            print(f"❌ Nepavyko gauti modelių sąrašo (status: {response.status_code})")
            return []
    except requests.exceptions.RequestException as e:
        print(f"❌ Klaida gaunant modelius: {e}")
        return []

def suggest_models():
    """Pasiūlo populiarius modelius instaliavimui"""
    print("\n💡 Rekomenduojami modeliai pradedantiesiems:")
    print("   • ollama pull phi3          # Greitas ir mažas (3.8GB)")
    print("   • ollama pull gemma2:2b     # Labai mažas (1.6GB)")
    print("   • ollama pull llama3.1:8b   # Vidutinis (4.7GB)")
    print("   • ollama pull qwen2:7b      # Gerai veikia su lietuvių kalba")
    print("\n📚 Daugiau modelių: https://ollama.ai/library")

def main():
    print("🔍 Tikrinama Ollama sistemos būsena...\n")
    
    # Patikrinti ar Ollama veikia
    if not check_ollama_status():
        print("\n🚨 Ollama neveikia. Paleidimo instrukcijos:")
        print("   1. Instaliuokite Ollama: https://ollama.ai/download")
        print("   2. Paleiskite terminalą ir įvykdykite: ollama serve")
        print("   3. Paleiskite šį skriptą iš naujo")
        sys.exit(1)
    
    # Gauti modelių sąrašą
    models = get_available_models()
    
    if not models:
        suggest_models()
        print("\n⚠️ Kad galėtumėte naudoti aplikaciją, pirmiausia instaliuokite bent vieną modelį.")
    else:
        print("✅ Sistema paruošta naudojimui!")
        print("   Dabar galite paleisti: streamlit run app.py")

if __name__ == "__main__":
    main()