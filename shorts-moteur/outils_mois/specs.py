import sys
sys.path.insert(0, '/home/claude/janvier')
from construire import construire, M, E, EC, L, tampon

MIL = '#d6111e'; ROMA = '#f0bc42'; LIV = '#c8102e'
milan = E('MILAN', MIL, 'milan.png', fond=[MIL, 'noir'])
juve = E('JUVENTUS', 'blanc', 'juventus.png', fond=['noir', 'blanc'])
roma = E('ROMA', ROMA, 'roma.png', fond=['#8e1f2f', ROMA])
liverpool = E('LIVERPOOL', LIV, 'liverpool.png')
italie = E('ITALIE', 'bleu', 'italie.png', drapeau=True)

def stat(sur, logo, grand, sous, petit, compte=None):
    d = {'type': 'stat', 'surtitre': sur, 'sous': sous, 'petit': petit}
    if logo: d['ecusson'] = EC(logo)
    if compte is not None: d['compte'] = {'val': compte, 'suffixe': ''}
    else: d['grand'] = grand
    return d
def score(sur, e1, e2, fixe=None, buts=None, tp=None, maxMin=90, fin=None, marqueur=None, flash=None):
    d = {'type': 'score', 'surtitre': sur, 'e1': e1, 'e2': e2, 'maxMin': maxMin}
    if fixe: d['fixe'] = fixe
    if buts: d['buts'] = [{'equipe': q, 'minute': m, 'label': f"{m}'", 'buteur': b, 'at': at} for q, m, b, at in buts]
    if marqueur: d['marqueur'] = marqueur
    d['finCurseur'] = fin if fin is not None else 100
    if tp: d['tampon'] = tp
    if flash: d['flash'] = flash
    return d
def titre(sur, lignes, flash=None, eclats=False, top=None):
    d = {'type': 'titre', 'surtitre': sur, 'lignes': lignes}
    if flash: d['flash'] = flash
    if eclats: d['eclats'] = True
    if top: d['top'] = top
    return d
def acc(sur, lignes, flash=None): return {'type': 'accroche', 'surtitre': sur, 'lignes': lignes, **({'flash': flash} if flash else {})}
def joueur(prenom, nom, infos, maillot, stats=()): return {'type': 'joueur', 'prenom': prenom, 'nom': nom, 'infos': infos, 'maillot': maillot, 'stats': [{'v': v, 'l': l, 'at': at} for v, l, at in stats]}
def frise(sur, entete, etapes): return {'type': 'frise', 'surtitre': sur, 'entete': entete, 'etapes': [{'d': d, 't': t, 'c': c, 'at': at} for d, t, c, at in etapes]}
def cta(l1, l2, logo): return {'type': 'cta', 'ligne1': l1, 'ligne2': l2, 'ecusson': EC(logo)}

S = {}

# ------------------------------------------------------------------ 2 janvier : Ancelotti
S['01-02'] = ({
 'fichier': 'Short_Ancelotti', 'titre_youtube': "Carlo Ancelotti : 5 Ligues des champions, personne n'a fait mieux 🏆",
 'description': "Joueur du grand Milan de Sacchi, puis entraîneur le plus titré de l'histoire de la Ligue des champions : 2003 et 2007 avec Milan, 2014, 2022 et 2024 avec le Real. Le premier champion dans les cinq grands championnats, aujourd'hui sélectionneur du Brésil. #Ancelotti #Milan #RealMadrid #CalcioItaliano #LigueDesChampions",
 'sources': ["https://www.uefa.com/news/0275-15407684c988-5b733e851bf5-1000--champions-league-coach-records/", "https://www.acmilan.com/en/club/palmares/1988-89-champions-league", "https://uefa.com/uefachampionsleague/news/0252-0cda61cb655b-8e86a2f7c22b-1000--1989-90-rijkaard-seals-milan-triumph", "https://tg24.sky.it/sport/approfondimenti/carlo-ancelotti-foto", "https://www.goal.com/it/notizie/ancelotti-alla-juventus-una-scintilla-mai-scattata/h24qx2rn28pr19fn5smve3bmw", "https://www.ksl.com/article/50396860", "https://www.cbf.com.br/selecao-brasileira/noticias/noticias-selecao-masculina/a/carlo-ancelotti-e-o-novo-tecnico-da-selecao-brasileira", "https://espndeportes.espn.com/futbol/mundial/nota/_/id/16710616/ancelotti-renovo-contrato-brasil-hasta-2030", "https://www.cbssports.com/soccer/news/brazil-norway-live-updates-world-cup-2026-score-result/live/", "https://www.beinsports.com/en-us/soccer/fifa-world-cup-2026/articles/ancelotti-stays-in-brazil-after-losing-in-the-round-of-16-and-being-eliminated-from-the-fifa-world-cup-2026-2026-07-06", "https://en.wikipedia.org/wiki/Carlo_Ancelotti"]
}, [
 acc('LIGUE DES CHAMPIONS', [L('5', 'or', M('5'), 180, True), L('LIGUES DES CHAMPIONS', 'blanc', M('ligues'), 110), L('RECORD', 'rouge', M('personne'), 140)]),
 joueur('CARLO', 'ANCELOTTI', 'JOUEUR PUIS ENTRAÎNEUR', {'couleur': MIL, 'manches': MIL, 'motif': 'rayures', 'rayure': 'noir', 'col': 'noir', 'logo': 'milan.png'}),
 frise('SA CARRIÈRE DE JOUEUR', 'JOUEUR', [('PARME', '1ER CLUB', 'jaune', M('parme')), ('ROMA', '2E CLUB', ROMA, M('roma')), ('MILAN', 'AVEC SACCHI', MIL, M('milan'))]),
 stat('COUPE DES CLUBS CHAMPIONS', 'milan.png', '1989 · 1990', "2 COUPES D'EUROPE", 'COMME JOUEUR'),
 titre('REGGIANA · SERIE B', [L('ENTRAÎNEUR', 'blanc', 0.25, 150), L('MONTÉE EN SERIE A', 'or', M('monter'), 120)]),
 stat('JUVENTUS · 1999-2001', 'juventus.png', '2 FOIS 2E', 'EN SERIE A', 'PUIS IL EST RENVOYÉ'),
 score('FINALE C1 · 28 MAI 2003', milan, juve, fixe=[0, 0], maxMin=120, fin=1.8, tp=tampon('3-2 AUX TIRS AU BUT', M('2003'))),
 score('FINALE C1 · 25 MAI 2005 · ISTANBUL', milan, liverpool, fixe=[3, 3], maxMin=120, fin=2.0, tp=tampon('PERDUE AUX TIRS AU BUT', M('perd'), 'rouge', 'blanc')),
 score('FINALE C1 · 23 MAI 2007 · ATHÈNES', milan, liverpool, buts=[(1, 45, 'Inzaghi', M('bat')), (1, 82, 'Inzaghi ', M('bat', 0.5)), (2, 89, 'Kuyt', M('bat', 1.0))], fin=M('bat', 1.4)),
 frise('CHAMPION PARTOUT', 'CHAMPION', [('ANGLETERRE', 'CHELSEA · 2010', '#5b8def', M('angleterre')), ('FRANCE', 'PARIS · 2013', 'bleu', M('france')), ('ALLEMAGNE', 'BAYERN · 2017', 'rouge', M('allemagne')), ('ESPAGNE', 'REAL · 2022', 'blanc', M('espagne'))]),
 stat('UNE PREMIÈRE', None, '5 SUR 5', 'GRANDS CHAMPIONNATS', 'PREMIER À LE FAIRE'),
 stat('LIGUE DES CHAMPIONS', 'real-madrid.png', '3 C1', 'AVEC LE REAL', '2014 · 2022 · 2024'),
 stat('MAI 2025', 'bresil.png', 'BRÉSIL', 'SÉLECTIONNEUR', 'NOMMÉ LE 12 MAI 2025'),
 score('MONDIAL 2026 · 8E DE FINALE', E('NORVÈGE', 'rouge', 'norvege.png', True), E('BRÉSIL', 'jaune', 'bresil.png', True), fixe=[2, 1], fin=1.5, tp=tampon('ÉLIMINÉ', M('elimine'), 'rouge', 'blanc')),
 stat('AUJOURD\'HUI', 'bresil.png', '2030', 'FIN DE CONTRAT', 'AVEC LE BRÉSIL'),
 cta('LE PLUS GRAND', 'COACH ITALIEN ?', 'milan.png'),
])

