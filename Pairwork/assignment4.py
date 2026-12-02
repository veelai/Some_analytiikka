import requests
import pandas as pd
from config import API_KEY, BASE_URL
 
query = "women esports, women gaming, female gamers, female esports players"
 
url = f"{BASE_URL}?apikey={API_KEY}&q={query}&language=en"
 
response = requests.get(url)
data = response.json()

articles = []
 
for article in data["results"]:
    articles.append({
        "title": article["title"],
        "description": article["description"]
    })


df = pd.DataFrame(articles)
print(df.head())

from textblob import TextBlob
 
def get_sentiment(text):
    score = TextBlob(str(text)).sentiment.polarity
 
    if score > 0:
        return "Positive"
    elif score < 0:
        return "Negative"
    else:
        return "Neutral"
 
df["sentiment"] = (
    df["title"] + " " + df["description"]
).apply(get_sentiment)
