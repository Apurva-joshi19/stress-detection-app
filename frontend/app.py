import streamlit as st
import requests
import time

st.set_page_config(page_title="Stress Detector", page_icon="🧠")

st.title("🧠 Stress Detector Quiz")
st.markdown("**10 Questions → Instant AI Analysis!**")

if "step" not in st.session_state:
    st.session_state.step = "welcome"
if "answers" not in st.session_state:
    st.session_state.answers = [0] * 10
if "current_q" not in st.session_state:
    st.session_state.current_q = 0

questions = [
    "Heartbeat palpitations?", "Sleep problems?", "Work stress?", 
    "Feeling restless?", "Professor issues?", "Weight changes?", 
    "Irritability?", "Headaches?", "Subject confidence?", "Anxiety?"
]

if st.session_state.step == "welcome":
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 📋 **Scale:**")
        st.markdown("- **1** = Never")
        st.markdown("- **5** = Always")
    if st.button("🚀 Start Quiz", use_container_width=True):
        st.session_state.step = "quiz"
        st.rerun()

elif st.session_state.step == "quiz":
    st.markdown(f"### Q{st.session_state.current_q + 1} of 10")
    st.progress((st.session_state.current_q + 1) / 10)
    
    options = ["1-Never", "2-Rarely", "3-Sometimes", "4-Often", "5-Always"]
    selected = st.radio(questions[st.session_state.current_q], options)
    st.session_state.answers[st.session_state.current_q] = options.index(selected) + 1
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Previous") and st.session_state.current_q > 0:
            st.session_state.current_q -= 1
            st.rerun()
    with col2:
        if st.button("➡️ Next"):
            if st.session_state.current_q < 9:
                st.session_state.current_q += 1
                st.rerun()
            else:
                st.session_state.step = "result"
                st.rerun()

elif st.session_state.step == "result":
    st.markdown("### 🔮 **Analyzing your stress level...**")
    
    # Test API connection first
    try:
        response = requests.post("http://127.0.0.1:8080/predict", 
                               json={"features": st.session_state.answers}, 
                               timeout=10)
        result = response.json()
        
        col1, col2 = st.columns(2)
        with col1:
            if result["probability"] >= 0.5:
                st.error(f"🌪️ **HIGH STRESS**")
                st.markdown(f"**{result['probability']:.1%}**")
            else:
                st.success(f"😊 **LOW STRESS**")
                st.markdown(f"**{result['probability']:.1%}**")
        
        st.markdown("### 💡 **Recommendations:**")
        if result["probability"] >= 0.5:
            st.markdown("- 🧘‍♀️ Meditate 10 mins")
            st.markdown("- 💤 Sleep 7-8 hours") 
            st.markdown("- 🚶‍♀️ Walk 20 mins")
        else:
            st.markdown("- ✅ Great work!")
            st.markdown("- 🌿 Stay healthy")
            st.markdown("- 😌 Keep smiling")
            
    except Exception as e:
        st.error(f"❌ Connection failed: {str(e)}")
        st.info("✅ API Server Terminal 1 mein chal raha hai na?")
    
    if st.button("🔄 New Quiz", use_container_width=True):
        for key in st.session_state.keys():
            delattr(st.session_state, key)
        st.rerun()
