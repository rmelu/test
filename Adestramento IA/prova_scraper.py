import requests
from bs4 import BeautifulSoup

url = "https://python.org"
html = requests.get(url).text
soup = BeautifulSoup(html, "html.parser")

titolo = soup.find("title").text
print(soup.prettify())

print(titolo)


#questo serve per leggere un sito web 