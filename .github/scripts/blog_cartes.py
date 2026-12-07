# -*- coding: utf-8 -*-
"""Cartes du blog .fr (07/12/2026) : vrai résumé (jamais le texte générique), date du jour (« 30 novembre 2026 »),
cartes triées du plus récent au plus ancien, et bloc « Derniers conseils » (3 articles) sur l'accueil.
Idempotent : lancé par le robot hebdomadaire après generate_blog.py, et à la main : python .github/scripts/blog_cartes.py"""
import os, re, html

RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IDX = os.path.join(RACINE, 'blog', 'index.html')
ACC = os.path.join(RACINE, 'index.html')
GENERIQUE = 'Découvrez notre guide complet sur ce sujet clé pour votre habitat en Bretagne.'
MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
MOIS_CAP = {m.capitalize(): i + 1 for i, m in enumerate(MOIS)}

# résumés écrits à la main pour les articles automatiques déjà en ligne (le robot reprend ensuite le chapô de l'article)
RESUMES = {
    'fenetre-triple-vitrage-bretagne-prix-isolation-aides-financieres-2026': 'Double ou triple vitrage : l’écart réel en confort, les prix 2026, les aides et le bon cadre, PVC ou alu.',
    'porte-entree-pvc-bretagne-prix-isolation-aides-financieres-2026': 'Ce que vaut vraiment une porte PVC, ses prix en 2026, l’isolation à vérifier et le match PVC contre alu.',
    'baie-vitree-fixe-ou-coulissante-bretagne-comparatif-prix-isolation-aides-2026': 'Fixe pour la lumière, coulissante pour le passage : prix comparés, isolation et notre conseil selon votre pièce.',
    'volet-roulant-solaire-bretagne-prix-autonomie-aides-financieres-2026': 'Sans fil ni travaux : comment marche un volet solaire, son autonomie sous le ciel breton et son prix en 2026.',
    'porte-garage-sectionnelle-bretagne-prix-isolation-aides-2026': 'Pourquoi la sectionnelle s’impose, l’isolation pour nos hivers et les fourchettes de prix 2026, pose comprise.',
    'porte-entree-aluminium-bretagne-prix-securite-aides-2026': 'Prix d’une porte d’entrée alu en 2026, certifications de sécurité à exiger et aides possibles.',
    'volet-battant-bretagne-prix-materiaux-aides-financieres-2026': 'Bois, alu ou PVC face à face : prix, entretien en bord de mer et le bon choix pour votre façade.',
    'fenetre-pvc-double-vitrage-bretagne-prix-pose-aides-2026': 'Prix d’une fenêtre PVC double vitrage en 2026, déroulé de la pose et réponses aux questions fréquentes.',
    'fenetre-aluminium-ou-pvc-bretagne-comparatif-prix-isolation-durabilite-2026': 'PVC pour le budget, alu pour la finesse et la durée : prix comparés et matériau conseillé selon le projet.',
    'porte-de-garage-enroulable-bretagne-prix-isolation-installation-2026': 'Gain de place, isolation, prix 2026 et points à anticiper à l’installation d’une porte enroulable.',
    'veranda-aluminium-bretagne-prix-modeles-aides-financieres-2026': 'Modèles de vérandas alu, prix indicatifs 2026 et pièges propres au climat breton à éviter.',
    'porte-de-garage-connectee-bretagne-prix-motorisation-securite-2026': 'Ouvrir depuis son téléphone : portes compatibles, prix 2026, sécurité et 5 questions à poser avant d’acheter.',
    'fenetre-de-toit-lucarne-bretagne-prix-pose-aides-2026': 'Fenêtre de toit ou lucarne : la vraie différence, les prix 2026 et la performance thermique à viser.',
    'changer-porte-entree-bretagne-prix-materiaux-aides-financieres-2026': 'Quel matériau, quel budget fourni-posé en 2026 et quelles aides pour remplacer sa porte d’entrée.',
    'changer-fenetres-bretagne-prix-delais-aides-2026': 'Prix d’un remplacement de fenêtres, délais de chantier à prévoir et aides 2026 : le guide pour s’organiser.',
    'porte-garage-sectionnelle-vs-basculante-comparatif-prix-securite-bretagne-2026': 'Deux mécanismes, deux budgets : sécurité, isolation et prix comparés pour choisir sa porte de garage.',
    'volet-roulant-motorise-bretagne-prix-materiaux-aides-2026': 'Alu ou PVC, filaire ou radio : matériaux, motorisations et prix 2026 des volets roulants motorisés.',
    'baie-vitree-coulissante-bretagne-prix-materiaux-aides-2026': 'Alu, PVC ou bois-alu : prix d’une baie coulissante en 2026 et performances thermiques à exiger.',
    'securiser-porte-entree-bretagne-materiaux-serrures-prix-2026': 'Serrures multipoints, matériaux et prix des portes d’entrée sécurisées en 2026.',
    'isolation-thermique-fenetres-bretagne-aides-maprimerenov-2026': 'Coût du remplacement, économies réelles et ce qui change avec MaPrimeRénov’ en 2026 pour vos fenêtres.',
    'double-vs-triple-vitrage-bretagne': 'Double vitrage toujours suffisant ? Les cas où le triple vaut la dépense, prix fourni-posé à l’appui.',
}


def lire(f):
    return open(f, encoding='utf-8-sig').read()


