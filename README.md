# Template

# Viral Script Generator — Fine-Tuned Phi-3 with LoRA

## 🚀 Description
This project fine-tunes the `microsoft/phi-3-mini-4k-instruct` model using LoRA on a dataset of viral scripts. It generates high-engagement content using a Streamlit app.

## 📁 Files
- `phi3-lora-finetuned/`: Fine-tuned LoRA adapter and tokenizer
- `app.py`: Streamlit app
- `fine_tune_phi3.ipynb`: Training notebook
- `train_data.json`: Processed dataset
- `evaluation_metrics.pdf`: Model evaluation
- `README.md`: You're reading it!

## 🧪 Run Instructions

### ➤ 1. Setup

```bash
pip install -U transformers peft streamlit bitsandbytes accelerate

# Rune Streamlit App
streamlit run app.py

# Example Prompt
Enter your topic or URL:
https://example.com/sleep-habits
