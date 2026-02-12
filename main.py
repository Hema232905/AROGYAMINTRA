import streamlit as st
import google.generativeai as genai

# API Key 
genai.configure(api_key="AIzaSyD9sk3hkjh87")

model = genai.GenerativeModel("gemini-1.5-flash")

# Page Config
st.set_page_config(page_title="ArogyaMitra AI", layout="wide")

st.title("🏋️ ArogyaMitra - Agentic AI Fitness Coach")

# Sidebar
st.sidebar.header("User Profile")

goal = st.sidebar.selectbox(
    "Select Goal",
    ["Weight Loss", "Muscle Gain", "Stay Fit"]
)

diet = st.sidebar.selectbox(
    "Diet Preference",
    ["Vegetarian", "Non-Vegetarian", "Vegan"]
)

time = st.sidebar.slider("Workout Minutes per Day", 20, 90, 30)

allergies = st.sidebar.text_input("Allergies (optional)")

# Workout Plan
st.subheader("🔥 Generate Fitness Plan")

if st.button("Generate Full Plan"):

    prompt = f"""
    Act as an elite AI fitness coach.

    Goal: {goal}
    Diet: {diet}
    Workout Time: {time} minutes
    Allergies: {allergies}

    Create:
    1. 7-Day Workout Plan
    2. 7-Day Meal Plan
    3. Calories
    4. Tips
    5. Motivation
    """

    response = model.generate_content(prompt)

    st.success("Plan Generated ✅")
    st.write(response.text)

# AI Coach
st.divider()
st.header("🤖 Talk to AROMI")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("Ask your coach...")

if st.button("Send"):

    coach_prompt = f"""
    You are AROMI AI fitness coach.

    User Goal: {goal}
    User says: {user_input}

    Give advice.
    """

    reply = model.generate_content(coach_prompt)

    st.session_state.chat.append(("You", user_input))
    st.session_state.chat.append(("AROMI", reply.text))

for sender, msg in st.session_state.chat:
    st.write(f"**{sender}:** {msg}")

# Progress Tracker
st.divider()
st.header("📊 Progress Tracker")

weight = st.number_input("Enter weight (kg)", 30, 150)
workouts = st.slider("Workouts this week", 0, 7)

if st.button("Analyze Progress"):

    progress_prompt = f"""
    Weight: {weight}
    Workouts: {workouts}

    Analyze progress and motivate.
    """

    result = model.generate_content(progress_prompt)

    st.success(result.text)