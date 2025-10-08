# MCQ Generator App 📝

[![Python](https://img.shields.io/badge/Python-3.9+-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-green)](https://streamlit.io/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT-yellow)](https://openai.com/)

A web application to **automatically generate multiple-choice questions (MCQs)** from any text input using **OpenAI's Chat Model** and **LangChain**'s Sequential Chain, built with **Streamlit**.

## 🚀 Features

- Generate MCQs with **options and correct answers** from any text.
- Sequential processing with **LangChain**:
  - Text → Question → Options → Correct answer.
- Clean **Streamlit** interface for quick generation.
- Export generated MCQs as JSON.


## 🛠 Tech Stack

- Python 3.9+
- Streamlit
- LangChain (Sequential Chain)
- OpenAI Chat Models (GPT family)


## ⚡ Installation

```bash
# Clone the repo
git clone https://github.com/your-username/mcqgenerator.git
cd mcqgenerator

# Create virtual environment
python -m venv venv
# Activate
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Set OpenAI API Key
export OPENAI_API_KEY="your_api_key_here"   # macOS/Linux
setx OPENAI_API_KEY "your_api_key_here"     # Windows
````


## 🖥 Usage

```bash
streamlit run mcq_app.py
```

1. Open the provided URL (`http://localhost:8501`).
2. Input text or upload a document.
3. Click **Generate MCQs** to see results.

---

## 📁 Project Structure

```
mcqgenerator/
├─ mcq_app.py          # Streamlit frontend
├─ mcq_generator.py    # Core MCQ generation logic using LangChain
├─ requirements.txt    # Dependencies
├─ README.md           # Project documentation
└─ data/               # Optional input text files
```

---

## 💡 How It Works

1. **Input Text:** User provides the source text.
2. **Sequential Chain (LangChain):**

   * Step 1: Extract questions from text.
   * Step 2: Generate multiple options per question.
   * Step 3: Identify the correct answer.
3. **Output:** Streamlit displays MCQs with options and correct answer.

---

## ⚠️ Notes

* Requires an active **OpenAI API key**.
* MCQ quality depends on the input text and the Chat model.
* Can be extended for **bulk uploads**, **custom prompts**, or **CSV/JSON export**.
