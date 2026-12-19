import urllib.request, os
os.makedirs('logo',exist_ok=True)
for n in ('1024x814','2048x1629'):
    u=f'https://mediamaratondealicante.com/wp-content/uploads/2026/11/LOGOTIPO-NEGATIVO-2027-{n}.png'
    try: open(f'logo/negativo_{n}.png','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read())
    except Exception as e: open(f'logo/negativo_{n}.txt','w').write(str(e))