# ------------------------------------------------------------------ 6 janvier : Tonali
newcastle = E('NEWCASTLE', 'blanc', 'newcastle.png', fond=['noir', 'blanc'])
S['01-06'] = ({
 'fichier': 'Short_Tonali', 'titre_youtube': "Sandro Tonali : 10 mois de suspension, puis 100 millions 💰",
 'description': "Débuts à 17 ans à Brescia, le « nouveau Pirlo » devient champion d'Italie avec son Milan, puis joueur italien le plus cher de l'histoire à Newcastle. Dix mois de suspension pour paris, un retour gagnant à Wembley, et cet été un transfert record à Tottenham. #Tonali #Milan #Tottenham #CalcioItaliano #Italie",
 'sources': ["https://sport.sky.it/calcio/2018/11/09/sandro-tonali-chi-e", "https://www.goal.com/en/news/sandro-tonali-the-new-pirlo-taking-italian-football-by-storm/1iwriq7dtawsi1tn3vfgt75tae", "https://sport.sky.it/calcio/serie-b/2019/05/01/brescia-festa-promozione-corini-donnarumma", "https://www.goal.com/en/news/ac-milan-confirm-10m-loan-move-for-tonali/p0xzticqxiqy1nqgsz6i2wth7", "https://www.acmilan.com/en/news/articles/serie-a/2022-05-22/ac-milan-win-the-scudetto", "https://www.skysports.com/football/news/11678/12906819/sandro-tonali-to-newcastle-magpies-announce-55m-signing-of-ac-milan-midfielder", "https://www.nbcsports.com/soccer/news/sandro-tonali-banned-for-10-months-over-breaking-betting-rules", "https://www.aljazeera.com/sports/2023/10/26/italian-fa-bans-tonali-from-football-for-10-months-for-betting-offences", "https://nbcsports.com/soccer/news/league-cup-final-recap-liverpool-vs-newcastle-analysis-video-highlights-player-ratings", "https://www.skysports.com/football/news/23827/13526666/italy-miss-out-on-third-world-cup-in-a-row-after-penalties-defeat-to-bosn", "https://www.skysports.com/football/news/13559730/sandro-tonali-tottenham-sign-italy-midfielder-in-club-record-lb100m-deal-from-newcastle", "https://africa.espn.com/football/story/_/id/49246543/sandro-tonali-completes-record-transfer-tottenham-newcastle-united"]
}, [
 acc('SON HISTOIRE', [L('10 MOIS', 'rouge', M('dix'), 170, True), L('SANS JOUER', 'blanc', M('sans'), 130), L('100 M£', 'or', M('100'), 160)]),
 joueur('SANDRO', 'TONALI', 'MILIEU · ITALIE', {'couleur': '#1d4fa0', 'manches': '#1d4fa0', 'col': 'blanc'}),
 titre('BRESCIA · SERIE B · 2017', [L('17 ANS', 'or', M('17'), 170, True), L('1ER MATCH PRO', 'blanc', M('serie'), 130)]),
 titre('SON SURNOM', [L('LE NOUVEAU', 'blanc', M('nouveau'), 140), L('PIRLO', 'or', M('pirlo'), 190, True)]),
 titre('BRESCIA · MAI 2019', [L('MONTÉE', 'blanc', M('monter'), 160), L('EN SERIE A', 'or', M('serie'), 150, True)]),
 stat('SEPTEMBRE 2020', 'milan.png', 'MILAN', 'SON CLUB DE CŒUR', 'DEPUIS QU\'IL EST PETIT'),
 titre('22 MAI 2022', [L('CHAMPION', 'blanc', M('champion'), 170), L("D'ITALIE", MIL, M('italie'), 170, True)], flash=M('champion'), eclats=True),
 stat('JUILLET 2023', 'newcastle.png', '55 M£', 'RECORD ITALIEN', 'NEWCASTLE'),
 titre('OCTOBRE 2023', [L('TOUT', 'blanc', M('tout'), 170), L("S'ARRÊTE", 'rouge', M('arrete'), 170, True)]),
 stat('PARIS SUR DES MATCHS', 'newcastle.png', '10 MOIS', 'DE SUSPENSION', 'MATCHS DU MILAN AUSSI'),
 titre('ÉTÉ 2024', [L('PAS', 'blanc', 0.2, 150), L("D'EURO", 'rouge', M('euro'), 170, True)]),
 score('COUPE DE LA LIGUE · 16 MARS 2025', newcastle, liverpool, fixe=[2, 1], fin=1.5, tp=tampon('TROPHÉE À WEMBLEY', M('wembley'))),
 score('BARRAGES · MARS 2026', E('BOSNIE', '#5b8def', 'bosnie.png', True), italie, fixe=[1, 1], maxMin=120, fin=2.0, tp=tampon('ITALIE ÉLIMINÉE', M('eliminee'), 'rouge', 'blanc')),
 stat('JUILLET 2026', 'tottenham.png', '100 M£', 'RECORD DU CLUB', 'TOTTENHAM'),
 cta('MEILLEUR MILIEU', "D'EUROPE ?", 'tottenham.png'),
])

