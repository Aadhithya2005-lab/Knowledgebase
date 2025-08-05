import requests
from bs4 import BeautifulSoup

def extract_website_text(url: str) -> str:
    soup = BeautifulSoup(requests.get(url).text, "html.parser")
    return "\n".join(p.get_text() for p in soup.find_all("p"))
