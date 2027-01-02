import urllib.request, ssl, re

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Inserisci un URL: ')
page = urllib.request.urlopen(url, context=ctx)
html = page.read().decode()

all_links = re.findall(r'href="[^"]+"', html)
absolute_links = re.findall(r'href="http[s]?://[^"]+"', html)
print('Link trovati:', len(all_links))
print('Assoluti (http/https):', len(absolute_links))
print('Relativi o interni:', len(all_links) - len(absolute_links))
