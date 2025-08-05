# app.py

import os
import gradio as gr
from dotenv import load_dotenv
from extractors.pdf_loader import extract_pdf_text
from retriever import get_best_match
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

PDF_PATH = "knowledge/prompt_guide.pdf"

def chat_function(user_input, history=[]):
    # Extract and retrieve context
    kb_text = extract_pdf_text(PDF_PATH)
    best_example = get_best_match(user_input, kb_text, top_k=1)[0]

    # Prompt Gemini
    prompt = f"""
You're a prompt engineer.

User input:
---
{user_input}

Here is a relevant example from the knowledge base:
---
{best_example}

Using this example as context, generate a well-structured prompt instruction.
"""
    response = model.generate_content(prompt)
    return response.text

demo = gr.ChatInterface(chat_function, title="📘 Prompt Instruction Agent", theme="default")
demo.launch()
