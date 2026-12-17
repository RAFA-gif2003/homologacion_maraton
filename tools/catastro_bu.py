import re, sys, io, gzip, json, zipfile, urllib.request, urllib.parse, xml.etree.ElementTree as ET, traceback
X0,X1,Y0,Y1=716600,724200,4245200,4250700
log=[]
def get(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return urllib.request.urlopen(req,timeout=300).read()
try:
    atom=None
    for base in ('http://www.catastro.hacienda.gob.es/INSPIRE/buildings/03/ES.SDGC.bu.atom_03.xml','http://www.catastro.minhap.es/INSPIRE/buildings/03/ES.SDGC.bu.atom_03.xml'):
        try: atom=get(base).decode('utf8','replace'); log.append('atom ok '+base); break
        except Exception as e: log.append(f'atom fallo {base} {e}')
    urls=sorted(set(re.findall(r'https?://[^"<>]*03900[^"<>]*\.zip',atom)))
    log.append('urls '+repr(urls))
    u=urls[0]; p=urllib.parse.urlsplit(u); u=urllib.parse.urlunsplit((p.scheme,p.netloc,urllib.parse.quote(p.path),p.query,''))
    z=zipfile.ZipFile(io.BytesIO(get(u))); log.append('zip '+repr([(i.filename,i.file_size) for i in z.infolist()]))
    name=[n for n in z.namelist() if 'buildingpart' in n.lower()][0]
    n=0; k=0
    with z.open(name) as f, gzip.open('edificios/partes.jsonl.gz','wt') as out:
        for ev,el in ET.iterparse(f,events=('end',)):
            if not el.tag.endswith('}BuildingPart'): continue
            n+=1; fl=None; rings=[]
            for c in el.iter():
                t=c.tag.rsplit('}',1)[-1]
                if t=='numberOfFloorsAboveGround' and c.text: fl=int(c.text)
                elif t=='exterior':
                    for q in c.iter():
                        if q.tag.endswith('}posList') and q.text:
                            v=[float(a) for a in q.text.split()]
                            if v[0]>1e6: v=[w for i in range(0,len(v),2) for w in (v[i+1],v[i])]
                            rings.append([round(a,1) for a in v])
            el.clear()
            if fl and fl>0:
                for r in rings:
                    if X0<r[0]<X1 and Y0<r[1]<Y1: out.write(json.dumps([fl,r])+'\n'); k+=1
    log.append(f'partes {n} guardadas {k}')
except Exception:
    log.append(traceback.format_exc())
open('edificios/log.txt','w').write('\n'.join(log))
