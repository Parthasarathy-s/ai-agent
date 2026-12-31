python -m venv .venv
source .venv/bin/activate
pip install openai python-dotenv

create .env and add properties

----
ollama list
ollama ps
ollama pull qwen3:4b
ollama run qwen:4b
curl http://127.0.0.1:11434/v1/models