import requests
querry = input("what news do you  want to read about? ")
api = "a48c7c3998ac4a55bff392782c5e5a47"
url = f"https://newsapi.org/v2/everything?q={querry}&from=2025-06-13&sortBy=publishedAt&apiKey={api}"
r = requests.get(url)
data = r.json()
articles = data["articles"]
for article in articles:
  print(article["title"],article["url"])