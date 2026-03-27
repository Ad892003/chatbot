import streamlit as st
import requests
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EduBot – College AI Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
.stApp { background: #f0f4ff; }

.user-bubble {
    background: #4f46e5;
    color: white;
    border-radius: 18px 18px 4px 18px;
    padding: 12px 18px;
    margin: 6px 0;
    max-width: 75%;
    margin-left: auto;
    font-size: 15px;
    line-height: 1.5;
    box-shadow: 0 2px 8px rgba(79,70,229,0.2);
}
.bot-bubble {
    background: white;
    color: #1e1b4b;
    border-radius: 18px 18px 18px 4px;
    padding: 12px 18px;
    margin: 6px 0;
    max-width: 75%;
    font-size: 15px;
    line-height: 1.5;
    box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    border: 1px solid #e0e7ff;
}
.chat-meta { font-size: 11px; color: #9ca3af; margin: 2px 6px; }
.chat-meta-right { text-align: right; }

.edu-header {
    background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
    color: white;
    padding: 20px 28px;
    border-radius: 16px;
    margin-bottom: 20px;
}
.edu-header h1 { margin: 0; font-size: 26px; }
.edu-header p  { margin: 4px 0 0; opacity: 0.85; font-size: 14px; }

section[data-testid="stSidebar"] { background: #1e1b4b !important; }
section[data-testid="stSidebar"] * { color: white !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎓 EduBot Settings")
    st.divider()

    api_key = st.text_input(
        "OpenAI API Key (optional)",
        type="password",
        placeholder="sk-...",
        help="Add your key for full AI responses. Get one at platform.openai.com",
    )

    model_choice = st.selectbox(
        "Model",
        ["gpt-3.5-turbo", "gpt-4o-mini", "gpt-4o"],
        index=0,
    )

    department = st.selectbox(
        "Your Department",
        ["General", "Computer Science", "Electronics", "Mechanical",
         "Civil", "MBA", "MCA", "BCA", "Science", "Arts"],
    )

    st.divider()
    st.markdown("### 💡 About EduBot")
    st.markdown(
        "An AI-powered college assistant that helps students "
        "with academics, admissions, schedules, career guidance and more."
    )
    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = ""

# ── System prompt ─────────────────────────────────────────────────────────────
def get_system_prompt(dept):
    return f"""You are EduBot, a friendly and knowledgeable AI assistant for college students.
The student is from the {dept} department.

You help with:
- Academic topics and subject explanations
- Exam preparation tips and study strategies
- College admission procedures and requirements
- Course selection and career guidance
- Campus life, clubs, and activities
- Assignment help and final year project ideas
- Scholarships and fee-related queries

Guidelines:
- Be warm, encouraging, and student-friendly
- Give clear, concise answers with examples where helpful
- Use bullet points or numbered lists for multi-step answers
- Always motivate students to learn and grow
"""

# ── OpenAI API call ───────────────────────────────────────────────────────────
def chat_with_openai(messages, api_key, model, dept):
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [{"role": "system", "content": get_system_prompt(dept)}] + messages,
        "temperature": 0.7,
        "max_tokens": 1000,
    }
    try:
        r = requests.post(
            "https://api.openai.com/v1/chat/completions",
            headers=headers, json=payload, timeout=30,
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
    except requests.exceptions.HTTPError:
        if r.status_code == 401:
            return "❌ Invalid API key. Please check your OpenAI API key in the sidebar."
        elif r.status_code == 429:
            return "⚠️ Rate limit reached. Please wait a moment and try again."
        else:
            return f"❌ API error ({r.status_code}). Please try again."
    except Exception as e:
        return f"❌ Connection error: {str(e)}"

# ── Rule-based fallback ───────────────────────────────────────────────────────
def rule_based_response(text):
    t = text.lower()
    if any(w in t for w in ["hello", "hi ", "hey", "greet", "good morning", "good evening"]):
        return "👋 Hello! I'm EduBot, your college AI assistant. How can I help you today?"

    if any(w in t for w in ["admission", "apply", "application", "enroll", "register"]):
        return ("📋 **Admission Process:**\n\n"
                "1. Check eligibility criteria on the college website\n"
                "2. Fill the online application form\n"
                "3. Submit required documents (marksheets, ID proof, photos)\n"
                "4. Pay the application fee\n"
                "5. Attend counseling/interview if required\n\n"
                "Need details about a specific program?")

    if any(w in t for w in ["exam", "study", "prepare", "revision", "tips", "marks", "score"]):
        return ("📚 **Top Study Tips:**\n\n"
                "- Start early — avoid last-minute cramming\n"
                "- Make a timetable and stick to it\n"
                "- Practice previous year question papers\n"
                "- Use the Pomodoro technique: 25 min study → 5 min break\n"
                "- Revise regularly and test yourself with mock tests\n"
                "- Stay hydrated, sleep well, and avoid stress\n\n"
                "Which subject do you need help with?")

    if any(w in t for w in ["fee", "fees", "cost", "scholarship", "financial", "stipend"]):
        return ("💰 **Fees & Scholarships:**\n\n"
                "- Contact the accounts department for the latest fee structure\n"
                "- Merit-based and need-based scholarships are available\n"
                "- Government portals: NSP (scholarships.gov.in), state scholarship portals\n"
                "- Apply before deadlines — usually at the start of the academic year\n\n"
                "Would you like guidance on a specific scholarship?")

    if any(w in t for w in ["placement", "job", "career", "internship", "recruit", "company", "salary"]):
        return ("💼 **Career & Placements:**\n\n"
                "- Register with the Training & Placement (T&P) cell early\n"
                "- Build a strong resume and LinkedIn profile\n"
                "- Practice aptitude tests, coding, and communication skills\n"
                "- Attend mock interviews organized by the college\n"
                "- Explore internships on Internshala, LinkedIn, and Naukri\n"
                "- Top recruiters usually visit during final year placement season\n\n"
                "Want tips for a specific career path?")

    if any(w in t for w in ["project", "final year", "fyp", "idea", "topic", "dissertation"]):
        return ("🛠️ **Final Year Project Ideas:**\n\n"
                "- **AI/ML:** Chatbot, face recognition attendance, student performance predictor\n"
                "- **Web:** E-learning platform, online exam portal, library management system\n"
                "- **IoT:** Smart classroom, health monitoring, smart irrigation\n"
                "- **Data Science:** College feedback analysis, placement trend predictor\n"
                "- **Security:** Secure voting system, plagiarism detector\n\n"
                "Tell me your domain/department for more targeted ideas!")

    if any(w in t for w in ["time", "manage", "schedule", "routine", "productive", "balance"]):
        return ("⏰ **Time Management Tips:**\n\n"
                "- Plan your week every Sunday — use Google Calendar or Notion\n"
                "- Prioritize tasks: urgent+important first\n"
                "- Set daily goals — small wins build momentum\n"
                "- Limit social media during study hours\n"
                "- Make time for hobbies and exercise — burnout is real!\n\n"
                "Want a sample study timetable?")

    if any(w in t for w in ["bye", "goodbye", "thank", "thanks", "see you"]):
        return "😊 You're welcome! Best of luck with your studies. Feel free to ask anytime — I'm always here! 🎓"

    return None

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="edu-header">
  <span style="font-size:40px">🎓</span>
  <div>
    <h1>EduBot — College AI Assistant</h1>
    <p>Ask me anything about academics, admissions, exams, careers and more</p>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Quick suggestion buttons ──────────────────────────────────────────────────
SUGGESTIONS = [
    "📋 How do I apply for admission?",
    "📚 Give me study tips for exams",
    "💼 What are placement opportunities?",
    "🛠️ Suggest final year project ideas",
    "💰 Tell me about scholarships",
    "⏰ How to manage my time effectively?",
]

st.markdown("**Quick questions:**")
cols = st.columns(3)
for i, s in enumerate(SUGGESTIONS):
    if cols[i % 3].button(s, key=f"chip_{i}", use_container_width=True):
        st.session_state.pending_prompt = s
        st.rerun()

st.divider()

# ── Chat history ──────────────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div style="text-align:center; padding:50px 20px; color:#6b7280;">
        <div style="font-size:56px">🤖</div>
        <div style="font-size:17px; margin-top:10px; font-weight:500;">Hi! I'm EduBot.</div>
        <div style="font-size:14px; margin-top:6px;">Ask me anything about your college life using the buttons above or the text box below.</div>
    </div>
    """, unsafe_allow_html=True)
else:
    for msg in st.session_state.messages:
        time_str = msg.get("time", "")
        if msg["role"] == "user":
            st.markdown(f"""
            <div class="chat-meta chat-meta-right">{time_str}</div>
            <div style="display:flex;justify-content:flex-end;">
                <div class="user-bubble">{msg["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-meta">{time_str}</div>
            <div style="display:flex;justify-content:flex-start;">
                <div class="bot-bubble">🎓 {msg["content"]}</div>
            </div>
            """, unsafe_allow_html=True)

# ── Input ─────────────────────────────────────────────────────────────────────
st.divider()
with st.form(key="chat_form", clear_on_submit=True):
    col1, col2 = st.columns([5, 1])
    with col1:
        user_input = st.text_input(
            "Message",
            value=st.session_state.pending_prompt,
            placeholder="Ask about exams, admissions, projects, career...",
            label_visibility="collapsed",
        )
    with col2:
        submitted = st.form_submit_button("Send 🚀", use_container_width=True)

# ── Process message ───────────────────────────────────────────────────────────
if submitted and user_input.strip():
    st.session_state.pending_prompt = ""
    now = datetime.now().strftime("%I:%M %p")

    st.session_state.messages.append({
        "role": "user", "content": user_input.strip(), "time": now,
    })

    with st.spinner("EduBot is thinking..."):
        reply = rule_based_response(user_input)

        if reply is None:
            if api_key:
                history = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ]
                reply = chat_with_openai(history, api_key, model_choice, department)
            else:
                reply = (
                    "🤔 That's a great question! For full AI-powered answers, "
                    "please add your **OpenAI API key** in the sidebar — "
                    "it's free to get at **platform.openai.com**.\n\n"
                    "Meanwhile, try one of the quick question buttons above — "
                    "I have built-in answers for common college topics!"
                )

    st.session_state.messages.append({
        "role": "assistant", "content": reply, "time": now,
    })
    st.rerun()
