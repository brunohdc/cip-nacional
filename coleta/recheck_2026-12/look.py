import json,os,re,io,html,sys
from pypdf import PdfReader
N='/home/bruno/workspace/cip_site/coleta/recheck_2026-12'
def text_of(path):
    raw=open(path,'rb').read()
    if raw[:4]==b'%PDF':
        try: return '\n'.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(raw)).pages[:60])
        except Exception: return ''
    t=raw.decode('utf-8','ignore')
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t); t=re.sub(r'(?s)<(br|p|div|li|tr|h[1-6]|td)[^>]*>','\n',t); t=re.sub(r'(?s)<[^>]+>',' ',t)
    return '\n'.join(re.sub(r'[ \t]+',' ',l).strip() for l in html.unescape(t).split('\n') if l.strip())
R={r['url']:r for r in json.load(open(N+'/fetch_result.json'))}
pat=re.compile(sys.argv[2],re.I) if len(sys.argv)>2 else re.compile(r'R\$|\d+[,.]\d{2}')
for u in sys.argv[1].split('|'):
    r=R.get(u)
    if not r or r['status']!=200: print('!! sem fetch ok:',u, r and r['status']); continue
    t=text_of(os.path.join(N,'cache',r['key']+'.bin'))
    print('###',','.join(r['muns'])[:50],'|',u[:80],'| chars',len(t))
    hits=[l for l in t.split('\n') if pat.search(l)]
    for l in hits[:18]: print('  -',l[:220])
