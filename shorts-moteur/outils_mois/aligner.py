# Pour chaque phrase du texte, trouve ses deux lectures dans l'enregistrement et garde la meilleure.
import json, re, sys, difflib, unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    s=s.replace('-',' ').replace("'",' ')
    return re.findall(r"[a-z0-9]+",s)
NUM={'0':'zero','1':'un','2':'deux','3':'trois','4':'quatre','5':'cinq','6':'six','7':'sept','8':'huit','9':'neuf','10':'dix'}
def toks(s):
    out=[]
    for t in norm(s): out.append(NUM.get(t,t))
    return out
def run(code):
    T=json.load(open('/home/claude/janvier/textes.json'))[code]
    W=json.load(open(f'/home/claude/janvier/voix/{code}.json'))
    wt=[ (toks(w['w']) or [''])[0] if toks(w['w']) else '' for w in W]
    # liste à plat : chaque mot de whisper peut donner plusieurs tokens ; on garde un token par mot (le premier) + texte complet pour la comparaison
    wfull=[' '.join(toks(w['w'])) for w in W]
    res=[]
    for i,phr in enumerate(T):
        ref=' '.join(toks(phr)); n=len(ref.split())
        cands=[]
        for a in range(len(W)):
            for L in range(max(1,int(n*0.6)),int(n*1.5)+2):
                b=a+L
                if b>len(W): break
                hyp=' '.join(x for x in wfull[a:b] if x)
                sc=difflib.SequenceMatcher(None,hyp,ref).ratio()
                if sc>0.55: cands.append((sc,a,b))
        cands.sort(reverse=True); pris=[]
        for sc,a,b in cands:
            if all(b<=pa or a>=pb for _,pa,pb in pris): pris.append((sc,a,b))
            if len(pris)==2: break
        res.append({'i':i,'phrase':phr,'lectures':[{'score':round(sc,3),'debut':W[a]['s'],'fin':W[b-1]['e'],'texte':' '.join(w['w'] for w in W[a:b])} for sc,a,b in sorted(pris,key=lambda x:x[1])]})
    return res
if __name__=='__main__':
    code=sys.argv[1]; r=run(code)
    json.dump(r,open(f'/home/claude/janvier/voix/{code}_lectures.json','w'),ensure_ascii=False,indent=1)
    for x in r:
        print(x['i'], ' | '.join(f"{l['score']:.2f} {l['debut']:.1f}-{l['fin']:.1f} {l['texte']}" for l in x['lectures']))
