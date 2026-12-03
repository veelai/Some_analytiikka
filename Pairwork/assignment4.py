import requests
from urllib.parse import quote
from textblob import TextBlob


from config import API_KEY
 
# query = "women esports, women gaming, female gamers, female esports players"
query = "girls gaming"

# News API URL  
url = f"https://newsdata.io/api/1/latest?apikey={API_KEY}&q={quote(query)}&language=en"

# Make the request
response = requests.get(url)

# Check if the HTTP request was succesful (status code 200 measn OK)
if response.status_code == 200:

# Convert the API response from JSON formast into Python dictionary
    data = response.json()

# Convert the 'title' from article in the 'articles' list
# If 'articles' key doesn't exist, use an empty list as default
    titles = [article['title'] for article in data.get('results', [])]

    print("\n--- Articles returned by API ---")

    for article in data.get('results', []):
        print(article['title'])
        print(article['link'])
        print()

else:
    # If the requsest failed, print the error code and the response text
    print(f"Error: {response.status_code}, Response: {response.text}")


    # By setting titles = [] (an empty list), we make sure the program doesn't crash.
    # Instead, it will just continue with empty list, meaning no titles to analyze
    titles = []

# Limites to first 15 titles
limited_titles = titles[:15]

# Sentiment analysis function
# #Define a function to analyze sentiment of a given text
def analyze_sentiment(text):
# Create a TextBlob object from the text
    analysis = TextBlob(text)
    
# Return the polarity score (a number between -1 and 1)
# -1 = very negative, 0 = neutral, +1 = very positive
    return analysis.sentiment.polarity

# List for categories
positive_titles = []
negative_titles = []
neutral_titles = []

# Analyze and categorize
for title in limited_titles:
    polarity = analyze_sentiment(title)
    if polarity > 0:
        positive_titles.append((title, polarity))
    elif polarity < 0:
        negative_titles.append((title, polarity))
    else:
        neutral_titles.append((title, polarity))

# Print results
print("\n--- Positive Titles ---")
for t, p in positive_titles:
    print(f"{t} | Polarity: {p}")

print("\n--- Negative Titles ---")
for t, p in negative_titles:
    print(f"{t} | Polarity: {p}")

print("\n--- Neutral Titles ---")
for t, p in neutral_titles:
    print(f"{t} | Polarity: {p}")

# Summary
print("\nSummary:")
print(f"Positive: {len(positive_titles)}")
print(f"Negative: {len(negative_titles)}")
print(f"Neutral: {len(neutral_titles)}")

#print(data)
