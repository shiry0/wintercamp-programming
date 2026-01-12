import streamlit as st

# Page config
st.set_page_config(page_title="Programming for Kids Quiz", page_icon="🎮", layout="centered")

# Initialize session state
if 'current_question' not in st.session_state:
    st.session_state.current_question = 0
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'answered' not in st.session_state:
    st.session_state.answered = False
if 'selected_answer' not in st.session_state:
    st.session_state.selected_answer = None

# Quiz questions
questions = [
    {
        "question": "What does programming mean?",
        "options": [
            "Playing video games",
            "Giving instructions to a computer to tell it what to do",
            "Writing stories",
            "Drawing pictures"
        ],
        "correct": 1
    },
    {
        "question": "What is a program?",
        "options": [
            "A computer game",
            "Step by step instructions given to the computer to get some output",
            "A type of robot",
            "A computer screen"
        ],
        "correct": 1
    },
    {
        "question": "Can a robot understand human language directly?",
        "options": [
            "Yes, robots understand everything we say",
            "No, we need to give them specific instructions",
            "Only if we speak loudly",
            "Robots don't need instructions"
        ],
        "correct": 1
    },
    {
        "question": "In the rice cooking example, what is the first step?",
        "options": [
            "Cook",
            "Add water",
            "Add rice",
            "Turn on the stove"
        ],
        "correct": 2
    },
    {
        "question": "How does an INTERPRETER work?",
        "options": [
            "It reads the whole program first and then runs it",
            "It deletes the program",
            "It reads and runs the program one line at a time",
            "It doesn't read the program at all"
        ],
        "correct": 2
    },
    {
        "question": "How does a COMPILER work?",
        "options": [
            "It reads and runs one line at a time",
            "It reads the whole program first and then runs it together",
            "It only reads the first line",
            "It translates to another language only"
        ],
        "correct": 1
    },
    {
        "question": "What does a compiler do before running the program?",
        "options": [
            "It starts running immediately",
            "It reads the whole program first",
            "It skips some parts",
            "It only checks for errors"
        ],
        "correct": 1
    },
    {
        "question": "What is a VARIABLE?",
        "options": [
            "A type of computer",
            "A box that stores information",
            "A programming language",
            "A computer game"
        ],
        "correct": 1
    },
    {
        "question": "In the example, what information can be stored in the 'favorite color' variable?",
        "options": [
            "Only numbers",
            "Colors like blue or red",
            "Only letters",
            "Nothing at all"
        ],
        "correct": 1
    },
    {
        "question": "Why do we need to give step-by-step instructions to computers?",
        "options": [
            "Computers can figure things out on their own",
            "Because computers only do exactly what we tell them to do",
            "To make programming harder",
            "We don't need step-by-step instructions"
        ],
        "correct": 1
    }
]

# Title
st.title("🎮 Programming for Kids Quiz")
st.markdown("### Test your knowledge about programming!")

# Progress bar
progress = (st.session_state.current_question) / len(questions)
st.progress(progress)
st.write(f"Question {st.session_state.current_question + 1} of {len(questions)}")

# Display current question
if st.session_state.current_question < len(questions):
    q = questions[st.session_state.current_question]

    st.markdown(f"### {q['question']}")
    st.write("")

    # Radio buttons for options
    selected = st.radio(
        "Choose your answer:",
        options=range(len(q['options'])),
        format_func=lambda x: q['options'][x],
        key=f"q_{st.session_state.current_question}",
        disabled=st.session_state.answered
    )

    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        if not st.session_state.answered:
            if st.button("Submit Answer", type="primary", use_container_width=True):
                st.session_state.answered = True
                st.session_state.selected_answer = selected
                if selected == q['correct']:
                    st.session_state.score += 1
                st.rerun()
        else:
            # Show feedback
            if st.session_state.selected_answer == q['correct']:
                st.success("🎉 Correct!")
            else:
                st.error(f"❌ Wrong! The correct answer is: {q['options'][q['correct']]}")

            if st.session_state.current_question < len(questions) - 1:
                if st.button("Next Question ➡️", type="primary", use_container_width=True):
                    st.session_state.current_question += 1
                    st.session_state.answered = False
                    st.session_state.selected_answer = None
                    st.rerun()
            else:
                if st.button("See Results 🏆", type="primary", use_container_width=True):
                    st.session_state.current_question += 1
                    st.rerun()

else:
    # Results page
    st.balloons()
    st.markdown("## 🏆 Quiz Complete!")

    percentage = (st.session_state.score / len(questions)) * 100

    st.metric("Your Score", f"{st.session_state.score}/{len(questions)}")
    st.progress(percentage / 100)

    if percentage == 100:
        st.success("🌟 Perfect score! You're a programming superstar!")
    elif percentage >= 80:
        st.success("🎉 Excellent! You really understand programming basics!")
    elif percentage >= 60:
        st.info("👍 Good job! Keep learning and practicing!")
    else:
        st.warning("💪 Keep practicing! You're on your way to becoming a great programmer!")

    if st.button("Start Over 🔄", type="primary"):
        st.session_state.current_question = 0
        st.session_state.score = 0
        st.session_state.answered = False
        st.session_state.selected_answer = None
        st.rerun()

# Sidebar with info
with st.sidebar:
    st.markdown("### 📚 About This Quiz")
    st.write("This quiz tests your knowledge about:")
    st.write("- What is programming")
    st.write("- Programs and instructions")
    st.write("- Interpreters")
    st.write("- Compilers")
    st.write("- Variables")
    st.write("")
    st.markdown("### 🎯 Score")
    st.write(
        f"Current: {st.session_state.score}/{st.session_state.current_question if st.session_state.answered else max(0, st.session_state.current_question)}")