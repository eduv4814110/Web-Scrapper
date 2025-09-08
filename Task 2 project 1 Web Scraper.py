import requests
from bs4 import BeautifulSoup
import pandas as pd

# Step 1: Target website (demo site for scraping practice)
url = "http://quotes.toscrape.com"

# Step 2: Send GET request
url = "https://example.com"  # replace with your target website
response = requests.get(url)

if response.status_code == 200:
    print("Page fetched successfully")
else:
    print("Failed to retrieve the page")


# Step 3: Parse HTML with BeautifulSoup
soup = BeautifulSoup(response.text, "html.parser")

articles = soup.find_all("h2")  # find all h2 elements
for article in articles:
    print(article.text)


# Step 4: Extract data
data = []
quotes = soup.find_all("div", class_="quote")

for quote in quotes:
    text = quote.find("span", class_="text").get_text(strip=True)
    author = quote.find("small", class_="author").get_text(strip=True)
    tags = [tag.get_text(strip=True) for tag in quote.find_all("a", class_="tag")]
    
    data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })

# Step 5: Save to structured format (CSV)
df = pd.DataFrame(data)
df.to_csv("quotes.csv", index=False, encoding="utf-8")

print("Scraping completed! Data saved to 'quotes.csv'")
