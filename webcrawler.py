from bs4 import BeautifulSoup
import requests, sys
sys.stdout.reconfigure(encoding='utf-8')


source = requests.get('')
soup = BeautifulSoup(source.text, "html.parser")
price = soup.find_all("span",string=lambda s:s and "₦" in s)
print(price.text.strip())
