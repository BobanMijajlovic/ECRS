"""Make the readable HTML page of a section description (doc/sekcije/<section>.md).

    python3 doc/sekcije/md2html.py doc/sekcije/<section>.sr.md <out>/index.html "<title>"
    python3 doc/sekcije/md2html.py doc/sekcije/<section>.md <out>/en.html "<title>"

Bold board names on a `Decided: … Drawn: …` (`Odlučeno: … Nacrtano: …`) line become links to that
board on the canvas. `.sr.md` is the Serbian page, index.html of the artifact; each page links to the other.
"""
import re, sys, html

src, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
SR = src.endswith('.sr.md')
OTHER = ('en.html', 'English') if SR else ('index.html', 'Srpski')
CANVAS = 'https://claude.ai/artifact/9ZaMBtk4scUwAGrF52Q5sV'
# Board title as written in the text -> board file on the canvas.
BOARDS = {
    'Novi artikal · barkod počinje sa 21': 'S9-Artikal-BarkodVaga.dc.html',
    'Prodaja · artikal na kg bez mase': 'S9-Prodaja-Masa.dc.html',
    'Podešavanja artikala': 'S9-Artikli-Podesavanja.dc.html',
    'Izmena artikla': 'S9-Artikal-Izmena.dc.html',
    'Novi artikal': 'S9-Artikal.dc.html',
    'Nova kategorija': 'S9-Artikli-NovaKategorija.dc.html',
    'Kategorije': 'S9-Artikli-Kategorije.dc.html',
    'Jedinice mere': 'S9-Artikli-Jedinice.dc.html',
    'Etikete sa vage': 'S9-Artikli-Vaga.dc.html',
    'Uvoz artikala': 'S9-Artikli-UvozGreske.dc.html',
    'Artikli': 'S9-Artikli.dc.html',
    'Kasiri': 'S9-Kasiri.dc.html',
    'Kasiri · nova kasa': 'S9-Kasiri-Nova.dc.html',
    'Kasiri · jedini menadžer je neaktivan': 'S9-Kasiri-Neaktivan.dc.html',
    'Kasir': 'S9-Kasir.dc.html',
    'Prijava kasira': 'S9-Prijava.dc.html',
    'Klijenti': 'S9-Klijenti.dc.html',
    'Izmena klijenta': 'S9-Klijenti-Izmena.dc.html',
    'Izmena klijenta · dodat na kasi, bez računa': 'S9-Klijenti-Brisanje.dc.html',
    'Izmena klijenta · dodat na kasi, bez računa · potvrda brisanja': 'S9-Klijenti-BrisanjePotvrda.dc.html',
    'Izmena klijenta · strano lice (30)': 'S9-Klijenti-IzmenaStrano.dc.html',
    'Izmena klijenta · budžetski korisnik (12)': 'S9-Klijenti-IzmenaBudzet.dc.html',
    'Novi klijent · ista strana, prazna': 'S9-Klijenti-Novi.dc.html',
    'PC-Klijenti': 'PC-Klijenti.dc.html',
    'Izmena kartice · bez plaćanja': 'S9-Klijenti-KarticaSlobodna.dc.html',
    'Izmena kartice · korišćena za plaćanje': 'S9-Klijenti-KarticaKoriscena.dc.html',
    'Naplata': 'S9-Naplata.dc.html',
    'Naplata · Korporativna kartica': 'S9-Naplata-Korporativna.dc.html',
    'Podaci predračuna': 'S9-Predracun-Podaci.dc.html',
    'Računi · SVE · ПП izabran': 'S9-Racuni.dc.html',
    'Računi · tab Promet': 'S9-Racuni-Promet.dc.html',
    'Računi · Promet · KOPIJA: potvrda': 'S9-Racuni-Kopija-Potvrda.dc.html',
    'Računi · tab Refundacije': 'S9-Racuni-Refundacije.dc.html',
    'Računi · tab Avansi · АП izabran': 'S9-Racuni-AvansiAP.dc.html',
    'Računi · tab Avansi · АР izabran': 'S9-Racuni-AvansiAR.dc.html',
    'Računi · tab Kopije': 'S9-Racuni-Kopije.dc.html',
    'Računi · tab Predračuni': 'S9-Racuni-TabPredracuni.dc.html',
    'Računi · tab Obuka': 'S9-Racuni-Obuka.dc.html',
    'Računi · SVE · lista perioda otvorena': 'S9-Racuni-PeriodLista.dc.html',
    'Računi · SVE · pretraga PIB-a': 'S9-Racuni-Pretraga.dc.html',
    'Računi · SVE · pretraga bez rezultata': 'S9-Racuni-PretragaBezRezultata.dc.html',
    'Računi, tab Predračuni · broj na tabu': 'S9-Racuni-Predracuni.dc.html',
    'Povraćaj · vraćanje robe': 'S9-Povracaj.dc.html',
    'Predračun u avansu': 'S9-Predracun-Vezan.dc.html',
    'Istekao predračun': 'S9-Predracun-Istekao.dc.html',
    'Realizovan predračun': 'S9-Predracun-Realizovan.dc.html',
    'Otkaži predračun · potvrda': 'S9-Predracun-Otkazi.dc.html',
    'Otkazan predračun': 'S9-Predracun-Otkazan.dc.html',
    '→ Račun po predračunu K1-20': 'S9-Predracun-PoPredracunu.dc.html',
    '→ Avans po predračunu K1-20': 'S9-Predracun-AvansPo.dc.html',
    'PC-Racuni': 'PC-Racuni.dc.html',
    'PC-Povracaj': 'PC-Povracaj.dc.html',
    'Avansi (meni)': 'S9-Avans.dc.html',
    'Avans samo kreiran': 'S9-Avans-Kreiran.dc.html',
    'Avans sa doplatama': 'S9-Avans-Doplate.dc.html',
    'Delimično isporučen avans': 'S9-Avans-Delimicno.dc.html',
    'Avans posle prve isporuke': 'S9-Avans-Isporuka.dc.html',
    'Zatvoren avans': 'S9-Avans-Zatvoren.dc.html',
    'PC-Avans': 'PC-Avans.dc.html',
    'Prodaja · vrsta računa: lista otvorena': 'S9-Prodaja-VrstaRacuna.dc.html',
    'Prodaja · Novi avans': 'S9-Prodaja-NoviAvans.dc.html',
    'Prodaja · Doplata avansa …-20': 'S9-Prodaja-Doplata.dc.html',
    'Prodaja · Račun po avansu …-20': 'S9-Prodaja-PoAvansu.dc.html',
    'Prodaja · Račun po avansu: izbor avansa': 'S9-Prodaja-IzborAvansa.dc.html',
    'Prodaja · izbor avansa: PREGLED avansa …-150455': 'S9-Prodaja-IzborAvansaPregled.dc.html',
    'Prodaja · račun po avansu …-18388: tap na stavku, manja količina ili UKLONI STAVKU · Brzi izbor i Traži onemogućeni': 'S9-Prodaja-IsporukaStavka.dc.html',
    'Prodaja · Vrsta računa · Refundacija avansa: Nađi avans': 'S9-Avans-RefundacijaNadji.dc.html',
    'Prodaja · Refundacija avansa …-150400: prvi ekran Isplata': 'S9-Avans-RefundacijaStart.dc.html',
    'Prodaja · Refundacija avansa …-150400, ekran sa stavkama': 'S9-Avans-Refundacija.dc.html',
    'Prodaja · Refundacija avansa · Isplata avansa …-150400': 'S9-Avans-RefundacijaIsplata.dc.html',
    'Prodaja · Refundacija avansa · Isplata avansa …-18388 pre isporuke': 'S9-Avans-RefundacijaCeo.dc.html',
    'Prodaja · Refundacija avansa …-18388 (iz predračuna …-17), ceo avans vraćen': 'S9-Avans-OtkaziPredracun.dc.html',
    'Prodaja · Vrsta računa · Poništavanje avansa': 'S9-Prodaja-PonistavanjeAvans.dc.html',
    'Prodaja · Poništavanje ПП posle avansa …-32': 'S9-Prodaja-PonistavanjePoAvansu.dc.html',
}