# ------------------------------------------------------------------ 9 janvier : Totti
S['01-09'] = ({
 'fichier': 'Short_Totti', 'titre_youtube': "Totti : un seul club, 307 buts et un non au Real Madrid 💛❤️",
 'description': "Débuts à 16 ans, capitaine à 22, le cucchiaio de l'Euro 2000, le scudetto 2001, le refus du Real Madrid et le titre mondial moins de cinq mois après une fracture. 786 matchs et 307 buts avec la Roma, son seul club. #Totti #Roma #SerieA #CalcioItaliano #Italie",
 'sources': ["https://sport.sky.it/calcio/serie-a/2021/03/28/totti-esordio-serie-a-roma", "https://sport.sky.it/calcio/2014/09/04/roma_totti_20_anni_gol_serie_a", "https://asroma.com/en/news/61851/on-this-day-francesco-tottis-first-game-as-club-captain", "https://sport.sky.it/calcio/2017/06/28/accadde-oggi-29-giugno-totti-cucchiaio-olanda-euro-2000", "http://news.bbc.co.uk/sport2/hi/football/europe/1393556.stm", "https://si.com/soccer/2018/02/14/roma-legend-totti-reveals-why-he-turned-down-move-real-madrid-back-2004", "https://theguardian.com/football/2006/feb/20/europeanfootball.sport1", "https://gazzetta.it/Dream_Cup/Primo_Piano/2007/07_Luglio/Roma_07.shtml", "https://espn.com/soccer/report/_/gameId/403664", "https://skysports.com/football/news/11854/10896879/roma-3-2-genoa-francesco-totti-bids-emotional-farewell-as-roma-claim-last-gasp-win", "https://bbc.com/sport/football/40065179", "https://gazzetta.it/Calcio/Serie-A/Roma/08-09-2026/totti-roma-nazionale-maxima-basket-le-sue-parole.shtml"]
}, [
 acc('AS ROMA · 1993-2017', [L('1 SEUL CLUB', 'blanc', M('un'), 150), L('NON', 'rouge', M('nom'), 190, True), L('AU REAL MADRID', 'or', M('real'), 120)]),
 joueur('FRANCESCO', 'TOTTI', 'DÉBUTS LE 28 MARS 1993', {'couleur': '#8e1f2f', 'manches': '#8e1f2f', 'col': ROMA, 'logo': 'roma.png'}, [(16, 'ANS À SES DÉBUTS', M('16'))]),
 score('SERIE A · 4 SEPTEMBRE 1994', roma, E('FOGGIA', 'blanc', None, fond=['rouge', 'noir']), fixe=[1, 1], fin=1.6, tp=tampon('1ER BUT EN SERIE A', M('foggia'))),
 stat('AS ROMA · 1998-2017', 'roma.png', 'CAPITAINE', 'À 22 ANS', "JUSQU'EN 2017"),
 score('EURO 2000 · DEMI-FINALE', italie, E('PAYS-BAS', 'orange', 'pays-bas.png', True), fixe=[0, 0], maxMin=120, fin=2.0, tp=tampon('LE CUCCHIAIO', M('fameux'))),
 score('17 JUIN 2001 · SCUDETTO', roma, E('PARME', 'jaune', 'parma.png'), fixe=[3, 1], fin=1.6, marqueur={'minute': 19, 'at': M('marque'), 'couleur': 'or'}, tp=tampon("CHAMPIONS D'ITALIE", M('champion'))),
 stat('MERCATO 2004', 'real-madrid.png', 'NON', 'AU REAL MADRID', 'IL RESTE À ROME'),
 score('19 FÉVRIER 2006', roma, E('EMPOLI', '#5b8def', 'empoli.png'), fixe=[1, 0], fin=1.0, tp=tampon('PÉRONÉ CASSÉ', M('casse'), 'rouge', 'blanc')),
 titre('9 JUILLET 2006 · BERLIN', [L('CHAMPION', 'blanc', M('champion'), 170), L('DU MONDE', 'or', M('du'), 170, True)], flash=M('champion'), eclats=True),
 stat('SOULIER D\'OR 2007', 'roma.png', None, 'BUTS EN SERIE A', 'MEILLEUR BUTEUR D\'EUROPE', compte=26),
 score('DERBY · 11 JANVIER 2015', roma, E('LAZIO', 'bleu_ciel', 'lazio.png'), fixe=[2, 2], fin=1.5, tp=tampon('DOUBLÉ ET SELFIE', M('selfie'))),
 score('28 MAI 2017 · ADIEUX', roma, E('GENOA', 'rouge', 'genoa.png'), fixe=[3, 2], fin=1.6, tp=tampon('À 40 ANS', M('40'))),
 stat('AVEC LA ROMA', 'roma.png', None, 'MATCHS', '307 BUTS · UN SEUL CLUB', compte=786),
 stat('SERIE A', 'roma.png', None, 'BUTS EN SERIE A', '2E DERRIÈRE PIOLA (274)', compte=250),
 stat("AUJOURD'HUI", 'roma.png', 'AUCUN', 'RÔLE À LA ROMA', 'DEPUIS 2019'),
 cta('LE PLUS GRAND', 'DE LA ROMA ?', 'roma.png'),
])

