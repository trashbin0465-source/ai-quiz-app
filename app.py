import streamlit as st
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="AI Master Quiz", page_icon="🤖", layout="centered")

# --- CUSTOM CSS FOR "ADVANCED" LOOK ---
st.markdown("""
    <style>
    .stProgress > div > div > div > div { background-color: #4CAF50; }
    .main { background-color: #0e1117; }
    div.stButton > button:first-child {
        background-color: #007bff; color: white; border-radius: 10px;
        height: 3em; width: 100%; font-weight: bold; border: none;
    }
    div.stButton > button:hover { background-color: #0056b3; border: none; }
    .quiz-container { padding: 20px; border-radius: 15px; background-color: #161b22; border: 1px solid #30363d; }
    </style>
    """, unsafe_allow_html=True)

quiz_data = [
    {
        "q": "Which search algorithm is guaranteed to find the shortest path if all step costs are equal?",
        "o": ["Depth-First Search", "Breadth-First Search", "Hill Climbing", "Greedy Search"],
        "a": "Breadth-First Search"
    },
    {
        "q": "What is the primary difference between Informed and Uninformed search?",
        "o": ["Memory usage", "Use of Heuristics", "Time complexity", "Programming language"],
        "a": "Use of Heuristics"
    },
    {
        "q": "In A* Search, if h(n) is always 0, the algorithm behaves like:",
        "o": ["Dijkstra's (UCS)", "DFS", "Greedy Search", "Genetic Algorithm"],
        "a": "Dijkstra's (UCS)"
    },
    {
        "q": "What does 'Alpha' represent in Alpha-Beta Pruning?",
        "o": ["Minimum value for MIN", "Maximum value for MAX", "The total search depth", "The heuristic constant"],
        "a": "Maximum value for MAX"
    },
    {
        "q": "Which data structure is essential for implementing a Priority Queue in A*?",
        "o": ["Stack", "Simple List", "Heap", "Linked List"],
        "a": "Heap"
    },
    {
        "q": "What is the worst-case time complexity of Depth-First Search (DFS)?",
        "o": ["O(log n)", "O(n)", "O(b^m)", "O(1)"],
        "a": "O(b^m)"
    },
    {
        "q": "Which Python keyword is used to handle session-specific data in Streamlit?",
        "o": ["st.cache", "st.session_state", "st.memory", "st.store"],
        "a": "st.session_state"
    },
    {
        "q": "What occurs when a model learns noise in the training data rather than the actual pattern?",
        "o": ["Underfitting", "Overfitting", "Backtracking", "Pruning"],
        "a": "Overfitting"
    },
    {
        "q": "Which of these is a 'Reactive' AI agent?",
        "o": ["A self-driving car", "A simple thermostat", "ChatGPT", "A chess engine"],
        "a": "A simple thermostat"
    },
    {
        "q": "In Alpha-Beta pruning, if Beta becomes less than or equal to Alpha, what happens?",
        "o": ["The node is expanded", "The branch is pruned", "The game ends", "The values reset"],
        "a": "The branch is pruned"
    }
]

# --- SESSION STATE INITIALIZATION ---
if 'step' not in st.session_state:
    st.session_state.update({'step': 0, 'score': 0, 'finished': False})

def reset_quiz():
    st.session_state.update({'step': 0, 'score': 0, 'finished': False})
    st.rerun()

# --- APP LOGIC ---
st.title("🤖 AI & CS Master Quiz")

if not st.session_state.finished:
    # Progress visualization
    progress_val = (st.session_state.step) / len(quiz_data)
    st.progress(progress_val)
    st.write(f"Question {st.session_state.step + 1} of {len(quiz_data)}")

    # Display Question
    current_q = quiz_data[st.session_state.step]
    
    with st.container():
        st.markdown(f"### {current_q['q']}")
        choice = st.radio("Select your answer:", current_q['o'], key=f"q{st.session_state.step}")
        
        if st.button("Submit Answer"):
            if choice == current_q['a']:
                st.session_state.score += 1
                st.toast("Correct!", icon="✅")
            else:
                st.toast(f"Wrong! The answer was {current_q['a']}", icon="❌")
            
            time.sleep(1) # Short pause for feedback
            
            if st.session_state.step + 1 < len(quiz_data):
                st.session_state.step += 1
            else:
                st.session_state.finished = True
            st.rerun()

else:
    # --- FINAL SCORE SCREEN ---
    st.balloons()
    st.header("🎊 Quiz Results")
    
    col1, col2 = st.columns(2)
    col1.metric("Total Score", f"{st.session_state.score}/{len(quiz_data)}")
    col2.metric("Accuracy", f"{(st.session_state.score/len(quiz_data))*100:.1f}%")

    if st.session_state.score == len(quiz_data):
        st.success("Perfect! You are a Grandmaster! 🏆")
    else:
        st.info("Good effort! Try again to get 100%.")

    if st.button("Try Again"):
        reset_quiz()