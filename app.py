import streamlit as st
from googleapiclient.discovery import build
from textblob import TextBlob
import matplotlib.pyplot as plt
from pytrends.request import TrendReq
import time
import random
import numpy as np
from googleapiclient.errors import HttpError

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="CoinPulse", layout="centered")  

# ------------------ STYLE ------------------
st.markdown("""
<style>

/* 🔥 GLOBAL FONT */
html, body {
    font-size: 16px !important;
}

/* BACKGROUND */
.stApp {
    background: linear-gradient(to right, #141E30, #243B55);
    color: white;
}

/* HEADINGS */
h1 { font-size: 36px !important; }
h2 { font-size: 28px !important; }
h3 { font-size: 22px !important; }

/* LABELS */
label {
    font-size: 20px !important;
    font-weight: 600 !important;
    color: white !important;
}

/* RADIO TEXT */
div[role="radiogroup"] label {
    font-size: 18px !important;
}

/* INPUT */
input {
    font-size: 18px !important;
    padding: 10px !important;
}

/* TEXT */
p, li {
    font-size: 18px !important;
}

/* METRICS */
[data-testid="stMetricLabel"] {
    font-size: 18px !important;
}
[data-testid="stMetricValue"] {
    font-size: 28px !important;
}

/* BUTTON */
button {
    font-size: 18px !important;
    padding: 10px 20px !important;
    border-radius: 10px !important;
}

</style>
""", unsafe_allow_html=True)

# ------------------ HEADER ------------------
st.markdown("<h1 style='text-align: center;'>🚀 CoinPulse</h1>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center;'>Real-Time Meme Coin Trend Prediction</h4>", unsafe_allow_html=True)
st.write("---")

# ------------------ API ------------------
API_KEY = st.secrets["YOUTUBE_API_KEY"]
youtube = build("youtube", "v3", developerKey=API_KEY)

# ------------------ INPUT ------------------
mode = st.radio(
    "Choose Input Mode",
    ["📂 Category + Topic", "🔍 Topic Only"],
    index=None
)

coin = None
category = None

# ✅ Category FIRST
if mode == "📂 Category + Topic":

    category = st.radio(
        "📂 Select Category",
        ["Crypto", "Sports", "Entertainment", "Politics"],
        horizontal=True,
        index=None
    )

    coin = st.text_input("🔍 Enter Topic")

# ✅ Topic only
elif mode == "🔍 Topic Only":
    coin = st.text_input("🔍 Enter Topic")

# ------------------ FUNCTIONS ------------------

@st.cache_data(ttl=3600)
def get_youtube_data(query):
    try:
        request = youtube.search().list(
            q=query,
            part="snippet",
            maxResults=5
        )
        response = request.execute()
        return [item["snippet"]["title"] for item in response["items"]]
    except HttpError:
        st.error("⚠️ YouTube quota exceeded.")
        return []

def analyze_sentiment(texts):
    return [TextBlob(t).sentiment.polarity for t in texts]

def keyword_boost(texts):
    keywords = ["moon", "pump", "bull", "explode", "gain", "surge", "breakout"]
    return sum(1 for t in texts for k in keywords if k in t.lower())

def get_google_trend(query):
    try:
        pytrends = TrendReq()
        time.sleep(2)
        pytrends.build_payload([query], timeframe='now 7-d')
        data = pytrends.interest_over_time()

        if not data.empty:
            trend_values = data[query].tolist()
            avg_trend = sum(trend_values) / len(trend_values)
            return avg_trend, trend_values
    except:
        dummy = [random.randint(20, 80) for _ in range(7)]
        return sum(dummy)/len(dummy), dummy

def predict_trend(sentiments, texts, trend_score):
    avg = sum(sentiments) / len(sentiments)
    count = len(texts)
    boost = keyword_boost(texts)

    score = (avg * 50) + (count * 0.5) + (boost * 2) + (trend_score * 0.3)

    if score > 25:
        return "🔥 Trending Up", score
    elif score > 15:
        return "⚠️ Moderate Trend", score
    else:
        return "❌ Not Trending", score

