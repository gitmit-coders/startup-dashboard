import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Startup Dashboard", layout="wide")

st.title("🔥 Snack Startup Dashboard")

# Load data
df = pd.read_csv("feedback.csv")

# Sidebar filter
st.sidebar.header("🔍 Filter Options")
item = st.sidebar.selectbox("Select Item", df["Item ordered"].unique())

filtered_df = df[df["Item ordered"] == item]

# Show data
st.subheader("📋 Customer Data")
st.write(filtered_df)

# Metrics
st.subheader("📊 Key Metrics")
col1, col2 = st.columns(2)

avg_rating = filtered_df["Rating"].mean()

col1.metric("⭐ Average Rating", round(avg_rating, 2))
col2.metric("🧾 Total Orders", len(filtered_df))

# Most popular item
st.subheader("🍟 Most Popular Item")
st.write(df["Item ordered"].value_counts())

# Price feedback
st.subheader("💰 Price Feedback")
st.write(df["Price feedback"].value_counts())

# Rating graph (SMALL + CENTER)
st.subheader("📊 Ratings Distribution")

fig, ax = plt.subplots(figsize=(4,3))  # size control
filtered_df["Rating"].value_counts().plot(kind='bar', ax=ax)

ax.set_title("Ratings Count")
ax.set_xlabel("Rating")
ax.set_ylabel("Count")

# Center align
col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.pyplot(fig)

# Simple sentiment
st.subheader("😊 Customer Feedback Insights")

positive_words = ["good", "tasty", "amazing", "nice", "love"]
negative_words = ["bad", "average", "salty", "worst"]

def simple_sentiment(text):
    text = str(text).lower()
    if any(word in text for word in positive_words):
        return "Positive 😊"
    elif any(word in text for word in negative_words):
        return "Negative 😡"
    else:
        return "Neutral 😐"

df["Sentiment"] = df["Taste feedback"].apply(simple_sentiment)

st.write(df[["Taste feedback", "Sentiment"]])

# Feedback link
st.markdown("👉 Give Feedback: https://docs.google.com/forms/d/e/1FAIpQLSc13gBT6phPz_Q-no5cyb07ePp8whLnIE4lSURcfUodPZUdGg/viewform?usp=publish-editor")

st.markdown("---")
st.markdown("Made by Amit Gupta | Data-Driven Startup Project 🚀")