import streamlit as st
from textblob import TextBlob
import random

# ------------------- Chatbot Data -------------------

positive_responses = [
    "That’s great to hear! Keep going 😊",
    "You’re doing really well. Stay positive 🌟",
    "I’m happy to hear this! Keep smiling."
]

neutral_responses = [
    "I understand. Want to talk more?",
    "I'm here with you. Please share.",
    "It’s okay to feel this way."
]

negative_responses = [
    "I’m really sorry you’re feeling this way 💙",
    "That sounds tough. You’re not alone.",
    "I’m here to listen. You matter."
]

relaxation_tips = [
    "Try deep breathing: inhale for 4 seconds, exhale for 6 seconds.",
    "Take a short break and stretch your body.",
    "Close your eyes and focus on your breathing for 1 minute.",
    "Listening to calm music might help."
]

# ------------------- Functions -------------------

def analyze_sentiment(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity

    if polarity > 0.:
        return "positive"
    elif polarity < -0.05:
        return "negative"
    else:
        return "neutral"

def chatbot_response(user_input):
    mood = analyze_sentiment(user_input)

    if mood == "positive":
        return random.choice(positive_responses)
    elif mood == "negative":
        return (
            random.choice(negative_responses)
            + "\n\n🧘 **Relaxation Tip:** "
            + random.choice(relaxation_tips)
        )
    else:
        return random.choice(neutral_responses)

# ------------------- Streamlit UI -------------------

st.set_page_config(page_title="Mental Health Companion", page_icon="💙")

st.title("🧠 Mental Health Support Chatbot🤖")
st.write(
    "A safe space to share your thoughts. "
    "I'm here to listen and support you."
)

# Initialize chat history
if "chat" not in st.session_state:
    st.session_state.chat = []

# User input
user_input = st.text_input("How are you feeling today?", key="input")

if st.button("Send"):
    if user_input:
        bot_reply = chatbot_response(user_input)

        st.session_state.chat.append(("You", user_input))
        st.session_state.chat.append(("Bot", bot_reply))

# Display conversation
st.write("---")
for sender, message in st.session_state.chat:
    if sender == "You":
        st.markdown(f"**🧑 You:** {message}")
    else:
        st.markdown(f"**🤖 Bot:** {message}")

st.write("---")
st.caption(
    "⚠ This chatbot provides emotional support but is not a replacement "
    "for professional mental health care."
)