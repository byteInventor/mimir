import httpx
from bs4 import BeautifulSoup
import trafilatura


def load_url(url: str):
    html = httpx.get(url, timeout=30).text
    extracted = trafilatura.extract(html) or ""
    soup = BeautifulSoup(html, 'html.parser')
    title = soup.title.string.strip() if soup.title and soup.title.string else url
    return [{"text": extracted, "url": url, "title": title, "source_type": "url"}]  # TODO recursive crawling
