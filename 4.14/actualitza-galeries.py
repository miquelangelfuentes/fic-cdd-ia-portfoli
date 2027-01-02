"""Regenera les galeries de la versió 4.14 a partir dels registres i les exportacions revisades."""
import argparse, base64, csv, html, io, json, re, subprocess, sys
from pathlib import Path
from collections import defaultdict

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
changes = {}

def table(p):
    with (ROOT/p).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.reader(f))[1:]

def page(name):
    return (ROOT/name).read_bytes().decode()

def save(name, value):
    if page(name) != value:
        changes[ROOT/name] = value.encode()

def check(test, why):
    if not test:
        raise ValueError(why)

def gallery(name):
    mark = '<script id="data" type="application/json">'
    start, body = page(name).split(mark)
    raw, end = body.split('</script>',1)
    data = json.loads(raw)
    def finish():
        if data != json.loads(raw):
            new = json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
            save(name, start+mark+new+'</script>'+end)
    return data['rows'], finish

def key(r):
    return (r['type'],r['id'])

def inventories(urls):
    rows, finish = gallery('icones.html')
    old = {key(r):r for r in rows}
    updates = {}
    for m,d,i,slug,title,c,desc,status,u,path in table('seguiment/ICONES-LUCIDE.csv'):
        check(urls[m,int(d)] == u, f'Enllaç incorrecte de {slug}')
        src = 'seguiment/'+path
        serie = src.removesuffix('-'+slug+'.svg')+'.svg'
        row = dict(type='contingut',m=m,d=int(d),t=title,id=slug,src=src,alt=desc,desc=desc,
                   slide=u,color=c,original=src,serie=serie,license='seguiment/lucide/LICENSE.txt',msg=status+'.')
        updates[key(row)] = row
    for slug,state,*_ in table('seguiment/ICONES-LUCIDE-RETIRADES.csv'):
        k = ('retirades',slug)
        updates[k] = old.get(k,dict(type=k[0],id=slug,t=state))
    merge(rows,updates,{'contingut','retirades'})
    finish()
    rows,finish = gallery('imatges.html')
    old = {key(r):r for r in rows}
    updates = {}
    for m,d,state,_,pos,title,credit,uid,source,lic,note in table('4.14/imatges/fotografies.csv'):
        if state!='Vigent':
            continue
        k = ('unsplash',uid)
        row = old.get(k,{}).copy()
        if row.get('t')!=title or (row.get('m'),row.get('d'))!=(m,int(d)):
            row.update(alt=title,desc=title)
        row.update(type=k[0],id=uid,m=m,d=int(d),t=title,name=credit+' via Unsplash',
                   slide=urls[m,int(d)],original=source,license=lic,src='4.14/miniatures/unsplash/'+uid+'.webp')
        row['msg'] = {'Esquerra':'La fotografia apareix a l’esquerra de la diapositiva.',
                      'Dreta':'La fotografia apareix a la dreta de la diapositiva.',
                      'Centre':'La fotografia apareix al centre de la diapositiva.'}.get(pos,pos)
        if note.strip().startswith(('A la dreta','A l’esquerra','El crèdit')):
            row['msg']+=' '+note.strip()
        updates[k]=row
    for uid,credit,source in table('4.14/imatges/retirades.csv'):
        k=('retirades',uid)
        updates[k]=dict(type=k[0],id=uid,t=credit+' via Unsplash',original=source)
    groups=defaultdict(list)
    for m,d,kind,uid,title,desc,u,src in table('4.14/imatges/recursos.csv'):
        check(urls[m,int(d)]==u,f'Enllaç incorrecte de {uid}')
        groups[kind,uid].append((m,int(d),title,desc,u,src))
    for k,items in groups.items():
        row=old.get(k,{}).copy()
        preferred = next((v for v in items if v[4]==row.get('slide')),items[0])
        m,d,title,desc,u,src=preferred
        row.update(type=k[0],id=k[1],t=title,m=m,d=d,alt=desc,desc=desc,slide=u)
        if src:
            row['src']=src
        else:
            row.pop('src',None)
        row.pop('uses',None)
        if len(items)>1:
            row['uses']=[dict(d=v[1],url=v[4]) for v in items if v!=preferred]
        updates[k]=row
    merge(rows,updates,{'unsplash','captures','altres','retirades'})
    finish()

def merge(rows, updates, kinds):
    result=[]
    for row in rows:
        k=key(row)
        if k in updates:
            result.append(updates.pop(k))
        elif row['type'] not in kinds:
            result.append(row)
    rows[:]=result+list(updates.values())

def elements(items):
    for e in items:
        yield e
        yield from elements(e.get('elementGroup',{}).get('children',[]))

