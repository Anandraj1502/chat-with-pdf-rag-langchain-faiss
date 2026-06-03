@echo off
echo Starting Chat with PDF RAG App...
python -m venv .venv
call .venv\Scripts\activate
pip install -r requirements.txt
python -m streamlit run app.py
pause
