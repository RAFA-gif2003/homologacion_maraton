import re, os, urllib.request, urllib.parse, traceback
log=[]; os.makedirs('logo',exist_ok=True)
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
try:
    base='https://mediamaratondealicante.com/'
    h=get(base).decode('utf8','replace'); open('logo/home.html','w').write(h)
    urls=re.findall(r'''(?:src|href|content|data-src|srcset)=["']([^"' ]+\.(?:png|svg|webp|jpe?g))''',h,re.I)
    seen=[]
    for u in urls:
        u=urllib.parse.urljoin(base,u)
        if u not in seen: seen.append(u)
    log.append(f'{len(seen)} imagenes')
    pri=[u for u in seen if re.search('logo|icon|marca|brand',u,re.I)]+[u for u in seen if not re.search('logo|icon|marca|brand',u,re.I)]
    for i,u in enumerate(pri[:40]):
        try:
            b=get(u); fn=f"{i:02d}_"+re.sub(r'[^A-Za-z0-9._-]','_',u.rsplit('/',1)[-1])[-60:]
            if len(b)<3_000_000: open('logo/'+fn,'wb').write(b)
            log.append(f'{fn} {len(b)} {u}')
        except Exception as e: log.append(f'fallo {u} {e}')
except Exception: log.append(traceback.format_exc())
open('logo/log.txt','w').write('\n'.join(log))