# The canvas names a board in its URL by the last 12 hex digits of cyrb53(file name), seed 0.
def cyrb53(s):
    M = 0xFFFFFFFF
    h1, h2 = 0xdeadbeef, 0x41c6ce57
    for ch in s:
        h1 = ((h1 ^ ord(ch)) * 2654435761) & M
        h2 = ((h2 ^ ord(ch)) * 1597334677) & M
    h1 = (((h1 ^ (h1 >> 16)) * 2246822507) & M) ^ (((h2 ^ (h2 >> 13)) * 3266489909) & M)
    h2 = (((h2 ^ (h2 >> 16)) * 2246822507) & M) ^ (((h1 ^ (h1 >> 13)) * 3266489909) & M)
    return 4294967296 * (2097151 & h2) + h1

def board_url(f):
    return CANVAS + '#artboard-' + format(cyrb53(f), 'x')[-12:]

def inline(t, links=False):
    res = []
    for p in re.split(r'(`[^`]+`)', t):
        if len(p) > 1 and p.startswith('`') and p.endswith('`'):
            res.append('<code>%s</code>' % html.escape(p[1:-1]))
            continue
        e = html.escape(p, quote=False)
        def bold(m):
            name = m.group(1)
            if links and name in BOARDS:
                return '<a href="%s">%s</a>' % (board_url(BOARDS[name]), name)
            return '<strong>%s</strong>' % name
        res.append(re.sub(r'\*\*(.+?)\*\*', bold, e))
    return ''.join(res)

lines = open(src).read().split('\n')
body, toc, meta, items = [], [], [], []
h1 = title

def flush():
    global items
    if items:
        body.append('<ul>' + ''.join('<li%s>%s</li>' % (' class="sub"' if d else '', t) for d, t in items) + '</ul>')
    items = []

