"""Builds every landing page from its template and data.

Run from the repo root:  python3 src/build.py

Each landing page is described by a module in src/pages/ (copy, reviews,
consultants, treatments, FAQs) and a template in src/<slug>.template.html.
The output is written to /<slug>/index.html.
"""
import html
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
sys.path.insert(0, str(SRC))

from team import team as ALL_TEAM, team_tab, team_panel  # noqa: E402
from pages import dermatology, paediatric  # noqa: E402

PAGES = [dermatology, paediatric]

OLD = 'https://thelondonskinandhairclinic.com'
# Online booking (Pabau). Every booking button on every page links here.
BOOKING_URL = 'https://booking.pabau.com/LSAH/online-bookings/3733d0b3-6043-4146-83eb-f061dca430ac/service?category=88152'
e = html.escape

GLOGO = (SRC / 'data' / 'glogo.svg').read_text().strip()
REVIEWS = {r['name']: r for r in json.loads((SRC / 'data' / 'reviews.json').read_text())}

# Prescription medicines must not be mentioned on the landing pages (including in reviews)
import re  # noqa: E402
BANNED = re.compile(r'isotretinoin|roaccutane|steroid|biologic|prescri|dispensary|propranolol|botox|botulinum|minoxidil|finasteride|dutasteride|'
                    r'methotrexate|ciclosporin|dupilumab|jak inhibitor|retinoid|tretinoin|spironolactone|antibiotic|\bmedications?\b|\bointments?\b|\binjections?\b', re.I)


def glogo(size, label=None):
    attrs = f' width="{size}" height="{size}"'
    attrs += f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return GLOGO.replace('<svg ', f'<svg{attrs} ', 1)


def glogo_card():
    return glogo(26, 'Google review').replace('<svg ', '<svg class="rcard__g" ', 1)


# ---------- Reviews ----------
def review_card(r, dup=False):
    paras = ''.join(f'<p>{e(p)}</p>' for p in r['text'].split('\n\n'))
    hidden = ' aria-hidden="true" inert' if dup else ''
    return f'''      <li class="rcard"{hidden}>
        {glogo_card()}
        <div class="rcard__who"><span class="rcard__avatar" aria-hidden="true">{e(r['name'].strip()[0])}</span><span class="rcard__name">{e(r['name'])}</span></div>
        <span class="stars" aria-label="5 out of 5 stars">★★★★★</span>
        <div class="rcard__text" data-clamp>{paras}</div>
        <button class="rcard__more is-hidden" type="button" data-more>Read more</button>
      </li>'''


def reviews_html(names):
    picked = [REVIEWS[n] for n in names]
    # the list is rendered twice so the ticker can loop seamlessly
    return '\n'.join([review_card(r) for r in picked] + [review_card(r, dup=True) for r in picked])


# ---------- Before and after placeholders ----------
CAM = '<svg viewBox="0 0 24 24" width="40" height="40" aria-hidden="true"><path d="M4 8.5A2.5 2.5 0 016.5 6h1.7l1.3-2h5l1.3 2h1.7A2.5 2.5 0 0120 8.5v8a2.5 2.5 0 01-2.5 2.5h-11A2.5 2.5 0 014 16.5z" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12.5" r="3.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'


def ba_case(i, title, desc):
    return f'''        <figure class="bacase reveal" style="--d:{i % 3}">
          <div class="bacomp" data-bacomp>
            <div class="bacomp__img"><div class="ph ph--before">{CAM}<strong>Before</strong><small>Patient photo coming soon</small></div></div>
            <div class="bacomp__img bacomp__after"><div class="ph ph--after">{CAM}<strong>After</strong><small>Patient photo coming soon</small></div></div>
            <span class="bacomp__tag bacomp__tag--b">Before</span><span class="bacomp__tag bacomp__tag--a">After</span>
            <span class="bacomp__line" aria-hidden="true"><span class="bacomp__knob"><svg viewBox="0 0 24 24" width="22" height="22"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></span>
            <input type="range" min="0" max="100" value="50" aria-label="Reveal the after photo for {e(title).lower()}" />
          </div>
          <figcaption><strong>{e(title)}</strong><span>{e(desc)}</span></figcaption>
        </figure>'''


# ---------- Consultants ----------
def team_for(page):
    """The page's consultants, in its order, with any page-specific bio or interests."""
    by_id = {t['id']: t for t in ALL_TEAM}
    ids = getattr(page, 'TEAM_IDS', None) or [t['id'] for t in ALL_TEAM]
    overrides = getattr(page, 'TEAM_OVERRIDES', {})
    return [{**by_id[i], **overrides.get(i, {})} for i in ids]


# ---------- Treatments ----------
def treat_item(i, t):
    title, body, img, lens, alt = t
    on = ' is-on' if i == 0 else ''
    exp = 'true' if i == 0 else 'false'
    return f'''        <li class="titem{on}" data-img="{img}" data-lens="{lens}" data-alt="{e(alt)}">
          <button type="button" aria-expanded="{exp}" aria-controls="tb-{i}"><h3>{e(title)}</h3><span class="plus" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16"><path d="M12 5v14M5 12h14" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></span></button>
          <div class="titem__body" id="tb-{i}"><div><img src="{img}" alt="{e(alt)}" loading="lazy" width="1600" height="1066" /><p>{e(body)}</p></div></div>
        </li>'''