def chapo(page):
    """1re ou 2 premières phrases du 1er paragraphe de l'article, 170 caractères au plus."""
    corps = page.split('</h1>', 1)[-1]
    for p in re.findall(r'<p[^>]*>(.*?)</p>', corps, re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', p)).strip()
        t = re.sub(r'\s+', ' ', t)
        if len(t) < 60 or 'Par A2T' in t or 'min de lecture' in t:
            continue
        phrases = re.split(r'(?<=[.!?])\s+', t)
        r = phrases[0]
        if len(r) < 90 and len(phrases) > 1 and len(r) + len(phrases[1]) < 170:
            r += ' ' + phrases[1]
        if len(r) > 170:
            r = r[:167].rsplit(' ', 1)[0] + '…'
        return r
    return ''


def main():
    idx = lire(IDX)
    cartes = list(re.finditer(r'[ \t]*<article class="blog-card.*?</article>\n?', idx, re.S))
    if not cartes:
        raise SystemExit('aucune carte')
    infos = []
    for m in cartes:
        a = m.group(0)
        slug = re.search(r'href="/blog/([^"#?]+)"', a).group(1)
        f = os.path.join(RACINE, 'blog', slug + '.html')
        page = lire(f) if os.path.exists(f) else ''
        d = re.search(r'"datePublished":\s*"(\d{4})-(\d{2})-(\d{2})"', page)
        if d:
            an, mo, jo = int(d.group(1)), int(d.group(2)), int(d.group(3))
        else:  # pas de date dans l'article : mois de la carte, 1er du mois
            mm = re.search(r'<span>([A-ZÉa-zéû]+) (\d{4}) ·', a)
            an, mo, jo = (int(mm.group(2)), MOIS_CAP.get(mm.group(1), 1), 1) if mm else (2026, 1, 1)
        if GENERIQUE in a:
            r = RESUMES.get(slug) or chapo(page) or GENERIQUE
            a = a.replace('<p>' + GENERIQUE + '</p>', '<p>' + html.escape(r, quote=False) + '</p>')
        if d:
            a = re.sub(r'<span>(?:\d{1,2} )?[A-ZÉa-zéû]+ \d{4} · ', '<span>%d %s %d · ' % (jo, MOIS[mo - 1], an), a, count=1)
            a = re.sub(r'<span>(\d{1,2} [a-zéû]+ \d{4} · )', r'<span>\1', a)
        infos.append(((an, mo, jo), a, slug))
    # tri du plus récent au plus ancien (stable : à date égale, l'ordre actuel)
    ordre = sorted(range(len(infos)), key=lambda i: (infos[i][0], -i), reverse=True)
    debut, fin = cartes[0].start(), cartes[-1].end()
    milieu = idx[debut:fin]
    # tout ce qui sépare les cartes doit être du blanc (sinon on ne touche à rien)
    reste = milieu
    for m in cartes:
        reste = reste.replace(m.group(0), '', 1)
    if reste.strip():
        raise SystemExit('contenu inattendu entre les cartes : arrêt')
    neuf = idx[:debut] + '\n'.join(infos[i][1].rstrip('\n') for i in ordre) + '\n' + idx[fin:]
    if neuf != idx:
        open(IDX, 'w', encoding='utf-8').write(neuf)
        print('blog/index.html : cartes mises à jour')
    # ---------- accueil : 3 derniers articles ----------
    acc = lire(ACC)
    trois = []
    for i in ordre[:3]:
        a = infos[i][1]
        titre = re.search(r'<h2><a[^>]*>(.*?)</a></h2>', a, re.S).group(1)
        resume = re.search(r'<p>(.*?)</p>', a, re.S).group(1)
        cat = re.search(r'<span class="blog-card__cat[^"]*">(.*?)</span>', a).group(1)
        img = re.search(r"url\('\.\./assets/images/([^']+)'\)", a)
        img = img.group(1) if img else ''
        base, ext = os.path.splitext(img)
        webp = base + '.webp'
        src = '/assets/images/' + (webp if img and os.path.exists(os.path.join(RACINE, 'assets', 'images', webp)) else img)
        an, mo, jo = infos[i][0]
        trois.append('<a class="ar-art reveal" href="/blog/%s"><span class="ar-art-img">%s</span><span class="ar-art-txt"><i>%s · %d %s %d</i><b>%s</b><small>%s</small></span></a>'
                     % (infos[i][2], ('<img src="%s" alt="" loading="lazy" decoding="async" width="640" height="420">' % src) if img else '',
                        cat, jo, MOIS[mo - 1], an, titre, resume))
    bloc = ('<!--BLOG-ACCUEIL-->\n  <section class="ar-blk" aria-labelledby="ar-blog-t"><div class="ar-wrap">\n'
            '    <div class="ar-head reveal"><div><span class="ar-eyebrow">Le blog</span><h2 class="ar-h2" id="ar-blog-t">Nos derniers conseils.</h2></div>'
            '<a class="ar-btn" href="/blog/">Tous les articles</a></div>\n'
            '    <div class="ar-arts">' + ''.join(trois) + '</div>\n  </div></section>\n  <!--/BLOG-ACCUEIL-->')
    if '<!--BLOG-ACCUEIL-->' in acc:
        acc2 = re.sub(r'<!--BLOG-ACCUEIL-->.*?<!--/BLOG-ACCUEIL-->', lambda _: bloc, acc, flags=re.S)
    else:
        ancre = '  <section class="ar-blk"><div class="ar-wrap ar-show">'
        if acc.count(ancre) != 1:
            raise SystemExit('ancre accueil introuvable')
        acc2 = acc.replace(ancre, '  ' + bloc + '\n\n' + ancre)
    if acc2 != acc:
        open(ACC, 'w', encoding='utf-8').write(acc2)
        print('index.html : bloc blog mis à jour')


if __name__ == '__main__':
    main()
