import streamlit as st

# Page config
st.set_page_config(page_title="Checklist App", layout="centered")

# Custom CSS (Black + Yellow + Red theme)
st.markdown("""
    <style>
        body {
            background-color: #000000;
            color: white;
        }
        .stApp {
            background-color: #000000;
        }
        h1 {
            color: #FFD700; /* Yellow */
            text-align: center;
        }
        .task {
            background-color: #111;
            padding: 10px;
            border-radius: 8px;
            margin-bottom: 8px;
            border-left: 5px solid #FFD700;
        }
        .completed {
            border-left: 5px solid red;
            text-decoration: line-through;
            opacity: 0.6;
        }
        .stButton>button {
            background-color: #FFD700;
            color: black;
            border-radius: 6px;
        }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("<h1>📝 My Checklist</h1>", unsafe_allow_html=True)

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Add new task
new_task = st.text_input("Add a task")

if st.button("Add Task"):
    if new_task:
        st.session_state.tasks.append({"task": new_task, "done": False})

# Show tasks
for i, t in enumerate(st.session_state.tasks):
    col1, col2 = st.columns([0.8, 0.2])

    with col1:
        checked = st.checkbox(t["task"], value=t["done"], key=i)
        st.session_state.tasks[i]["done"] = checked

    with col2:
        if st.button("❌", key=f"del{i}"):
            st.session_state.tasks.pop(i)
            st.rerun()