# ------------------------------------------------------------------ 13 janvier : Ranieri
S['01-13'] = ({
 'fichier': 'Short_Ranieri', 'titre_youtube': "Ranieri : 1 chance sur 5000, et Leicester champion d'Angleterre 🦊",
 'description': "Huit saisons de joueur à Catanzaro, Cagliari de la Serie C à la Serie A, le « Tinkerman » de Chelsea, le titre raté de deux points avec la Roma, puis le miracle de Leicester en 2016 à 5000 contre 1. L'histoire de Claudio Ranieri. #Ranieri #Leicester #Roma #CalcioItaliano #PremierLeague",
 'sources': ["https://lcfc.com/news/1664758/leicesters-201516-title-win-in-numbers", "https://www.skysports.com/football/news/10283289/leicester-city-201516-premier-league-season-review", "https://sport.sky.it/calcio/serie-a/claudio-ranieri-ritiro-carriera", "https://acffiorentina.com/en/palmares/coppa-italia-1995-1996", "https://www.goal.com/it/notizie/roma-sampdoria-1-2-doppietta-pazzini-lacrime-mexes/k49i3z6sfb731fp60g6edd88l", "https://www.skysports.com/football/news/13952/9564946/euro-qualifiers-claudio-ranieri-sacked-after-greece-lose-to-faroe-islands", "https://www.itv.com/news/2016-05-02/chelsea-comeback-against-spurs-hands-leicester-title-win", "https://www.thenationalnews.com/sport/football/final-2015-16-premier-league-table-1.212836", "https://www.skysports.com/football/news/11712/10779162/claudio-ranieri-sacked-by-leicester-city-a-timeline-of-his-reign", "https://global.espn.com/football/story/_/id/37837925/claudio-ranieri-takes-cagliari-back-serie-via-playoff", "https://football-italia.net/serie-a-atalanta-2-1-roma-dea-secure-champions/", "https://www.ilfattoquotidiano.it/2026/12/15/ranieri-dimissioni-figc-galliani-dignita/8603570/", "https://www.calcioefinanza.it/2026/12/14/ranieri-dimissioni-club-italia-galliani-figc/"]
}, [
 acc('PREMIER LEAGUE · 2015-16', [L('1 CHANCE', 'blanc', M('une'), 150), L('SUR 5000', 'or', M('5000'), 170, True), L('LEICESTER', '#5b8def', M('leichester'), 130)]),
 joueur('CLAUDIO', 'RANIERI', 'ENTRAÎNEUR ITALIEN', {'couleur': '#1d4fa0', 'manches': '#1d4fa0', 'col': 'blanc', 'logo': 'leicester.png'}),
 titre('CATANZARO · 1974-1982', [L('JOUEUR', 'blanc', M('joueur'), 150), L('8 SAISONS', 'or', M('huit'), 170, True)]),
 frise('CAGLIARI · 1988-1990', 'DOUBLE MONTÉE', [('SERIE C', 'CHAMPION', 'blanc', M('caliari')), ('SERIE B', 'MONTÉE', 'or', M('serie', 0.6)), ('SERIE A', 'EN 2 ANS', 'rouge', M('deux'))]),
 stat('18 MAI 1996', 'fiorentina.png', "COUPE D'ITALIE", 'FIORENTINA', 'FINALE CONTRE L\'ATALANTA'),
 stat('CHELSEA · 2000-2004', 'chelsea.png', 'TINKERMAN', 'SON SURNOM', 'IL CHANGE TOUT LE TEMPS'),
 stat('SERIE A · 2009-10', 'roma.png', '2 POINTS', "DERRIÈRE L'INTER", 'TITRE RATÉ AVEC LA ROMA'),
 score('14 NOVEMBRE 2014', E('GRÈCE', 'bleu_ciel', 'grece.png', True), E('ÎLES FÉROÉ', 'blanc', None, fond=['blanc', 'rouge']), fixe=[0, 1], fin=1.5, tp=tampon('RENVOYÉ', M('renvoye'), 'rouge', 'blanc')),
 stat('13 JUILLET 2015', 'leicester.png', 'LEICESTER', 'NOUVEL ENTRAÎNEUR', 'CONTRAT DE 3 ANS'),
 titre('2 MAI 2016', [L('CHAMPION', 'blanc', M('champion'), 170), L("D'ANGLETERRE", 'or', M('angleterre'), 150, True)], flash=M('champion'), eclats=True),
 stat('PREMIER LEAGUE 2015-16', 'leicester.png', None, 'POINTS', '10 DE PLUS QU\'ARSENAL', compte=81),
 titre('23 FÉVRIER 2017', [L('RENVOYÉ', 'rouge', M('renvoye'), 170, True), L('MOINS D\'UN AN APRÈS', 'blanc', 0.3, 110)]),
 score('BARRAGES SERIE B · 11 JUIN 2023', E('BARI', 'blanc', None, fond=['rouge', 'blanc']), E('CAGLIARI', 'rouge', 'cagliari.png'), fixe=[0, 1], fin=1.2, tp=tampon('RETOUR EN SERIE A', M('serie'))),
 stat('ROMA · 2024-25', 'roma.png', None, 'SANS DÉFAITE', 'MATCHS DE SERIE A', compte=19),
 stat('14 DÉCEMBRE 2026', 'italie.png', 'DÉMISSION', 'DE LA NAZIONALE', 'DIRECTEUR TECHNIQUE'),
 cta('PLUS GRAND EXPLOIT', "D'UN COACH ITALIEN ?", 'leicester.png'),
])

