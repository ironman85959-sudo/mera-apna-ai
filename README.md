# Mera Apna AI
Chhota seekhne wala AI. Sirf data.txt ki baatein jaanta hai.

    pip install numpy
    python make_data.py
    python train.py
    python chat.py

Naya sikhane ke liye make_data.py mein line jodo, phir dono command chalao.

## AI Agent (agent.py)
Internet search, files, zip, API calls aur Python code chalana.

PC par (free): Ollama install karo, phir

    ollama pull qwen3:8b
    python agent.py

Cloud model: AI_URL, AI_MODEL, AI_KEY environment variables set karo
(koi bhi OpenAI-compatible API). Key kabhi code ya repo mein mat likho.

## Brain
brain/ mein niyam, yaaddasht aur Modelfile hai.

    ollama create mera-ai -f brain/Modelfile
    AI_MODEL=mera-ai python agent.py

## Phone wala AI (index.html)
Browser mein chalta hai, API key nahi chahiye. GitHub Pages se kholo.
