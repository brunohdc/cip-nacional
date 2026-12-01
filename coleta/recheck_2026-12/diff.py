import json,os,re,io,html,sys
from pypdf import PdfReader
NEW='/home/bruno/workspace/cip_site/coleta/recheck_2026-12'
OLD='/home/bruno/workspace/cip_collected/recheck_2026-11/cache'
def text_of(path):
    if not os.path.exists(path): return ''
    raw=open(path,'rb').read()
    if raw[:4]==b'%PDF':
        try:
            t='\n'.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(raw)).pages[:60])
            return t
        except Exception: return ''
    t=raw.decode('utf-8','ignore')
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t); t=re.sub(r'(?s)<[^>]+>',' ',t)
    return html.unescape(t)
def norm(s): return re.sub(r'\s+',' ',s).strip().lower()
def sh(s,n=40): return {s[i:i+n] for i in range(0,max(1,len(s)-n),n//2)}
R=json.load(open(NEW+'/fetch_result.json'))
changed=[];skip=0
for r in R:
    if r['status']!=200: continue
    oldp=os.path.join(OLD,r['key']+'.bin')
    if not os.path.exists(oldp): skip+=1; continue
    a=norm(text_of(os.path.join(NEW,'cache',r['key']+'.bin'))); b=norm(text_of(oldp))
    if a==b: continue
    sa,sb=sh(a),sh(b)
    sim=len(sa&sb)/max(1,len(sa|sb))
    changed.append({'url':r['url'],'muns':r['muns'],'len_old':len(b),'len_new':len(a),'sim':round(sim,3),'key':r['key']})
changed.sort(key=lambda x:x['sim'])
print('sem cache antigo:',skip,'| alteradas:',len(changed))
for c in changed: print(c['sim'],c['len_old'],'->',c['len_new'],c['url'][:90],'|',','.join(c['muns'])[:45])
json.dump(changed,open(NEW+'/changed.json','w'),ensure_ascii=False,indent=1)