# ------------------------------------------------------------------ 16 janvier : Del Piero
S['01-16'] = ({
 'fichier': 'Short_Del_Piero', 'titre_youtube': "Del Piero : 290 buts, et il est resté en Serie B ⚪⚫",
 'description': "Arrivé à 18 ans à Turin, Alessandro Del Piero gagne la Ligue des champions et l'Intercontinentale en 1996, revient d'une grave blessure, marque en demi-finale du Mondial 2006, puis reste avec la Juve en Serie B. 290 buts et 705 matchs, deux records du club. #DelPiero #Juventus #SerieA #CalcioItaliano #Italie",
 'sources': ["https://sport.sky.it/calcio/serie-a/2020/04/03/del-piero-carriera", "https://www.ilpost.it/2024/11/09/del-piero-compleanno-primi-anni-carriera/", "https://www.uefa.com/uefachampionsleague/news/01ff-0e7e6ec28d07-2dc589e0556e-1000--1995-96-afc-ajax-1-1-juventus-juve-win-4-2-on-pens-report/", "https://www.juventus.com/it/club/la-storia/la-juve-in-cima-al-mondo", "https://www.espn.com/soccer/match/_/gameId/191978", "https://www.dfb.de/en/data-center/fifa-world-cup/2006-in-germany/final/italy-france-52", "https://sport.sky.it/calcio/2015/09/22/juventus-frosinone-la-gara-dei-200-gol-di-del-piero", "https://sport.sky.it/calcio/2008/12/24/del_piero_re_del_gol", "https://www.goal.com/en/news/juventus-all-time-top-scorers-del-piero-dybala/blt36f785a86f706f6c", "https://www.uefa.com/news/0201-0e7ef2a2d845-c003e1634937-1000--next-stop-sydney-for-del-piero", "https://www.skysports.com/football/news/11095/9445356/indian-super-league-alessandro-del-piero-to-play-for-delhi-dynamos-franchise"]
}, [
 acc('JUVENTUS · RECORD', [L('290', 'or', M('290'), 190, True), L('BUTS', 'blanc', M('buts'), 150), L('PERSONNE MIEUX', 'blanc', M('personne'), 110)]),
 joueur('ALESSANDRO', 'DEL PIERO', 'ARRIVÉ DE PADOUE EN 1993', {'couleur': 'blanc', 'manches': 'blanc', 'motif': 'rayures', 'rayure': 'noir', 'col': 'noir', 'logo': 'juventus.png'}, [(18, 'ANS', M('18'))]),
 score('FINALE C1 · 22 MAI 1996 · ROME', E('AJAX', 'rouge', 'ajax.png'), juve, fixe=[1, 1], maxMin=120, fin=1.8, tp=tampon('4-2 AUX TIRS AU BUT', M('contre'))),
 score('INTERCONTINENTALE · 26 NOV. 1996', juve, E('RIVER PLATE', 'blanc', None, fond=['blanc', 'rouge']), fixe=[1, 0], fin=1.6, tp=tampon('BUT DE DEL PIERO', M('marque'))),
 titre('8 NOVEMBRE 1998 · UDINE', [L('LE GENOU', 'blanc', M('jeu'), 160), L('LÂCHE', 'rouge', M('lache'), 180, True)]),
 titre('1998-1999', [L('DES MOIS', 'blanc', M('mois'), 160), L('SANS JOUER', 'or', M('revenir'), 150)]),
 score('MONDIAL · DEMI-FINALE · 4 JUIL. 2006', E('ALLEMAGNE', 'blanc', 'allemagne.png', True), italie, buts=[(2, 119, 'Grosso', M('2', -0.6)), (2, 120, 'Del Piero', M('2', 0.1))], maxMin=120, fin=M('2', 0.6)),
 score('FINALE · 9 JUILLET 2006', italie, E('FRANCE', 'blanc', 'france.png', True), fixe=[1, 1], maxMin=120, fin=1.5, tp=tampon('5-3 AUX TIRS AU BUT', M('reussit'))),
 stat('SERIE B · 2006-07', 'juventus.png', 'IL RESTE', 'EN SERIE B', 'CHAMPION DU MONDE'),
 stat('SERIE B · 2006-07', 'juventus.png', None, 'BUTS', 'MEILLEUR BUTEUR', compte=20),
 stat('SERIE A · 2007-08', 'juventus.png', None, 'BUTS', 'MEILLEUR BUTEUR', compte=21),
 stat('RECORD DU CLUB', 'juventus.png', None, 'MATCHS', 'AVEC LA JUVENTUS', compte=705),
 frise('APRÈS LA JUVE', 'LE VOYAGE', [('2012', 'SYDNEY', 'bleu_ciel', M('sydney')), ('2014', 'DELHI', 'orange', M('inde'))]),
 titre("AUJOURD'HUI", [L('CONSULTANT', 'or', M('consultant'), 160, True), L('À LA TÉLÉ', 'blanc', M('tele'), 140)]),
 cta('LE PLUS GRAND', 'DE LA JUVE ?', 'juventus.png'),
])