i = 0
while i < len(lines):
    l = lines[i]
    if l.startswith('# '):
        flush(); h1 = l[2:]
    elif l.startswith('## '):
        flush()
        sid = 's%d' % (len(toc) + 1)
        name = l[3:]
        toc.append((sid, name))
        body.append('<h2 id="%s">%s</h2>' % (sid, inline(name)))
    elif re.match(r'^ *- ', l):
        depth = 1 if l.startswith('  ') else 0
        text = l.strip()[2:]
        while i + 1 < len(lines) and re.match(r'^ {2,}\S', lines[i + 1]) and not re.match(r'^ *- ', lines[i + 1]):
            i += 1; text += ' ' + lines[i].strip()
        if not toc and not body:
            meta.append(inline(text))
        else:
            src_line = text.startswith(('Decided', 'Odlučeno'))
            items.append((depth, ('<span class="src">%s</span>' if src_line else '%s') % inline(text, links=src_line)))
    elif l.startswith('|'):
        flush()
        rows = []
        while i < len(lines) and lines[i].startswith('|'):
            cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
            if not all(re.match(r'^-+$', c) for c in cells):
                rows.append(cells)
            i += 1
        i -= 1
        head = '<tr>' + ''.join('<th>%s</th>' % inline(c) for c in rows[0]) + '</tr>'
        rest = ''.join('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>' for r in rows[1:])
        body.append('<div class="scroll"><table class="stack"><thead>%s</thead><tbody>%s</tbody></table></div>' % (head, rest))
    elif l.strip():
        flush()
        text = l
        while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r'^(#|\||\s*- )', lines[i + 1]):
            i += 1; text += ' ' + lines[i].strip()
        body.append('<p>%s</p>' % inline(text))
    else:
        flush()
    i += 1
flush()

nav = ''.join('<a href="#%s">%s</a>' % (sid, html.escape(re.sub(r'^\d+\.\s*', '', n).split(':')[0])) for sid, n in toc)
page = '''<!DOCTYPE html>
<html lang="%(lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="claude:search" content="A point-by-point description of one section of the ECRS fiscal cash register: what the user can do, the rules, and where each rule is decided, drawn and built. A long text document with numbered sections, links to the design canvas and tables of sources. Also called a section spec or feature summary.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#0f1413);--ink:light-dark(#14171f,#e7ecea);--mute:light-dark(#5b6372,#a3adb9);--line:light-dark(#e3e6eb,#2a3331);--acc:light-dark(#0f766e,#5eead4);--band:light-dark(#0f766e,#0b3f3b);--code:light-dark(#eef0f3,#1e2726);--link:light-dark(#075985,#7dd3fc)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 Inter,system-ui,sans-serif;overflow-x:clip}
pre,.scroll{overflow-x:auto}code{overflow-wrap:anywhere}html{scroll-padding-top:72px}
header{background:var(--band);color:#fff;padding:40px 20px 32px}
header div,main,nav div{max-width:860px;margin:0 auto}
header h1{margin:0 0 14px;font-size:40px;line-height:1.05;font-weight:800}
header .lang{float:right;display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:1px solid rgba(255,255,255,.6);border-radius:8px;color:#fff;text-decoration:none;font-size:15px;font-weight:700}
header ul{margin:0;padding:0;list-style:none;font-size:15px;opacity:.92}
nav{border-bottom:1px solid var(--line);background:var(--bg)}
nav div{display:flex;gap:6px;overflow-x:auto;padding:10px 20px}
nav a{flex:none;padding:8px 12px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:14px;font-weight:600}
nav a:hover{background:var(--code)}
@media(min-width:900px){nav{position:sticky;top:0;z-index:1}}
main{padding:8px 20px 64px}
h2{margin:40px 0 10px;padding-top:14px;border-top:2px solid var(--acc);font-size:22px;line-height:1.25;color:var(--acc)}
p{margin:12px 0}
ul{margin:8px 0;padding-left:22px}li{margin:6px 0}li.sub{margin-left:22px}
.src{display:block;margin-top:6px;padding:8px 12px;border-radius:8px;background:var(--code);color:var(--mute);font-size:15px}
.src a{color:var(--link);font-weight:700}
code{font:14px ui-monospace,Menlo,monospace;padding:1px 5px;border-radius:5px;background:var(--code)}
table{border-collapse:collapse;width:100%%;font-size:15px}
th{text-align:left;color:var(--acc);border-bottom:2px solid var(--acc);padding:8px 10px}
td{border-bottom:1px solid var(--line);padding:8px 10px;vertical-align:top}
@media(max-width:600px){header h1{font-size:30px}table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal}.stack td:empty{display:none}}
</style>
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
</head>
<body>
<header><div><a class="lang" href="%(other)s">%(other_name)s</a><h1>%(h1)s</h1><ul>%(meta)s</ul></div></header>
<nav aria-label="%(nav_label)s"><div>%(nav)s</div></nav>
<main>
%(body)s
</main>
</body>
</html>
''' % {'title': html.escape(title), 'h1': inline(h1), 'meta': ''.join('<li>%s</li>' % m for m in meta), 'nav': nav, 'lang': 'sr' if SR else 'en', 'other': OTHER[0], 'other_name': OTHER[1], 'nav_label': 'Tačke' if SR else 'Points', 'body': '\n'.join(body)}
open(out, 'w').write(page)
print('sections:', len(toc))
