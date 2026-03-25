import openai
from steps import steps
import streamlit as st
st.markdown("""
<style>
body {
    background-color: #0E1117;
    color: white;
}

.stApp {
    background-color: #0E1117;
}

h1, h2, h3, h4 {
    color: #00BFFF;
}

div.stButton > button {
    background-color: #00BFFF;
    color: white;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
[data-testid="stSidebar"] {
    background-color: #0B0F19;
}

[data-testid="stSidebar"] * {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Page config
st.set_page_config(page_title="AI Drone Engineering by Yaaman", layout="wide")

# Title
st.markdown("""
<h1 style='text-align: center; color: #00BFFF;'>AI Drone Engineering by Yaaman</h1>
<h4 style='text-align: center;'>From Parts to Flight — Powered by AI.</h4>
""", unsafe_allow_html=True)

# Disclaimer
st.info("This application is for educational purposes only. Always follow official drone manuals and safety guidelines when building and operating drones.")

# Sidebar navigation
st.sidebar.title("Navigation")

page = st.sidebar.radio("Go to", [
    "Build Guide",
    "Components",
    "Troubleshooting",
    "AI Assistant"
])

# Pages
if page == "Build Guide":
    st.header("🧩 Drone Build Guide")

    # Initialize step index
    if "step_index" not in st.session_state:
        st.session_state.step_index = 0

    # Progress
    st.progress((st.session_state.step_index + 1) / len(steps))

    st.markdown(
        f"<div style='text-align:center; font-weight:bold;'>Step {st.session_state.step_index + 1} of {len(steps)}</div>",
        unsafe_allow_html=True
    )  
    step = steps[st.session_state.step_index]

    # Display step
    st.markdown(f"""
    <div style="
        background-color:#0E1117;
        padding:20px;
        border-radius:15px;
        border:1px solid #1f77b4;
    ">
        <h3 style='color:#00BFFF;'>{step['title']}</h3>
        <p style='color:white; font-size:16px;'>{step['description']}</p>
    </div>
    """, unsafe_allow_html=True)
    # Buttons
    col1, col2, col3 = st.columns([1,2,1])

    with col1:
        if st.button("⬅ Previous") and st.session_state.step_index > 0:
            st.session_state.step_index -= 1

    with col3:
        if st.button("Next ➡") and st.session_state.step_index < len(steps) - 1:
            st.session_state.step_index += 1

    # Completion
    if st.session_state.step_index == len(steps) - 1:
        st.success("✅ Drone build complete! You are ready for flight.")

elif page == "Components":
    st.header("🔧 Drone Components Guide")

    st.subheader("🧩 Frame")
    st.write("The structure of the drone. Holds all components together.")

    st.subheader("⚙️ Motors")
    st.write("Brushless motors spin propellers to generate lift.")

    st.subheader("🔌 ESC (Electronic Speed Controller)")
    st.write("Controls the speed of each motor.")

    st.subheader("🧠 Flight Controller")
    st.write("The brain of the drone. Controls stability and flight behavior.")

    st.subheader("🔋 Battery")
    st.write("Usually LiPo batteries provide power to the drone.")

    st.subheader("🌀 Propellers")
    st.write("Attached to motors. Generate thrust for flight.") 
elif page == "Troubleshooting":
    st.header("🛠️ Drone Troubleshooting")

    problem = st.selectbox(
        "Select your issue:",
        [
            "Drone not taking off",
            "Motors not spinning",
            "Drone unstable",
            "Battery draining fast"
        ]
    )

    if problem == "Drone not taking off":
        st.success("Check propeller direction, battery charge, and motor connections.")

    elif problem == "Motors not spinning":
        st.success("Check ESC wiring, calibration, and power supply.")

    elif problem == "Drone unstable":
        st.success("Calibrate flight controller and check propeller balance.")

    elif problem == "Battery draining fast":
        st.success("Use a higher capacity battery and check for power leakage.")

elif page == "AI Assistant":
    st.header("🤖 AI Drone Assistant")

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    # Display previous messages
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.markdown(f"""
            <div style='text-align: right; margin: 10px;'>
                <div style='
                    display:inline-block;
                    background-color:#00BFFF;
                    color:white;
                    padding:10px 15px;
                    border-radius:15px;
                    max-width:70%;
                '>
                    {msg['content']}
               </div>
           </div>
           """, unsafe_allow_html=True)

        else:
           st.markdown(f"""
           <div style='text-align: left; margin: 10px;'>
               <div style='
                   display:inline-block;
                   background-color:#1E1E1E;
                   color:white;
                   padding:10px 15px;
                   border-radius:15px;
                   max-width:70%;
               '>
                   {msg['content']}
               </div>
           </div>
           """, unsafe_allow_html=True) 

    # User input
    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_input("Ask something...")
        submitted = st.form_submit_button("Send") 

    if submitted and user_input:
        # Save user message
        st.session_state.messages.append({"role": "user", "content": user_input})

        user_input_lower = user_input.lower()

        # Simple AI logic
        if "motor" in user_input_lower:
            reply = "Use brushless motors (e.g., 2205 or 2306) depending on your drone size."
        elif "esc" in user_input_lower:
            reply = "ESC connects motors to the flight controller. Ensure proper wiring and calibration."
        elif "battery" in user_input_lower:
            reply = "Use a LiPo battery (3S or 4S) depending on your drone's power requirements."
        elif "not working" in user_input_lower or "not spinning" in user_input_lower:
            reply = "Check wiring, battery, ESC calibration, and motor connections."
        elif "flight controller" in user_input_lower:
            reply = "Flight controller is the brain of your drone. Make sure it's properly configured."
        else:
            reply = "Check your connections and ensure all components are properly installed."

        # Save AI reply
        st.session_state.messages.append({"role": "ai", "content": reply})

        st.rerun()