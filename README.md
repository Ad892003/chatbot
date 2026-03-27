# 🎓 EduBot — College AI Assistant

An AI-powered chatbot for college students built with Python and Streamlit.
Developed as a final year MCA/BCA project.

---

## Features

- Natural language Q&A for college-related topics
- Rule-based responses for common queries (no API key needed)
- Full AI responses via OpenAI API (optional)
- Department-aware context
- Quick suggestion buttons
- Clean chat UI with message history
- Clear chat / reset functionality

---

## Project Structure

```
college_chatbot/
├── app.py            # Main Streamlit application
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## Setup & Run

### 1. Install Python (3.9 or above)
Download from https://python.org

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

The app will open automatically in your browser at http://localhost:8501

---

## Using OpenAI API (optional but recommended)

1. Go to https://platform.openai.com and create a free account
2. Generate an API key
3. Paste the key in the sidebar of the app
4. Select your preferred model (gpt-3.5-turbo is free-tier friendly)

Without an API key, the chatbot uses built-in rule-based responses for:
- Admissions
- Study tips
- Scholarships
- Placements
- Final year project ideas
- Time management

---

## Tech Stack

| Layer      | Technology          |
|------------|---------------------|
| Frontend   | Streamlit           |
| Backend    | Python              |
| AI Engine  | OpenAI GPT API      |
| NLP        | Rule-based + LLM    |
| Deployment | Streamlit Cloud / localhost |

---

## Deployment (free hosting)

1. Push this folder to a GitHub repository
2. Go to https://streamlit.io/cloud
3. Connect your GitHub repo
4. Set `app.py` as the main file
5. Your chatbot will be live on a public URL!

---

## Future Enhancements

- Connect to college database for real-time info
- Add voice input/output
- Integrate with college website via web scraping
- Multi-language support
- Student login and personalized history
- RAG (Retrieval-Augmented Generation) from college documents

---

*Built for MCA Final Year Project — AI-Based Chatbot System*
