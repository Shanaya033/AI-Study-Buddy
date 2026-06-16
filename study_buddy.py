import streamlit as st
import google.generativeai as genai
import pandas as pd
import time

# --- 1. CONFIGURATION & STYLING ---
st.set_page_config(page_title="AI Study Buddy Pro", page_icon="📚", layout="wide")

# Premium Custom CSS for Rich Filled Look
st.markdown("""
    <style>
    /* Main Background Elements */
    .stApp { background-color: #0e1117; }
    
    /* Premium Filled Cards Styling */
    .metric-box { 
        padding: 20px; 
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); 
        border-radius: 12px; 
        border: 1px solid #334155;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3); 
        text-align: center; 
        color: #f8fafc !important; 
        margin-bottom: 15px; 
    }
    .metric-box b { color: #38bdf8; font-size: 1.1rem; }
    .metric-val { font-size: 1.5rem; font-weight: bold; color: #f1f5f9; margin-top: 5px; }
    
    /* Input Fields Styling */
    .stTextArea textarea { background-color: #1e293b !important; color: white !important; border: 1px solid #475569 !important; }
    .stSelectbox div[data-baseweb="select"] { background-color: #1e293b !important; color: white !important; }
    
    /* Action Button Styling */
    .stButton>button { 
        background: linear-gradient(90deg, #0284c7 0%, #0369a1 100%) !important; 
        color: white !important; 
        font-weight: bold !important;
        border: none !important;
        padding: 12px 20px !important;
        border-radius: 8px !important;
        box-shadow: 0 4px 12px rgba(3, 105, 161, 0.3);
    }
    
    /* History Item Box */
    .history-item {
        background-color: #1e293b;
        padding: 8px 12px;
        border-radius: 6px;
        margin-bottom: 6px;
        border-left: 3px solid #38bdf8;
        font-size: 0.9rem;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 2. INITIALIZE HISTORY 
if "study_history" not in st.session_state:
    st.session_state.study_history = []
if "current_response" not in st.session_state:
    st.session_state.current_response = ""

# --- 3. AI SETUP ---
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel('gemini-2.5-flash')

# --- 4. RICH DATASET FOR PANDAS (Analytics Backend) ---
study_data = {
    'Day': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'],
    'Topics_Covered': [2, 4, 1, 5, 3, 2],
    'Quiz_Score_Percentage': [80, 90, 75, 85, 95, 70],
    'Study_Hours': [1.5, 3.0, 1.0, 4.2, 2.5, 1.8]
}
df = pd.DataFrame(study_data)

# --- 5. CLEAN SIDEBAR INTERFACE (Removed "Pandas" text) ---
st.sidebar.title("📊 Student Analytics Hub")
st.sidebar.markdown("---")

# Real-time Study History Section
st.sidebar.subheader("⏳ Recent Study History")
if len(st.session_state.study_history) == 0:
    st.sidebar.caption("No topics searched yet. Start learning!")
else:
    for item in reversed(st.session_state.study_history):
        st.sidebar.markdown(f"<div class='history-item'><b>📖 {item['topic']}</b><br><small style='color:#94a3b8;'>Tool: {item['type']}</small></div>", unsafe_allow_html=True)

st.sidebar.markdown("---")

# Analytics Calculations using Pandas Operations
total_hours = df['Study_Hours'].sum()
avg_score = df['Quiz_Score_Percentage'].mean()
total_topics = df['Topics_Covered'].sum()

# Primary Metrics Cards in Sidebar
st.sidebar.subheader("🎯 Key Performance Indicators")
st.sidebar.metric(label="Total Study Hours This Week", value=f"{total_hours:.1f} Hrs", delta="+2.4 Hrs this week")
st.sidebar.metric(label="Average Quiz Accuracy", value=f"{avg_score:.1f}%", delta="✨ Excellent")

st.sidebar.markdown("---")

# Filled Weekly Goal Tracking
st.sidebar.subheader("📈 Weekly Goal Completion")
goal_percentage = int((total_topics / 20) * 100) 
st.sidebar.progress(goal_percentage)
st.sidebar.caption(f"You have completed **{total_topics} out of 20 topics** ({goal_percentage}% of target)")

st.sidebar.markdown("---")

# FIXED: Changed title to look clean and professional
st.sidebar.subheader("📅 Daily Study Activity")
st.sidebar.bar_chart(data=df, x='Day', y='Study_Hours', color="#38bdf8")

st.sidebar.markdown("---")
if st.sidebar.checkbox("📂 Inspect Backend Activity Logs"):
    st.sidebar.write(df)


# --- 6. MAIN CONTENT AREA ---
st.title("🚀 AI-Powered Study Buddy Pro")
st.write("Welcome back! Your personal advanced tutor and interactive analytics tracker is ready.")

# Main dashboard cards
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("<div class='metric-box'><b>🔥 Current Streak</b><div class='metric-val'>4 Days</div></div>", unsafe_allow_html=True)
with col2:
    st.markdown(f"<div class='metric-box'><b>🎯 Active Target</b><div class='metric-val'>{total_topics} Topics Done</div></div>", unsafe_allow_html=True)
with col3:
    st.markdown("<div class='metric-box'><b>⚡ AI Brain Status</b><div class='metric-val'>Gemini 2.5 Active</div></div>", unsafe_allow_html=True)

st.markdown("---")

# Workspace Tools
option = st.selectbox(
    '🛠️ Select AI Tool Assistant:',
    ('Complex Concept Samjhao (Simple Terms)', 'Notes Summarize Karo (Bullet Points)', 'Quizzes/Flashcards Banao')
)

# NEW FEATURE: File uploader for document processing
uploaded_file = st.file_uploader("📂 Upload your study material (Text files only):", type=["txt"])

file_text = ""
if uploaded_file is not None:
    file_text = uploaded_file.read().decode("utf-8")
    st.info("📄 File uploaded successfully! Content has been loaded into the AI context.")

user_input = st.text_area("✍️ Alternately, paste your topic or notes here manually:", height=150)

# Final source definition
final_source = file_text if file_text else user_input

if st.button("✨ Activate AI Companion"):
    if final_source:
        progress_bar = st.progress(0)
        for percent_complete in range(100):
            time.sleep(0.005)
            progress_bar.progress(percent_complete + 1)
            
        with st.spinner("AI Engine processing insights..."):
            if option == 'Complex Concept Samjhao (Simple Terms)':
                prompt = f"Explain this concept like I am 5 years old with clear everyday examples: {final_source}"
                short_type = "Concept Explanation"
            elif option == 'Notes Summarize Karo (Bullet Points)':
                prompt = f"Act as an expert academic summarizer. Convert this text into professional bullet points with bold highlights: {final_source}"
                short_type = "Summary Notes"
            else:
                prompt = f"Generate 3 highly relevant Multiple Choice Questions with answers and 2 detailed flashcards based on: {final_source}"
                short_type = "Quiz & Flashcards"
            
            try:
                response = model.generate_content(prompt)
                st.session_state.current_response = response.text
                
                # Dynamic title summary extraction
                raw_topic = final_source[:25]
                topic_summary = raw_topic + "..." if len(final_source) > 25 else raw_topic
                st.session_state.study_history.append({"topic": topic_summary, "type": short_type})
                
                st.balloons()
                st.rerun()
                
            except Exception as e:
                st.error(f"Error connecting to AI Node: {e}")
    else:
        st.warning("Please upload a file or type some text first!")

if st.session_state.current_response:
    st.markdown("---")
    st.success("📝 Optimization Complete!")
    st.markdown(st.session_state.current_response)