# Assemble la meilleure lecture de chaque phrase (voix composée) et calcule les temps de chaque phrase et de chaque mot.
import json, sys, numpy as np, soundfile as sf
sys.path.insert(0,'/home/claude/janvier'); from aligner import toks
SR=48000; PAUSE=0.38
def choisir(code, forcer=None):
    L=json.load(open(f'/home/claude/janvier/voix/{code}_lectures.json')); W=json.load(open(f'/home/claude/janvier/voix/{code}.json'))
    x,_=sf.read(f'/home/claude/janvier/voix/{code}_48k.wav')
    morceaux=[]; t=0.0; infos=[]
    for k,ph in enumerate(L):
        lec=ph['lectures']
        if not lec: raise SystemExit(f'phrase {k} introuvable')
        best=max(l['score'] for l in lec)
        ok=[l for l in lec if l['score']>=best-0.02]
        if k==len(L)-1:
            q=[l for l in ok if '?' in l['texte']]; ok=q or ok
        l=min(ok,key=lambda l:l['fin']-l['debut'])
        if forcer and str(k) in forcer: l=lec[forcer[str(k)]]
        # marges sans mordre sur les mots voisins
        avant=[w['e'] for w in W if w['e']<=l['debut']+0.01]; apres=[w['s'] for w in W if w['s']>=l['fin']-0.01]
        a=max(l['debut']-0.15, (max(avant) if avant else 0)+0.02); b=min(l['fin']+0.28, (min(apres) if apres else 1e9)-0.02)
        seg=x[int(a*SR):int(b*SR)].copy(); n=int(.02*SR); seg[:n]*=np.linspace(0,1,n)[:,None]; seg[-n:]*=np.linspace(1,0,n)[:,None]
        mots=[{'w':w['w'],'t':round(t+(w['s']-a),2),'tok':toks(w['w'])} for w in W if w['s']>=l['debut']-0.01 and w['e']<=l['fin']+0.01]
        infos.append({'i':k,'debut':round(t+(l['debut']-a),2),'fin':round(t+(l['fin']-a),2),'prise':lec.index(l)+1,'texte':l['texte'],'mots':mots})
        morceaux.append(seg); t+=len(seg)/SR
        if k<len(L)-1: morceaux.append(np.zeros((int(PAUSE*SR),2))); t+=PAUSE
    v=np.concatenate(morceaux); sf.write(f'/home/claude/janvier/voix/{code}_compose.wav',v,SR,subtype='PCM_16')
    json.dump(infos,open(f'/home/claude/janvier/voix/{code}_temps.json','w'),ensure_ascii=False,indent=1)
    return infos, len(v)/SR
if __name__=='__main__':
    infos,d=choisir(sys.argv[1]); print(f'voix composée {d:.1f} s'); [print(i['i'],'prise',i['prise'],i['debut'],i['fin'],i['texte']) for i in infos]
