import streamlit as st
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Load fine-tuned model
model = AutoModelForCausalLM.from_pretrained("phi3-lora-finetuned")
tokenizer = AutoTokenizer.from_pretrained("phi3-lora-finetuned")

# Generation function
def generate_script(prompt):
    inputs = tokenizer(prompt, return_tensors="pt").to("cuda" if torch.cuda.is_available() else "cpu")
    outputs = model.generate(
        **inputs,
        max_new_tokens=200,
        do_sample=True,
        top_k=50,
        top_p=0.95,
        temperature=0.7
    )
    return tokenizer.decode(outputs[0], skip_special_tokens=True)

# Streamlit UI
st.title("🧠 Viral Script Generator")
topic = st.text_input("Enter your topic or URL:")

if topic:
    prompt = f"Create a viral script based on this topic or URL: {topic}"
    result = generate_script(prompt)
    st.subheader("Generated Script")
    st.write(result)
