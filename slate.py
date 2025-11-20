import requests
from readability import Document
from bs4 import BeautifulSoup


url ="http://technode.com/2025/11/16/fund-at-first-pitch-finale-at-xin-summit-a-warm-child-focused-ai-interactive-fish-tank-for-early-education/"

html = requests.get(url, timeout=1).text
doc = Document(html)
article_html = doc.summary()

text = BeautifulSoup(article_html, "html.parser").get_text(separator="\n")
print("Text extracted using Readability is:", text)