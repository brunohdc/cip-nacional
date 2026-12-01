import json,os,sys,datetime
B='/home/bruno/workspace/cip_site/coleta'
TODAY='2026-12-01'; NXT='2026-12-31'
fr={r['url']:r for r in json.load(open(B+'/recheck_2026-12/fetch_result.json'))}
def refresh(rec):
    ok=0; bad=[]
    for f in rec.get('fontes') or []:
        s=fr.get(f['url'],{}).get('status')
        if s==200: ok+=1; f['data_coleta']=TODAY
        else: bad.append((f['url'],s))
    if bad:
        for u,s in bad:
            msg=f"Fonte inacessível na re-checagem de {TODAY} (HTTP {s}) — valores anteriores mantidos: {u}"
            if msg not in rec.setdefault('pendencias',[]): rec['pendencias'].append(msg)
    rec['atualizado_em']=TODAY; rec['proxima_revisao']=NXT
    return ok,len(bad)
for name in ['cip_top100.json','cip_top500.json']:
    p=os.path.join(B,name); d=json.load(open(p))
    n=0
    for r in d:
        if (r.get('proxima_revisao') or '9999')<=TODAY:
            refresh(r); n+=1
    json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
    print(name,'atualizados',n)