# ------------------------------------------------------------------ 20 janvier : Hellas Verona 1985
HV = '#f5c518'
verona = E('VERONA', HV, 'hellas-verona.png', fond=['#1d3f8f', HV])
S['01-20'] = ({
 'fichier': 'Short_Hellas_Verona_1985', 'titre_youtube': "Hellas Verona 1985 : le scudetto le plus fou de l'histoire 💛💙",
 'description': "Il y a 42 ans jour pour jour, le Hellas Verona d'Osvaldo Bagnoli faisait 0-0 à Naples sur la route d'un titre historique : victoire contre le Napoli de Maradona, contre la Juve, arbitres tirés au sort, scudetto à Bergame le 12 mai 1985. Le seul de l'histoire du club. #HellasVerona #Scudetto #SerieA #CalcioItaliano #Bagnoli",
 'sources': ["https://www.goal.com/it/notizie/verona-bagnoli-scudetto-1984-85/1di3fmjc5msbd1cgotpyly6by6", "https://larena.it/rubriche/approfondimenti/scudetto-hellas-verona-1984-1985-1.10699834", "https://cnn.com/2025/05/23/sport/hellas-verona-1984-85-serie-a-italy-spt-intl", "https://www.gazzetta.it/Calcio/Serie-A/Verona/11-05-2025/scudetto-al-verona-nel-1985-la-festa-al-bentegodi.shtml", "https://archivio.unita.news/assets/main/1985/01/22/page_015.pdf", "https://www.goal.com/it/notizie/elkjaer-nella-leggenda-della-serie-a-il-goal-senza-scarpa-in/ly44c5y01ojg1a2aiwv3rwbyi", "https://guerinsportivo.it/news/il-cuoio/2025/10/24-8476338/verona-juventus_e_quel_derby_italiano_in_coppa_dei_campioni", "https://www.ansa.it/sito/notizie/sport/calcio/2026/07/17/addio-a-osvaldo-bagnoli-allenatore-dello-scudetto-del-verona-dell85_3bba6cf7-2d6f-4d91-801a-5b70408ded26.html", "https://sport.sky.it/calcio/serie-a/2026/07/17/osvaldo-bagnoli-morto", "https://www.gazzetta.it/Calcio/Serie-A/Verona/11-05-2026/puscasiu-retrocessione-colpa-nostra-hellas-verona-il-piano-per-tornare-in-a.shtml"]
}, [
 acc('SERIE A · 1984-85', [L('PETIT CLUB', 'blanc', M('petit'), 150), L('CHAMPION', 'or', M('champion'), 180, True), L("D'ITALIE", 'bleu', M('italie'), 140)]),
 stat('SAISON 1984-85', 'hellas-verona.png', 'HELLAS', 'VERONA', 'LE MIRACLE DE 1985'),
 joueur('OSVALDO', 'BAGNOLI', "L'ENTRAÎNEUR DU TITRE", {'couleur': '#1d3f8f', 'manches': '#1d3f8f', 'col': HV, 'logo': 'hellas-verona.png'}),
 titre('1983 · 1984', [L('2 FINALES', 'blanc', M('deux'), 160), L('PERDUES', 'rouge', M('finales'), 170, True)]),
 score('1RE JOURNÉE · 16 SEPT. 1984', verona, E('NAPOLI', 'bleu_ciel', 'napoli.png'), fixe=[3, 1], fin=1.5, tp=tampon('LE NAPOLI DE MARADONA', M('maradona'))),
 score('14 OCTOBRE 1984', verona, juve, fixe=[2, 0], fin=1.5, tp=tampon('ELKJÆR SANS CHAUSSURE', M('elgger'))),
 titre('UNE SEULE FOIS', [L('ARBITRES', 'blanc', M('arbitres'), 160), L('TIRÉS AU SORT', 'or', M('tires'), 150, True)]),
 score('20 JANVIER 1985 · NAPLES', E('NAPOLI', 'bleu_ciel', 'napoli.png'), verona, fixe=[0, 0], fin=2.0, tp=tampon('PLUS DE 80 000 FANS', M('80'))),
 score('12 MAI 1985 · BERGAME', E('ATALANTA', 'bleu', 'atalanta.png'), verona, fixe=[1, 1], fin=1.5, tp=tampon('CHAMPION !', M('champion')), flash=M('champion')),
 stat('BILAN · 30 MATCHS', 'hellas-verona.png', '2 DÉFAITES', '+4 SUR LE TORINO', '43 POINTS'),
 titre('1985', [L('SEUL', 'blanc', M('seul'), 160), L('SCUDETTO', 'or', M('coup'), 180, True), L('DU CLUB', 'blanc', M('club'), 130)], eclats=True, flash=M('coup')),
 score('COUPE DES CHAMPIONS · 1985', juve, verona, fixe=[2, 0], fin=1.5, tp=tampon('ÉLIMINÉ', M('elimine'), 'rouge', 'blanc')),
 titre('23 FÉVRIER 1991', [L('FAILLITE', 'rouge', M('fait'), 180, True)]),
 stat('17 JUILLET 2026', 'hellas-verona.png', 'BAGNOLI', 'NOUS QUITTE', 'À 91 ANS'),
 stat("AUJOURD'HUI", 'hellas-verona.png', 'SERIE B', 'SAISON 2026-27', 'RELÉGUÉ EN 2026'),
 cta('UN PETIT CLUB', 'CHAMPION ?', 'hellas-verona.png'),
])

# ------------------------------------------------------------------ 23 janvier : Gigi Riva
CAG = '#c8102e'
cagliari = E('CAGLIARI', CAG, 'cagliari.png', fond=[CAG, '#1d3f8f'])
S['01-23'] = ({
 'fichier': 'Short_Gigi_Riva', 'titre_youtube': "Gigi Riva : 35 buts avec l'Italie, record jamais battu ⚡",
 'description': "Orphelin, arrivé à 19 ans en Sardaigne, deux jambes cassées, champion d'Europe 1968, buteur du match du siècle contre l'Allemagne, et le seul scudetto de l'histoire de Cagliari en 1970. Gigi Riva nous a quittés le 22 janvier 2024 ; son record de 35 buts avec l'Italie tient toujours. #GigiRiva #Cagliari #Italie #CalcioItaliano #RomboDiTuono",
 'sources': ["https://figc.it/en/fans/news/happy-birthday-to-roar-of-thunder-gigi-riva-lsdzdpc7", "https://sport.sky.it/calcio/2014/11/05/compleanno_gigi_riva_70_anni", "https://fifa.com/en/news/articles/gigi-riva-italy-cagliari-dies-passes-away", "https://bbc.com/sport/football/68064258", "https://uefa.com/uefaeuro/history/news/0253-0d7bd1acf91a-9eeb61ade2f6-1000--riva-return-inspires-italy-triumph-in-1968", "https://sport.sky.it/calcio/2010/04/08/cagliari_festa_scudetto_40_anni_riva", "https://fifa.com/en/tournaments/mens/worldcup/articles/italy-germany-mexico-1970", "https://guerinsportivo.it/news/calcio/2016/10/13-1143155/gigi_riva_brera_e_il_boia_del_prater", "https://cagliaricalcio.com/news/per-sempre-gigi-riva", "https://reuters.com/sports/soccer/record-italy-goalscorer-gigi-riva-dies-aged-79-2024-01-22", "https://sport.sky.it/calcio/serie-a/2024/01/22/gigi-riva-morto"]
}, [
 acc('NAZIONALE · RECORD', [L('35 BUTS', 'or', M('35'), 180, True), L('AVEC L\'ITALIE', 'blanc', M('italie'), 130), L('JAMAIS BATTU', 'bleu', M('personne'), 130)]),
 joueur('GIGI', 'RIVA', 'NÉ EN 1944 · LAC MAJEUR', {'couleur': '#1d3f8f', 'manches': '#1d3f8f', 'motif': 'rayures', 'rayure': CAG, 'col': 'blanc', 'logo': 'cagliari.png'}),
 stat('1963 · SERIE B', 'cagliari.png', 'CAGLIARI', 'À 19 ANS', 'EN SARDAIGNE'),
 titre('CAGLIARI · 1964', [L('MONTÉE', 'blanc', M('monte'), 160), L('EN SERIE A', 'or', M('serie'), 160, True)]),
 titre('27 MARS 1967', [L('JAMBE GAUCHE', 'blanc', M('jambe'), 150), L('CASSÉE', 'rouge', M('casse'), 180, True)]),
 score('EURO · FINALE · 10 JUIN 1968', italie, E('YOUGOSLAVIE', 'blanc', None, fond=['bleu', 'rouge']), buts=[(1, 12, 'Riva', M('marque')), (1, 31, 'Anastasi', M('marque', 0.7))], fin=M('marque', 1.2), tp=tampon("CHAMPIONS D'EUROPE", M('championne'))),
 score('12 AVRIL 1970 · SCUDETTO', cagliari, E('BARI', 'blanc', None, fond=['rouge', 'blanc']), fixe=[2, 0], fin=1.5, tp=tampon('SEUL TITRE DU CLUB', M('scudetto')), flash=M('scudetto')),
 stat('SERIE A · 1969-70', 'cagliari.png', '3E FOIS', 'MEILLEUR BUTEUR', '21 BUTS'),
 score('MONDIAL 1970 · 17 JUIN', italie, E('RFA', 'blanc', 'allemagne.png', True), fixe=[4, 3], maxMin=120, fin=1.6, marqueur={'minute': 104, 'at': M('marque'), 'couleur': 'or'}, tp=tampon('BUT DE RIVA À LA 104E', M('siecle'))),
 titre('31 OCTOBRE 1970 · VIENNE', [L('JAMBE DROITE', 'blanc', M('jambe'), 150), L('CASSÉE', 'rouge', M('casse'), 180, True)]),
 stat('FIDÈLE À LA SARDAIGNE', 'juventus.png', 'NON', 'À LA JUVENTUS', 'IL RESTE À CAGLIARI'),
 stat('RECORD DU CLUB', 'cagliari.png', None, 'BUTS', 'AVEC CAGLIARI', compte=208),
 titre('1990-2013 · NAZIONALE', [L('TEAM MANAGER', 'blanc', M('accompagne'), 140), L('CHAMPION 2006', 'or', M('2006'), 150, True)]),
 titre('22 JANVIER 2024', [L('GIGI RIVA', 'blanc', M('quitte'), 160), L('1944 - 2024', 'or', M('79'), 140)]),
 cta('QUI BATTRA', 'SON RECORD ?', 'italie.png'),
])

