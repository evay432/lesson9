import requests


r1 = requests.get("https://coinmarketcap.com/")
r_text = r1.text


d1 = "<div class=\"sc-fa25c04c-0 eAphWs\">"

d2 = "</div>"

price_text = r_text.split(d1)[1].split(d2)[0]

print(price_text)
s1 = "<span>$"
s2 = "</span>"

price = float(r_text.split(s1)[1].split(s2)[0].replace(',', ''))

print(price)