# ---------- Insurers ----------
INSURERS = ['BUPA UK', 'BUPA Global', 'AXA Health', 'Aviva', 'Vitality', 'WPA', 'Cigna', 'Allianz Care', 'Aetna International',
            'Healix', 'Exeter Family Friendly', 'GeoBlue', 'Henner', 'IMG', 'UnitedHealthcare Global']
INS_HTML = (''.join(f'          <li>{e(n)}</li>\n' for n in INSURERS)
            + ''.join(f'          <li aria-hidden="true">{e(n)}</li>\n' for n in INSURERS)).rstrip('\n')


# ---------- FAQ ----------
def faq_item(i, f):
    q, a, link = f
    op = ' open' if i == 0 else ''
    lk = f'<p><a class="textlink" href="{e(link[1])}">{e(link[0])}</a></p>' if link else ''
    return f'''      <details class="qa reveal"{op}>
        <summary><span>{e(q)}</span><i aria-hidden="true"></i></summary>
        <div class="qa__a"><p>{e(a)}</p>{lk}</div>
      </details>'''


# ---------- Social ----------
SOCIAL = [
    ('Facebook', 'https://www.facebook.com/TheLondonSkinandHairClinic/', '<path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.9v3h2.6V21z" fill="currentColor"/>'),
    ('Instagram', 'https://www.instagram.com/thelondonskinandhairclinic/', '<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/>'),
    ('X', 'https://x.com/LondonSkinHair', '<path d="M4 4h4.6l3.9 5.3L17 4h3l-6.1 7.1L20.5 20h-4.6l-4.2-5.7L6.8 20h-3l6.5-7.5z" fill="currentColor"/>'),
    ('LinkedIn', 'https://www.linkedin.com/company/the-london-skin-and-hair-clinic', '<path d="M5 9h3v10H5zM6.5 4.5a1.8 1.8 0 110 3.6 1.8 1.8 0 010-3.6zM10 9h2.9v1.4c.4-.8 1.4-1.6 3-1.6 3.1 0 3.6 2 3.6 4.7V19h-3v-4.8c0-1.2 0-2.6-1.6-2.6s-1.9 1.2-1.9 2.5V19h-3z" fill="currentColor"/>'),
    ('YouTube', 'https://www.youtube.com/channel/UCb6_d6NoGgfmT2QZICGkJwg', '<path d="M21 8.2a2.7 2.7 0 00-1.9-1.9C17.4 5.9 12 5.9 12 5.9s-5.4 0-7.1.4A2.7 2.7 0 003 8.2 28 28 0 002.6 12c0 1.3.1 2.6.4 3.8a2.7 2.7 0 001.9 1.9c1.7.4 7.1.4 7.1.4s5.4 0 7.1-.4a2.7 2.7 0 001.9-1.9c.3-1.2.4-2.5.4-3.8s-.1-2.6-.4-3.8zM10.2 14.6V9.4l4.6 2.6z" fill="currentColor"/>'),
]
SOCIAL_HTML = '\n'.join(
    f'        <a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{p}</svg></a>'
    for n, u, p in SOCIAL)


def build(page):
    team = team_for(page)
    out = (SRC / f'{page.SLUG}.template.html').read_text()
    for key, val in {
        '<!--REVIEWS-->': reviews_html(page.REVIEWS),
        '<!--BA-->': '\n'.join(ba_case(i, *c) for i, c in enumerate(page.BA_CASES)),
        '<!--TEAMTABS-->': '\n'.join(team_tab(i, t) for i, t in enumerate(team)),
        '<!--TEAMCOUNT-->': str(len(team)),
        '<!--TEAMPANELS-->': '\n'.join(team_panel(i, t) for i, t in enumerate(team)),
        '<!--TREAT-->': '\n'.join(treat_item(i, t) for i, t in enumerate(page.TREATMENTS)),
        '<!--INSURERS-->': INS_HTML,
        '<!--FAQ-->': '\n'.join(faq_item(i, f) for i, f in enumerate(page.FAQS)),
        '<!--SOCIAL-->': SOCIAL_HTML,
        '<!--GLOGO34-->': glogo(28),
        '<!--GLOGO22-->': glogo(20),
    }.items():
        assert key in out, f'{page.SLUG}: {key} missing from template'
        out = out.replace(key, val)
    out = out.replace('<!--BOOKING-->', html.escape(BOOKING_URL))
    assert '<!--BOOKING-->' not in out and 'href="#book"' not in out, f'{page.SLUG}: booking link left over'
    assert '<!--' + 'REVIEWS' not in out
    assert 'thelondonskinandhairclinic.com' not in out, f'{page.SLUG}: link to the main website found'
    found = sorted(set(m.lower() for m in BANNED.findall(out)))
    assert not found, f'{page.SLUG}: prescription medicine wording found: {found}'
    assert '—' not in out, f'{page.SLUG}: em dash found in output'
    assert '<meta name="robots" content="noindex, nofollow"' in out, f'{page.SLUG}: robots noindex meta missing'
    assert out.startswith('<!doctype html>') and '<head>\n  <script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PTM7J395"></script>' in out, f'{page.SLUG}: Google Tag Manager snippet must come straight after <head>'
    dest = ROOT / page.SLUG
    dest.mkdir(exist_ok=True)
    (dest / 'index.html').write_text(out)
    print(f'Wrote {page.SLUG}/index.html', len(out), 'bytes,', len(page.REVIEWS), 'reviews,', len(team), 'consultants')


if __name__ == '__main__':
    for p in PAGES:
        build(p)
