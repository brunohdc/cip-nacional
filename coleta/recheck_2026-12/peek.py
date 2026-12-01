import json,os,re,io,html,sys
from pypdf import PdfReader
N='/home/bruno/workspace/cip_site/coleta/recheck_2026-12'
def text_of(path):
    raw=open(path,'rb').read()
    if raw[:4]==b'%PDF':
        try: return '\n'.join((p.extract_text() or '') for p in PdfReader(io.BytesIO(raw)).pages[:40])
        except Exception: return ''
    t=raw.decode('utf-8','ignore')
    t=re.sub(r'(?is)<(script|style).*?</\1>',' ',t); t=re.sub(r'(?s)<(br|p|div|li|tr|h[1-6])[^>]*>','\n',t); t=re.sub(r'(?s)<[^>]+>',' ',t)
    t=html.unescape(t)
    return '\n'.join(re.sub(r'[ \t]+',' ',l).strip() for l in t.split('\n') if l.strip())
ch=json.load(open(N+'/changed.json'))
only=sys.argv[1].split(',') if len(sys.argv)>1 else None
for c in ch:
    if only and not any(m.split('/')[0] in only for m in c['muns']): continue
    t=text_of(os.path.join(N,'cache',c['key']+'.bin'))
    hits=[l for l in t.split('\n') if re.search(r'(ilumina|cosip|cip\b|tip\b|teip)',l,re.I) and re.search(r'\d',l)]
    print('#'*12,','.join(c['muns'])[:60],'|',c['url'][:80])
    # year histogram
    yrs=sorted(set(re.findall(r'\b(20[12]\d)\b',t)))
    print('anos:',','.join(yrs[-8:]))
    for l in hits[:12]: print('  -',l[:230])
