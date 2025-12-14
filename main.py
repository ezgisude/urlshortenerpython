import pyshorteners

url = "https://cats.iku.edu.tr/portal"

s = pyshorteners.Shortener(timeout=10)

short_url = s.tinyurl.short(url)
print("Short URL:", short_url)
