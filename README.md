# 🚀 CoinPulse

### Meme Coin Trend Prediction using Social Media Analytics

---

## 📌 Problem Statement

**Track 1: Crypto & Trend Intelligence**

**Meme Coin Trend Prediction using Social Media Analytics**

Build a system that analyzes social media trends and predicts potential growth of meme coins using real-time data.

### Requirements:

* Integrate APIs from platforms like Twitter (X), Reddit, or other social platforms
* Perform sentiment analysis and trend tracking
* Identify spikes in mentions, engagement, and hype cycles
* Predict potential upward/downward movement of meme coins
* Display insights using dashboards or alerts

### 🎯 Expected Outcome:

A predictive tool that helps identify trending meme coins based on social signals and analytics.

---

## 🏆 Hackathon Details

This project was developed during a **24-hour hackathon – Dev Hub 1.0** conducted at **VIT Chennai**.

👨‍💻 Built collaboratively with a teammate, focusing on real-time analytics, UI design, and prediction modeling under strict time constraints.

---

## 💡 Solution Overview

CoinPulse is a real-time crypto trend intelligence dashboard that:

* Fetches live YouTube data related to meme coins
* Uses Google Trends to analyze search interest
* Performs sentiment analysis using Natural Language Processing (NLP)
* Detects hype signals using keyword-based boosting
* Predicts whether a coin is:

  * 🔥 Trending Up
  * ⚠️ Moderate Trend
  * ❌ Not Trending

---

## 🧠 Features

* 📡 Real-time data fetching (YouTube API + Google Trends)
* 😊 Sentiment analysis using TextBlob
* 📊 Interactive visualizations:

  * Sentiment Trend
  * Score Trend
  * Confidence Trend
  * Google Trends
* 🔥 Keyword-based hype detection (pump, moon, breakout, etc.)
* 📢 AI-based prediction with explanation
* 📄 Sample YouTube video insights

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** Python
* **APIs:** YouTube Data API, Google Trends
* **Libraries:**

  * google-api-python-client
  * TextBlob
  * Matplotlib
  * NumPy

---

## 📊 How It Works

1. User enters a meme coin (e.g., DOGE, SHIBA, PEPE)
2. System fetches related YouTube video titles
3. Sentiment analysis is performed on titles
4. Google Trends data is collected
5. System calculates:

   * Sentiment Score
   * Engagement (mentions)
   * Keyword Boost
6. All signals are combined to generate a prediction

---

## 📈 Prediction Logic

The prediction is based on a combination of:

* Sentiment polarity
* Number of mentions
* Keyword hype signals
* Google Trends score

---

## 🚀 How to Run

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/CoinPulse.git
cd CoinPulse
pip install -r requirements.txt
streamlit run app.py
```

---

## 🎥 Demo

Demo video is available in the `assets/` folder.

---

## 📊 Presentation

Presentation (PPT) is available in the `docs/` folder.

---

## 🌟 Future Improvements

* Integrate Twitter (X) and Reddit APIs
* Use advanced ML models (LSTM / Transformers)
* Add real-time alerts for trending coins
* Improve prediction accuracy with historical data
* Mobile-friendly UI

---

## 👨‍💻 Contributors

* My Name – https://github.com/tanushri-e
* Teammate Name – https://github.com/Vaishali-Saravanan
---

## 🏁 Conclusion

CoinPulse demonstrates how social media signals can be leveraged to predict crypto trends and support smarter, data-driven investment decisions.

---

