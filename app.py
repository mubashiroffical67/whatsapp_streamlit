import streamlit as st
import pandas as pd
import sqlite3
from datetime import datetime
import json

st.set_page_config(
    page_title="WhatsApp Automation Demo",
    layout="wide"
)

st.title("WhatsApp Automation System")
st.subheader("Internship Demo Project")

st.info(
    "This project simulates a WhatsApp automation system "
    "using Streamlit and Python."
)

# Sidebar
st.sidebar.title("Features")

st.sidebar.write("✓ Auto Reply System")
st.sidebar.write("✓ FAQ-based Bot")
st.sidebar.write("✓ Conversation Logs")
st.sidebar.write("✓ Dashboard Analytics")

# Load FAQ
with open("faq.json") as f:
    faq = json.load(f)

# Database setup
conn = sqlite3.connect(
    "conversations.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute(
    '''
    CREATE TABLE IF NOT EXISTS conversations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        sender TEXT,
        message TEXT,
        reply TEXT,
        timestamp TEXT
    )
    '''
)

conn.commit()

# Chat section
st.subheader("Demo Chatbot")

user_message = st.text_input("Send Message")

if st.button("Send"):

    message = user_message.lower()

    reply = faq.get(
        message,
        "Sorry, I don't understand your question."
    )

    cursor.execute(
        '''
        INSERT INTO conversations (
            sender,
            message,
            reply,
            timestamp
        )
        VALUES (?, ?, ?, ?)
        ''',
        (
            "Demo User",
            message,
            reply,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
    )

    conn.commit()

    st.success(f"Bot Reply: {reply}")

# Logs
st.subheader("Conversation Logs")

df = pd.read_sql_query(
    "SELECT * FROM conversations ORDER BY id DESC",
    conn
)

st.dataframe(df, use_container_width=True)

# Stats
st.subheader("Statistics")

st.metric("Total Messages", len(df))