# ------------------------------------------------------------------ 27 janvier : Buffon
S['01-27'] = ({
 'fichier': 'Short_Buffon', 'titre_youtube': "Buffon : 176 sélections, 10 scudettos… et jamais de Ligue des champions 🧤",
 'description': "Débuts à 17 ans contre le Milan de Baggio et Weah, gardien le plus cher du monde en 2001, champion du monde 2006, fidèle à la Juve en Serie B, 974 minutes sans encaisser. Gianluigi Buffon fête ses 49 ans le 28 janvier. #Buffon #Juventus #Parma #CalcioItaliano #Italie",
 'sources': ["https://legaseriea.it/serie-a/news/31-anni-fa-buffon-debuttava-in-serie-a", "https://goal.com/it/notizie/parma-milan-1995-25-anni-fa-lesordio-da-urlo-in-serie-a-di-buffon/sondg02rmit01nktpm4lwgfvg", "https://sport.sky.it/calcio/2008/11/15/la_scheda_di_gianluigi_buffon", "https://football-italia.net/on-this-day-juventus-sign-buffon", "https://tg24.sky.it/sport/approfondimenti/gianluigi-buffon", "https://www.bbc.com/sport/football/66378584", "https://www.theguardian.com/football/2023/aug/02/gianluigi-buffon-retires-at-age-45-italy-parma-juventus-psg", "https://www.theguardian.com/football/2016/mar/20/torino-juventus-serie-a-match-report-gianluigi-buffon-record", "https://www.reuters.com/sports/soccer/italian-keeper-buffon-hangs-up-gloves-after-28-years-2023-08-02", "https://sport.sky.it/calcio/nazionale/2026/04/02/buffon-dimissioni-capo-delegazione-nazionale-italia", "https://www.repubblica.it/sport/calcio/2026/12/30/news/buffon_podcast_studio_diploma-425836200", "https://www.ilpost.it/2026/12/30/gianluigi-buffon-calcio-nazionale-diploma"]
}, [
 acc('DEUX RECORDS', [L('176', 'or', M('176'), 180, True), L('SÉLECTIONS', 'blanc', M('selections'), 130), L('657 EN SERIE A', 'bleu', M('657'), 130)]),
 joueur('GIANLUIGI', 'BUFFON', 'NÉ LE 28 JANVIER 1978', {'couleur': 'jaune', 'manches': 'jaune', 'col': '#1d3f8f', 'logo': 'parma.png'}, [(49, 'ANS DEMAIN', M('49'))]),
 score('SERIE A · 19 NOVEMBRE 1995', E('PARME', 'jaune', 'parma.png'), milan, fixe=[0, 0], fin=1.5, tp=tampon('1ER MATCH À 17 ANS', M('17'))),
 stat('12 MAI 1999 · MOSCOU', 'parma.png', 'COUPE UEFA', 'AVEC PARME', '3-0 CONTRE MARSEILLE'),
 stat('JUILLET 2001', 'juventus.png', '52 M€', 'RECORD', 'POUR UN GARDIEN'),
 titre('MONDIAL 2006', [L('2 BUTS', 'or', M('deux'), 170, True), L('EN 7 MATCHS', 'blanc', M('sept'), 140), L('CHAMPION', 'bleu', M('champion'), 150)], flash=M('champion')),
 stat('SERIE B · 2006-07', 'juventus.png', 'IL RESTE', 'EN SERIE B', 'CHAMPION DU MONDE'),
 stat('AVEC LA JUVENTUS', 'juventus.png', None, 'SCUDETTOS', 'RECORD', compte=10),
 frise('LIGUE DES CHAMPIONS', '3 FINALES PERDUES', [('2003', 'CONTRE MILAN', 'rouge', M('trois')), ('2015', 'CONTRE LE BARÇA', 'rouge', M('finales')), ('2017', 'CONTRE LE REAL', 'rouge', M('defaites'))]),
 stat('20 MARS 2016', 'juventus.png', None, 'MINUTES', 'SANS ENCAISSER', compte=974),
 stat('2021-2023', 'parma.png', 'PARME', 'SON DERNIER CLUB', 'LÀ OÙ TOUT A COMMENCÉ'),
 titre('2 AOÛT 2023', [L('FIN', 'blanc', M('arrete'), 170), L('À 45 ANS', 'or', M('45'), 170, True)]),
 stat('AOÛT 2023', 'italie.png', 'NAZIONALE', 'CHEF DE DÉLÉGATION', "DE L'ITALIE"),
 score('BARRAGES · 31 MARS 2026', E('BOSNIE', '#5b8def', 'bosnie.png', True), italie, fixe=[1, 1], maxMin=120, fin=1.5, tp=tampon('IL DÉMISSIONNE', M('demissionne'), 'rouge', 'blanc')),
 titre("AUJOURD'HUI", [L('RETOUR', 'blanc', M('retourne'), 160), L("À L'ÉCOLE", 'or', M('ecole'), 170, True)]),
 cta('LE PLUS GRAND', 'GARDIEN ?', 'juventus.png'),
])

