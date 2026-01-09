# Getting Started

## Installer venv

python3 -m venv venv
source venv/bin/activate

## Installer dépendances

pip install -r requirements.txt

## Installer Ollama (si pas déjà)

brew install ollama
ollama pull llama3.2

## Lancer l'app

streamlit run app.py
