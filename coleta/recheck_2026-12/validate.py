import json,sys
from jsonschema import Draft7Validator
B='/home/bruno/workspace/cip_site/coleta'
sch=json.load(open(B+'/schema.json')); V=Draft7Validator(sch)
OPT=['isencoes','observacoes','descricao','ressalvas','pendencias','fontes','tabelas','base_legal','exercicio']
for name in ['cip_top100.json','cip_top500.json']:
    d=json.load(open(B+'/'+name))
    errs=[]
    for i,r in enumerate(d):
        for e in V.iter_errors(r):
            errs.append((i,r.get('municipio'),list(e.path),e.message[:150]))
    print(name,'erros',len(errs))
    for e in errs[:10]: print('  ',e)
    keys=set(k for r in d for k in r)
    miss={k:sum(1 for r in d if k not in r) for k in OPT if any(k not in r for r in d)}
    print('  faltando opcionais:',miss or 'nenhuma')
    print('  chaves extra:',sorted(keys-set(sch['properties'])))
