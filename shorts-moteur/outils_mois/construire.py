# Construit le JSON d'un Short à partir des temps de la voix composée et de la liste des scènes (une scène par phrase).
import json, sys
sys.path.insert(0, '/home/claude/janvier')
from aligner import toks
DECAL = 0.30   # la voix commence à 0,3 s dans la vidéo
AVANCE = 0.20  # chaque scène commence 0,2 s avant sa phrase
FIN = 1.8      # la dernière scène dure 1,8 s après la dernière phrase

class Ctx:
    def __init__(self, code):
        self.T = json.load(open(f'/home/claude/janvier/voix/{code}_temps.json'))
        n = len(self.T)
        self.deb = [0.0] + [self.T[k]['debut'] + DECAL - AVANCE for k in range(1, n)]
        self.fin = self.deb[1:] + [self.T[-1]['fin'] + DECAL + FIN]
    def mot(self, k, cle, defaut=0.4, decal=0.0):
        """temps (depuis le début de la scène k) du premier mot de la phrase k qui commence par cle"""
        c = ' '.join(toks(cle))
        for w in self.T[k]['mots']:
            t = ' '.join(w['tok'])
            if t.startswith(c) or (c and c in t.split()):
                return round(max(0.15, w['t'] + DECAL - self.deb[k] + decal), 2)
        print(f'  (mot « {cle} » non trouvé dans la phrase {k}, temps par défaut)')
        return round(max(0.15, self.T[k]['debut'] + DECAL - self.deb[k] + defaut), 2)

def resoudre(ctx, k, v):
    # ('m', 'mot', decalage) -> temps
    if isinstance(v, tuple) and v and v[0] == 'm':
        return ctx.mot(k, v[1], decal=(v[2] if len(v) > 2 else 0.0))
    if isinstance(v, dict): return {a: resoudre(ctx, k, b) for a, b in v.items()}
    if isinstance(v, list): return [resoudre(ctx, k, b) for b in v]
    return v

def construire(code, meta, scenes):
    ctx = Ctx(code)
    assert len(scenes) == len(ctx.T), f'{code}: {len(scenes)} scènes pour {len(ctx.T)} phrases'
    out = []
    for k, s in enumerate(scenes):
        s = resoudre(ctx, k, s)
        s['duree'] = round(ctx.fin[k] - ctx.deb[k], 2)
        if s['type'] == 'score':
            ats = [b['at'] for b in s.get('buts', [])] + ([s['marqueur']['at']] if 'marqueur' in s else [])
            if ats: s['finCurseur'] = round(max(s['finCurseur'], max(ats) + 0.5), 2)
        out.append(s)
    # rattrape les arrondis pour que la somme colle à la fin voulue
    spec = dict(meta); spec['scenes'] = out
    json.dump(spec, open(f'/home/claude/janvier/{code}.json', 'w'), ensure_ascii=False, indent=1)
    print(code, f'{sum(s["duree"] for s in out):.1f} s', len(out), 'scènes')
    return spec

def M(mot, decal=0.0): return ('m', mot, decal)
def E(nom, couleur, logo, drapeau=False, fond=None):
    e = {'nom': nom, 'couleur': couleur, 'ecusson': fond or [couleur], 'lettre': nom[0]}
    if logo: e['logo'] = logo
    if drapeau: e['drapeau'] = True
    return e
def EC(logo, couleurs=('bleu',), lettre='X'): return {'couleurs': list(couleurs), 'lettre': lettre, 'logo': logo}
def L(texte, couleur, at, taille=130, pop=False):
    d = {'texte': texte, 'couleur': couleur, 'at': at, 'taille': taille}
    if pop: d['pop'] = True
    return d
def tampon(texte, at, fond='or', texteC='fond'): return {'texte': texte, 'fond': fond, 'texteC': texteC, 'at': at}