def text(e):
    return ''.join(t.get('textRun',{}).get('content','') for t in
                   e.get('shape',{}).get('text',{}).get('textElements',[])).strip()

def render(p,width):
    im=p.render(scale=1280/p.get_width()).to_pil().convert('RGB')
    if width!=1280:
        im=im.resize((width,width*9//16))
    buf=io.BytesIO()
    im.save(buf,format='WEBP',quality=90,method=2)
    return 'data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode()

def decks(src,urls,modules):
    import pypdfium2 as pdf
    selected=json.loads((src/'visible.json').read_text(encoding='utf-8-sig'))
    home=page('presentacions.html')
    for m,nums in selected.items():
        if not nums:
            continue
        check(m in modules,'Mòdul desconegut')
        data=json.loads((src/f'post{m}.json').read_text(encoding='utf-8-sig'))
        slides=data['slides']
        doc=pdf.PdfDocument(src/f'post{m}.pdf')
        file=f'4.14/presentacions/{m}.html'
        out=page(file)
        check(len(doc)==len(slides)==len(modules[m])==out.count('class="slide"'),f'Reviseu la numeració del {m}')
        for i,s in enumerate(slides,1):
            check(urls[m,i].endswith('#slide=id.'+s['objectId']),f'El mapa de {m} D{i} ha canviat')
        for n in sorted(set(nums)):
            check((m,n) in urls,'Número de diapositiva incorrecte')
            s=slides[n-1]
            es=list(elements(s['pageElements']))
            values=[text(e) for e in es if text(e) and not (text(e).isdigit() and e['transform'].get('translateX',0)>9500000)]
            body=html.escape('\n'.join(values))
            check(not re.search(r'@(?:insquercus|xtec)|notes_i|revisionId|contentUrl|drivesdk',body,re.I),f'Reviseu les dades visibles a {m} D{n}')
            start=out.index(f'<button type="button" class="slide" data-n="{n}"')
            end=out.index('</button>',start)
            card=out[start:end]
            check('data-url="'+urls[m,n]+'"' in card, f'Reviseu {m} D{n}')
            pg=doc[n-1]
            img=render(pg,1280)
            card=re.sub(r'data:image/webp;base64,[\w+/=]+',lambda _:img,card,count=1)
            card=re.sub(r'<span class="desc">.*?</span>',lambda _:'<span class="desc">'+body+'</span>',card,flags=re.S)
            if n==1:
                a=home.index(f'<article class="module" id="{m}">')
                b=home.index('</article>',a)
                thumb=render(pg,480)
                home=home[:a]+re.sub(r'data:image/webp;base64,[\w+/=]+',lambda _:thumb,home[a:b],count=1)+home[b:]
            else:
                titles=[(e.get('transform',{}).get('translateY',10000000),text(e)) for e in es
                        if len(text(e))>=4 and not re.fullmatch(r'[\d. ]+',text(e))]
                title=html.escape(min(titles,key=lambda v:v[0])[1].replace('\n',' ') if titles else f'Diapositiva {n}')
                card=re.sub(r'<span class="scene-title">.*?</span>',lambda _:'<span class="scene-title">'+title+'</span>',card,flags=re.S)
                card=re.sub(r'aria-label="Amplia D\d+\. [^"]*"',lambda _:f'aria-label="Amplia D{n}. {title}"',card)
            pg.close()
            out=out[:start]+card+out[end:]
        doc.close()
        save(file,out)
    save('presentacions.html',home)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--entrada',type=Path,help='Carpeta privada amb visible.json i les exportacions de Slides')
    parser.add_argument('--comprova',action='store_true',help='Detecta canvis sense escriure cap fitxer')
    args=parser.parse_args()
    urls={};modules=defaultdict(list)
    for m,d,oid,u,*_ in table('4.14/diapositives.csv'):
        check(u.endswith('#slide=id.'+oid),f'ID incorrecte a {m} D{d}')
        urls[m,int(d)]=u
        modules[m].append(int(d))
    inventories(urls)
    if args.entrada:
        decks(args.entrada,urls,modules)
    originals={p:p.read_bytes() for p in changes}
    for path in changes:
        print(path.relative_to(ROOT).as_posix())
    if args.comprova and changes:
        return 1
    try:
        for path,content in changes.items():
            path.write_bytes(content)
        subprocess.run([sys.executable,str(BASE/'comprova.py')],check=True)
    except BaseException:
        for path,content in originals.items():
            path.write_bytes(content)
        raise
    print(f'{len(changes)} pàgines actualitzades.')
    return 0

if __name__=='__main__':
    sys.exit(main())
