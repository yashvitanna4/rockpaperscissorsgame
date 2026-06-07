import streamlit as st
import random


st.set_page_config(page_title="Rock Paper Scissors", layout="wide")

st.title("🎮 Rock Paper Scissors Game")


if "user_score" not in st.session_state:
    st.session_state.user_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

if "tie_score" not in st.session_state:
    st.session_state.tie_score = 0

choices = ["rock", "paper", "scissors"]

col1, col2 = st.columns([1, 1])


with col1:
    st.header("🎲 Game Section")

    user = st.selectbox(
        "Choose Rock, Paper, or Scissors:",
        choices
    )

    if st.button("▶ Play Game"):

        computer = random.choice(choices)

        st.write(f"🧑 You chose: **{user.upper()}**")
        st.write(f"💻 Computer chose: **{computer.upper()}**")

        # Game Logic
        if user == computer:
            st.info("🤝 It's a Tie!")
            st.session_state.tie_score += 1

        elif (
            (user == "rock" and computer == "scissors") or
            (user == "paper" and computer == "rock") or
            (user == "scissors" and computer == "paper")
        ):
            st.success("🎉 You Win!")
            st.session_state.user_score += 1

        else:
            st.error("😢 Computer Wins!")
            st.session_state.computer_score += 1

# ---------------- SCOREBOARD SECTION ----------------
with col2:
    st.header("🏆 Score Board")

    st.metric("🧑 Your Score", st.session_state.user_score)
    st.metric("💻 Computer Score", st.session_state.computer_score)
    st.metric("🤝 Ties", st.session_state.tie_score)

    st.markdown("---")

    if st.button("🔄 Reset Scores"):
        st.session_state.user_score = 0
        st.session_state.computer_score = 0
        st.session_state.tie_score = 0
        st.success("Scores Reset!")