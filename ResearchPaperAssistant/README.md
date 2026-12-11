Research Paper Assistant

This project is a research paper question answering app made with Python, Streamlit, pypdf, and Ollama.
The user can upload a PDF research paper and ask questions about it. The full paper is sent to Ollama with each question.

Requirements
This project uses:
Python
Streamlit
pypdf
Ollama

To install the Python packages, run:
pip install -r requirements.txt

Ollama
Install Ollama and download the model used for this project:
ollama run qwen3:1.7b

Run the App
Open the terminal in the project folder and run:
streamlit run app.py

How to Use It
Upload a PDF research paper.
Check the document information.
Ask a question in the chat box.
llama to answer.
Ask more questions or clear the conversation.
The app keeps the uploaded paper loaded when the conversation is cleared.