# ✨ Rewordify AI App

> Transform text instantly using Groq's high-speed AI API and Streamlit. Summarize, professionalize, simplify, fix grammar, or format into bullet points in seconds!

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![Framework](https://img.shields.io/badge/framework-Streamlit-red)
![AI Powered](https://img.shields.io/badge/AI-Groq%20Llama%203.3-purple)

---

## 🌟 Key Features

Rewordify AI offers 5 core AI transformation actions:

1. **📝 Summarize**: Condenses long articles, emails, or notes into concise, key-idea summaries.
2. **💼 Make Professional**: Converts informal, casual, or raw text into polished corporate/business prose.
3. **🎈 Make Simpler**: Rewrites complex, technical jargon into plain, easy-to-understand language (ELI5 format).
4. **✍️ Fix Grammar**: Corrects all spelling, punctuation, and grammatical mistakes while retaining original intent.
5. **📌 Convert to Bullet Points**: Extracts core takeaways and formats them into clean, structured bullet points.

---

## 📁 Project Structure

```text
Rewordify_AI_App/
│
├── Rewodify.py       # Core Groq AI transformation engine & prompt templates
├── app.py            # Streamlit interactive UI application
├── requirements.txt  # Project dependencies
├── .env              # Environment file for GROQ_API_KEY
├── .gitignore        # Git ignore rules for secrets and temporary files
└── README.md         # Full project documentation
```

---

## 🚀 Quick Start Guide

### 1. Clone or Open Project
```bash
cd Rewordify_AI_App
```

### 2. Set Up Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

1. Get your free API Key from [Groq Console](https://console.groq.com/keys).
2. Open the `.env` file and insert your API key:

```env
GROQ_API_KEY=gsk_your_actual_groq_api_key_here
```

*(Note: You can also enter the API key directly in the sidebar of the app if preferred.)*

### 5. Launch the Streamlit App
```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 🤖 Supported Models

- **`openai/gpt-oss-20b`** *(Default & Exclusive)*: High-performance open-weight model hosted on Groq API.

---

## 💡 Customization Options

- **Creativity (Temperature)**: Adjust from `0.0` (strict/deterministic) to `1.0` (highly creative).
- **Max Output Tokens**: Set response length limits.
- **Custom Instructions**: Provide extra prompts like *"Use British English"* or *"Keep under 30 words"*.
- **Export Options**: One-click download as `.txt` or copy formatted result to clipboard.

---

## 📄 License

MIT License. Free for personal and commercial use!
