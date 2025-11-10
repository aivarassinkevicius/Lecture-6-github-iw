# Ollama Streamlit Chat Interface

Paprasta Streamlit aplikacija bendravimui su Ollama dirbtinio intelekto modeliais.

## Funkcijos

- 🤖 Bendravimas su įvairiais Ollama modeliais
- 💬 Du bendravimo režimai: vienkartinis klausimas ir pokalbio režimas
- 📝 Pokalbio istorijos peržiūra
- ⚙️ Modelio pasirinkimas
- 🎨 Intuityvi ir patogi sąsaja

## Reikalavimai

- Python 3.8+
- Ollama instaliuotas ir paleistas vietiniame kompiuteryje
- Streamlit
- Requests

## Diegimas ir paleidimas

### 1. Klonuokite repositoriją
```bash
git clone <repository-url>
cd Lecture-6-github-iw
```

### 2. Instaliuokite priklausomybes
```bash
pip install -r requirements.txt
```

### 3. Įsitikinkite, kad Ollama veikia
Prieš paleisdami aplikaciją, įsitikinkite, kad Ollama yra instaliuotas ir paleistas:

```bash
# Patikrinkite ar Ollama veikia
ollama --version

# Paleiskite Ollama servisą (jei dar nepaleistas)
ollama serve

# Atsisiųskite norimą modelį (pavyzdžiui)
ollama pull llama3
ollama pull gemma2
ollama pull phi3
```

### 4. Paleiskite Streamlit aplikaciją
```bash
streamlit run app.py
```

Aplikacija atidarys naršyklės langą adresu `http://localhost:8501`

## Naudojimas

1. **Pasirinkite modelį** - kairėje pusėje esančiame meniu pasirinkite norimą Ollama modelį
2. **Pasirinkite bendravimo režimą**:
   - **Vienkartinis klausimas** - kiekvienas klausimas yra nepriklausomas
   - **Pokalbio režimas** - modelis atsimena pokalbio kontekstą
3. **Įveskite klausimą** - teksto lauke įrašykite savo klausimą ar užduotį
4. **Spauskite "Siųsti"** - palaukite AI atsakymo
5. **Peržiūrėkite istoriją** - kairėje pusėje matysite visų ankstesnių žinučių istoriją

## Palaikomi modeliai

Aplikacija automatiškai aptinka visus jūsų sistemoje instaliuotus Ollama modelius. Populiarūs modeliai:

- `llama3` - Meta Llama 3 modelis
- `gemma2` - Google Gemma 2 modelis  
- `phi3` - Microsoft Phi-3 modelis
- `mistral` - Mistral AI modelis
- `qwen2` - Alibaba Qwen 2 modelis

## Problemų sprendimas

### Ollama nepasiekiamas
Jei matote klaidos pranešimą apie Ollama nepasiekiamumą:
1. Patikrinkite ar Ollama servisas veikia: `ollama ps`
2. Paleiskite Ollama servisą: `ollama serve`
3. Patikrinkite ar porta 11434 nėra blokuojamas

### Lėtas atsakymas
- Ollama modeliai gali užtrukti, ypač dideli modeliai ar silpnesniuose kompiuteriuose
- Pabandykite mažesnį modelį (pvz., `phi3` vietoj `llama3`)

### Modelio nėra
Jei norimo modelio nėra sąraše:
```bash
ollama pull <modelio-pavadinimas>
```

## Technologijos

- **Streamlit** - web aplikacijos karkasas
- **Ollama** - vietinis LLM paleidimo įrankis
- **Python Requests** - HTTP užklausoms
- **Ollama API** - bendravimui su modeliais

## Licencija

MIT License