# ------------------------------------------------------------------ 30 janvier : Immobile
LAZ = '#87c1e8'
S['01-30'] = ({
 'fichier': 'Short_Immobile', 'titre_youtube': "Ciro Immobile : l'échec à Dortmund, puis 36 buts et le Soulier d'or 🦅",
 'description': "Meilleur buteur de Serie A avec le Torino, raté à Dortmund et à Séville, Ciro Immobile renaît à la Lazio : 36 buts en 2020, le Soulier d'or, l'Euro 2021 et 207 buts, record du club. Il a annoncé sa retraite le 14 août 2026. #Immobile #Lazio #SerieA #CalcioItaliano #Italie",
 'sources': ["https://www.sportmediaset.mediaset.it/calcio/ciro-immobile-si-ritira-l-annuncio-dell-addio-al-calcio-sui-canali-social-del-paris-fc_115455218-202602k.shtml", "https://espndeportes.espn.com/futbol/italia/nota/_/id/7237610/immobile-del-fracaso-en-alemania-y-espana-a-ser-el-rey-de-europa", "https://www.tuttomercatoweb.com/serie-a/immobile-ritira-351-gol-capocannoniere-italiano-serie-2263162", "https://www.nbcsports.com/soccer/news/borussia-dortmund-sends-ciro-immobile-to-sevilla-on-loan", "https://www.skysports.com/football/news/11834/10514537/lazio-sign-sevilla-striker-ciro-immobile", "https://www.tuttosport.com/news/calcio/serie-a/2026/08/14-150546940/immobile_dice_addio_al_calcio_ho_dato_tutto_i_numeri_da_record_di_una_leggenda_italiana", "https://www.uefa.com/uefaeuro/history/news/026a-127f324b5d41-792d51bf431d-1000--turkey-0-3-italy-azzurri-begin-with-a-bang/", "https://sport.sky.it/calciomercato/2025/07/10/bologna-immobile-calciomercato-news", "https://www.calciomercato.com/liste/bologna-immobile-fuori-per-infortunio-nel-primo-tempo-contro-la-roma-le-sue-condizioni/bltb66c47505d506f06", "https://www.agi.it/sport/news/2026-02-01/calcio-ciro-immobile-al-paris-fc-35383951/"]
}, [
 acc('SERIE A · RECORD', [L('36 BUTS', 'or', M('36'), 180, True), L('EN UNE SAISON', 'blanc', M('saison'), 130), L('RECORD ÉGALÉ', 'bleu', M('egale'), 130)]),
 joueur('CIRO', 'IMMOBILE', 'FORMÉ À LA JUVENTUS', {'couleur': LAZ, 'manches': LAZ, 'col': 'blanc', 'logo': 'lazio.png'}),
 titre('PESCARA · 2011-12', [L('28 BUTS', 'or', M('28'), 180, True), L('MONTÉE EN SERIE A', 'blanc', M('monte'), 120)]),
 stat('TORINO · 2013-14', 'torino.png', '22 BUTS', 'MEILLEUR BUTEUR', 'DE SERIE A'),
 stat('DORTMUND · 2014-15', 'dortmund.png', '3 BUTS', 'EN BUNDESLIGA', "C'EST L'ÉCHEC"),
 stat('SÉVILLE · 2015', 'seville.png', 'ÉCHEC', 'EN ESPAGNE', 'RETOUR AU TORINO'),
 stat('JUILLET 2016', 'lazio.png', 'LAZIO', 'NOUVEAU DÉPART', 'À ROME'),
 stat('SAISON 2019-20', 'lazio.png', None, 'BUTS EN SERIE A', "SOULIER D'OR EUROPÉEN", compte=36),
 score('EURO · 11 JUIN 2021', E('TURQUIE', 'rouge', 'turquie.png', True), italie, fixe=[0, 3], fin=1.6, tp=tampon("CHAMPIONS D'EUROPE", M('champion'))),
 stat('SERIE A', 'lazio.png', '4 FOIS', 'MEILLEUR BUTEUR', '2014 · 2018 · 2020 · 2022'),
 stat('RECORD DU CLUB', 'lazio.png', None, 'BUTS', 'AVEC LA LAZIO', compte=207),
 titre('2024-25 · TURQUIE', [L('BESIKTAS', 'blanc', M('part'), 170, True)]),
 stat('BOLOGNE · 2025-26', 'bologna.png', '0 BUT', 'EN 9 MATCHS', 'BLESSÉ AU 1ER MATCH'),
 stat('FÉVRIER 2026', 'paris-fc.png', 'PARIS FC', 'DERNIÈRE AVENTURE', 'LIGUE 1'),
 titre('14 AOÛT 2026', [L('RETRAITE', 'or', M('retraite'), 180, True), L('À 36 ANS', 'blanc', M('36'), 150)]),
 cta('MEILLEUR BUTEUR', 'ITALIEN EN 10 ANS ?', 'lazio.png'),
])

if __name__ == '__main__':
    codes = sys.argv[1:] or list(S)
    for c in codes:
        meta, scenes = S[c]; construire(c, meta, scenes)