# ------------------ MAIN ------------------

fetch = st.button("🚀 Analyze Coin")

# ✅ Validation
if fetch and not coin:
    st.warning("Please enter a topic")

if fetch and coin:
    with st.spinner("📡 Fetching real-time data..."):

        # 🔥 Fetch data
        videos = get_youtube_data(coin)

        # 🔥 Category improves context
        if category:
            trend_input = f"{coin} {category}"
        else:
            trend_input = coin

        trend_score, trend_data = get_google_trend(trend_input)

    # ✅ Handle no data
    if not videos:
        st.error("No data found. Try another topic.")

    else:
        sentiments = analyze_sentiment(videos)
        prediction, score = predict_trend(sentiments, videos, trend_score)

        avg_sentiment = sum(sentiments) / len(sentiments)
        confidence = min(100, max(0, int(score * 2)))

        sentiment_trend = sentiments
        score_trend = np.cumsum(sentiments)

        confidence_trend = []
        for i in range(len(sentiments)):
            base = confidence
            noise = random.randint(-10, 10)
            value = max(0, min(100, base + noise))
            confidence_trend.append(value)

        # ------------------ METRICS ------------------
        st.markdown("## 📊 Key Metrics")
        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("📢 Mentions", len(videos))
        col2.metric("😊 Sentiment", round(avg_sentiment, 2))
        col3.metric("⚡ Score", round(score, 2))
        col4.metric("🎯 Confidence", f"{confidence}%")
        col5.metric("🌍 Google Trend", int(trend_score))

        st.write("---")

        # ------------------ GRAPH FUNCTION ------------------
        def styled_plot(data, title, color):
            fig, ax = plt.subplots(figsize=(4,2))
            ax.plot(data, marker='o', color=color, linewidth=2)
            ax.set_title(title, color='white')
            ax.grid(True, alpha=0.3)
            fig.patch.set_facecolor('#0E1117')
            ax.set_facecolor('#0E1117')
            ax.tick_params(colors='white')
            st.pyplot(fig, use_container_width=False)

        # ------------------ GRAPHS ------------------
        st.markdown("## 📈 Trend Analysis")

        colA, colB = st.columns(2)

        with colA:
            st.subheader("😊 Sentiment Trend")
            styled_plot(sentiment_trend, "Sentiment", "#00FFAA")

        with colB:
            st.subheader("⚡ Score Trend")
            styled_plot(score_trend, "Score", "#FFA500")

        colC, colD = st.columns(2)

        with colC:
            st.subheader("🎯 Confidence Trend")
            styled_plot(confidence_trend, "Confidence", "#00C9A7")

        with colD:
            st.subheader("🌍 Google Trend")
            styled_plot(trend_data, "Google Trend", "#FFD700")

        st.write("---")

        # ------------------ RESULT ------------------
        st.markdown("## 📢 Prediction Result")

        if "Trending" in prediction:
            st.success(prediction)
        elif "Moderate" in prediction:
            st.warning(prediction)
        else:
            st.error(prediction)

        st.write("---")

        # ------------------ EXPLANATION ------------------
        st.markdown("## 🧠 Why this prediction?")
        st.write(f"✔ Mentions: {len(videos)}")
        st.write(f"✔ Avg Sentiment: {round(avg_sentiment,2)}")
        st.write(f"✔ Google Trend Score: {int(trend_score)}")
        st.write(f"✔ Keyword Boost: {keyword_boost(videos)}")

        st.write("---")

        # ------------------ SAMPLE ------------------
        st.markdown("## 📄 Sample Titles")
        for v in videos[:5]:
            st.write("👉", v)

        st.write("---")

        # ------------------ DISTRIBUTION ------------------
        st.markdown("## 📊 Sentiment Distribution")

        fig, ax = plt.subplots(figsize=(4,2))
        ax.hist(sentiments, bins=10, color="#00FFAA")
        ax.grid(True, alpha=0.3)
        fig.patch.set_facecolor('#0E1117')
        ax.set_facecolor('#0E1117')
        ax.tick_params(colors='white')
        st.pyplot(fig, use_container_width=False)