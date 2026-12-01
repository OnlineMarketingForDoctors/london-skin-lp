"""Builds /index.html from src/index.template.html and the data below.

Run from the repo root:  python3 src/build.py
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
OLD = 'https://thelondonskinandhairclinic.com'
e = html.escape

GLOGO = (SRC / 'data' / 'glogo.svg').read_text().strip()


def glogo(size, label=None):
    attrs = f' width="{size}" height="{size}"'
    attrs += f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return GLOGO.replace('<svg ', f'<svg{attrs} ', 1)


def glogo_card():
    return glogo(26, 'Google review').replace('<svg ', '<svg class="rcard__g" ', 1)


# ---------- Reviews (adult-relevant selection from the staging site) ----------
SKIP = {'Alexandra Hesse'}  # paediatric review, not for the adult page
reviews = [r for r in json.loads((SRC / 'data' / 'reviews.json').read_text()) if r['name'] not in SKIP]


def review_card(r, i, n, dup=False):
    paras = ''.join(f'<p>{e(p)}</p>' for p in r['text'].split('\n\n'))
    hidden = ' aria-hidden="true" inert' if dup else ''
    return f'''      <li class="rcard"{hidden}>
        {glogo_card()}
        <div class="rcard__who"><span class="rcard__avatar" aria-hidden="true">{e(r['name'].strip()[0])}</span><span class="rcard__name">{e(r['name'])}</span></div>
        <span class="stars" aria-label="5 out of 5 stars">★★★★★</span>
        <div class="rcard__text" data-clamp>{paras}</div>
        <button class="rcard__more is-hidden" type="button" data-more>Read more</button>
      </li>'''


cards = [review_card(r, i, len(reviews)) for i, r in enumerate(reviews)]
cards += [review_card(r, i, len(reviews), dup=True) for i, r in enumerate(reviews)]

# ---------- Before and after placeholders ----------
ba_cases = [
    ('Adult acne', 'Case photos and description to be added'),
    ('Rosacea', 'Case photos and description to be added'),
    ('Psoriasis', 'Case photos and description to be added'),
    ('Eczema', 'Case photos and description to be added'),
    ('Pigmentation', 'Case photos and description to be added'),
    ('Keloid scar', 'Case photos and description to be added'),
]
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
team = [
    dict(id='wade', name='Dr Martin Wade', role='Consultant Dermatologist and Medical Director', letters='BMed Sci, MB BS, FACD',
         img='wade', bio='Australian-trained and on the GMC Specialist Register, Dr Wade trained with major Australian melanoma units and is highly experienced in diagnosing and treating skin cancer. He consults across all general dermatology, with special interests in acne, general skin health and cosmetic dermatology.',
         focus=['Skin cancer', 'Acne', 'Moles', 'General dermatology'], href=f'{OLD}/dermatologist-dr-martin-wade/'),
    dict(id='crawley', name='Dr Jennifer Crawley', role='Consultant Dermatologist', letters='MBChB, BSc, MRCP UK (Derm)',
         img='crawley', bio='Dr Crawley holds an NHS consultant post at University College Hospital London and trained at St John’s Institute of Dermatology. Her interests include psoriasis, eczema, acne, rosacea, skin cancer, lumps and bumps and mole checks, and she performs minor surgery, biopsies and cryotherapy.',
         focus=['Psoriasis', 'Eczema', 'Mole checks', 'Minor surgery'], href=f'{OLD}/dermatologist-dr-jennifer-crawley/'),
    dict(id='mashayekhi', name='Dr Soudeh Mashayekhi', role='Consultant Dermatologist', letters='MBBS (Distinction), BSc, MRCP (Derm), PGCert (Research)',
         img='mashayekhi', bio='A UK-trained consultant at West Hertfordshire Hospitals NHS Trust, Dr Mashayekhi manages acne, eczema, psoriasis, vitiligo, nail disease and urticaria. She has a specialist interest in severe skin disease that has not responded to first line treatments, and extensive experience in skin cancer checks.',
         focus=['Severe skin disease', 'Vitiligo', 'Urticaria', 'Skin checks'], href=f'{OLD}/dr-soudeh-mashayekhi/'),
    dict(id='clayton', name='Dr Nicola Clayton', role='Consultant Dermatologist', letters='MB, ChB, BSc, MRCP(UK) (Dermatology)',
         img='clayton', bio='A British-trained consultant at West Middlesex University Hospital and Chelsea and Westminster Hospital, Dr Clayton treats a wide range of general dermatological diseases in adults. She has a special interest in hair loss and scalp conditions and takes time to understand each patient’s concerns.',
         focus=['General dermatology', 'Scalp conditions', 'Hair loss'], href=f'{OLD}/dermatologist-dr-nicola-clayton/'),
]


def team_tab(i, t):
    sel = 'true' if i == 0 else 'false'
    tab = '' if i == 0 else ' tabindex="-1"'
    return f'''        <button class="team__tab" type="button" role="tab" id="tt-{t['id']}" aria-controls="tp-{t['id']}" aria-selected="{sel}"{tab}>
          <img src="/assets/img/team/{t['img']}.webp" alt="" width="62" height="62" loading="lazy" />
          <span><strong>{e(t['name'])}</strong><span>{e(t['focus'][0])}, {e(t['focus'][1]).lower()}</span></span>
        </button>'''


def team_panel(i, t):
    hidden = '' if i == 0 else ' hidden'
    focus = ''.join(f'<li>{e(f)}</li>' for f in t['focus'])
    return f'''        <div class="team__panel" role="tabpanel" id="tp-{t['id']}" aria-labelledby="tt-{t['id']}"{hidden}>
          <figure class="team__photo"><img src="/assets/img/team/{t['img']}.webp" alt="Portrait of {e(t['name'])}" width="900" height="1125" loading="lazy" /></figure>
          <div class="team__card">
            <h3>{e(t['name'])}</h3>
            <p class="team__role">{e(t['role'])}</p>
            <p class="team__letters">{e(t['letters'])}</p>
            <p class="bio">{e(t['bio'])}</p>
            <ul class="team__focus" aria-label="Special interests">{focus}</ul>
            <p style="margin-top: 22px; display:flex; gap:18px; flex-wrap:wrap; align-items:center"><a class="btn btn--navy" href="#book" data-consultant="{e(t['name'])}">Book with {e(t['name'])}</a><a class="textlink" href="{t['href']}">Full profile</a></p>
          </div>
        </div>'''


# ---------- Treatments ----------
P = '/assets/img/photos'
A = '/assets/img/ai'
treatments = [
    ('Mole mapping and skin cancer checks', 'Full-body dermoscopy and digital mole mapping track changes over time, so suspicious moles are caught early and removed when needed.', f'{P}/mole-check.webp', f'{A}/dermatoscope.webp', 'A dermatologist checking moles on a patient’s back'),
    ('Skin biopsy and pathology', 'A small sample taken under local anaesthetic gives a definite diagnosis. One invoice covers the procedure and the laboratory analysis.', f'{P}/surgery.webp', f'{A}/pathology-sm.webp', 'A dermatologist performing a skin procedure'),
    ('Skin surgery and lesion removal', 'Cysts, moles and skin cancers such as BCC are removed in our own surgical theatre, with careful attention to scarring.', f'{P}/surgery-room.webp', f'{P}/surgery-sm.webp', 'The clinic’s surgical theatre'),
    ('Cryotherapy', 'Liquid nitrogen freezing for warts, seborrhoeic keratoses and pre-cancerous sun damage, usually completed in minutes.', f'{P}/cryo.webp', f'{P}/cryo-smile-sm.webp', 'A dermatologist treating a patient with cryotherapy'),
    ('Phototherapy', 'Narrowband UVB light treatment in our full-body cabinet for psoriasis, eczema, vitiligo and other inflammatory skin conditions.', f'{P}/phototherapy-booth.webp', f'{A}/psoriasis-sm.webp', 'A patient in the phototherapy cabinet'),
    ('Photodynamic therapy', 'A light-activated cream treats actinic keratoses and some superficial skin cancers without surgery.', f'{P}/phototherapy-laser.webp', f'{A}/skin-macro-sm.webp', 'A clinician delivering light treatment to a patient’s arm'),
    ('Acne treatment and isotretinoin', 'Prescription plans for adult and hormonal acne, including consultant-supervised isotretinoin (Roaccutane) and light-based options.', f'{A}/acne-mirror.webp', f'{A}/blog-hormonal-acne.webp', 'A woman checking her skin in a mirror'),
    ('Patch and allergy testing', 'Patch testing identifies the triggers behind contact dermatitis, so you know exactly what to avoid.', f'{P}/skin-exam-arm.webp', f'{A}/urticaria-sm.webp', 'A dermatologist examining a patient’s forearm'),
]


def treat_item(i, t):
    title, body, img, lens, alt = t
    on = ' is-on' if i == 0 else ''
    exp = 'true' if i == 0 else 'false'
    return f'''        <li class="titem{on}" data-img="{img}" data-lens="{lens}" data-alt="{e(alt)}">
          <button type="button" aria-expanded="{exp}" aria-controls="tb-{i}"><h3>{e(title)}</h3><span class="plus" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16"><path d="M12 5v14M5 12h14" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></span></button>
          <div class="titem__body" id="tb-{i}"><div><img src="{img}" alt="{e(alt)}" loading="lazy" width="1600" height="1066" /><p>{e(body)}</p></div></div>
        </li>'''


# ---------- Insurers ----------
insurers = ['BUPA UK', 'BUPA Global', 'AXA Health', 'Aviva', 'Vitality', 'WPA', 'Cigna', 'Allianz Care', 'Aetna International',
            'Healix', 'Exeter Family Friendly', 'GeoBlue', 'Henner', 'IMG', 'UnitedHealthcare Global']
ins_html = ''.join(f'          <li>{e(n)}</li>\n' for n in insurers)
ins_html += ''.join(f'          <li aria-hidden="true">{e(n)}</li>\n' for n in insurers)

# ---------- FAQ ----------
faqs = [
    ('Do I need a GP referral to see a dermatologist privately?',
     'No. Self-paying patients can book directly with a consultant dermatologist. If you are using private health insurance, check with your insurer first, as many require a GP referral before they cover the fees. If you have a referral letter, please bring it with you.', None),
    ('How quickly can I get a dermatologist appointment?',
     'We offer appointments Monday to Saturday, including lunchtimes and evenings. If you are self-paying and happy to see any of our dermatologists, we can often book you in within a few days. Seeing a specific dermatologist or using insurance can take a little longer.', None),
    ('How much does a private dermatology consultation cost?',
     'A new patient consultation for a skin condition is £300, and a follow-up is £255. Tests, procedures and prescribed medication are charged separately, and we will always explain any costs before they happen.', ('View the full fee guide', f'{OLD}/fee-guide/')),
    ('Can you bill my private health insurer directly?',
     'Yes. With a valid membership number and authorisation code from one of our approved insurers, we bill them directly. Without an authorisation code, you pay on the day and we give you an itemised invoice to claim back.', ('Read the insured patient guide', f'{OLD}/insured-patient-guide/')),
    ('What happens during a dermatologist consultation?',
     'Your dermatologist reviews your medical history, asks about your symptoms and examines your skin. They may suggest tests such as swabs, blood tests or a skin biopsy. Most patients leave with a diagnosis or a clear plan, and are invited back to check how treatment is working.', None),
    ('Can I have a procedure on the same day as my consultation?',
     'Procedures are usually booked on a separate day. This gives you time to consider the information, and many insurers need a medical report before they approve a procedure.', None),
    ('Do you offer video consultations?',
     'Yes. Many of our dermatologists offer remote video consultations as well as face to face appointments at our clinic beside Holborn station.', None),
    ('I am looking for a dermatologist near me. Where are you?',
     'We are at 233 High Holborn, a one-minute walk from Holborn station, which makes us easy to reach from the City, the West End and anywhere on the Central or Piccadilly lines.', ('Get directions', 'https://www.google.com/maps/dir/?api=1&destination=233+High+Holborn+London+WC1V+7DN')),
]


def faq_item(i, f):
    q, a, link = f
    op = ' open' if i == 0 else ''
    lk = f'<p><a class="textlink" href="{e(link[1])}">{e(link[0])}</a></p>' if link else ''
    return f'''      <details class="qa reveal"{op}>
        <summary><span>{e(q)}</span><i aria-hidden="true"></i></summary>
        <div class="qa__a"><p>{e(a)}</p>{lk}</div>
      </details>'''


# ---------- Social ----------
social = [
    ('Facebook', 'https://www.facebook.com/TheLondonSkinandHairClinic/', '<path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.9v3h2.6V21z" fill="currentColor"/>'),
    ('Instagram', 'https://www.instagram.com/thelondonskinandhairclinic/', '<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/>'),
    ('X', 'https://x.com/LondonSkinHair', '<path d="M4 4h4.6l3.9 5.3L17 4h3l-6.1 7.1L20.5 20h-4.6l-4.2-5.7L6.8 20h-3l6.5-7.5z" fill="currentColor"/>'),
    ('LinkedIn', 'https://www.linkedin.com/company/the-london-skin-and-hair-clinic', '<path d="M5 9h3v10H5zM6.5 4.5a1.8 1.8 0 110 3.6 1.8 1.8 0 010-3.6zM10 9h2.9v1.4c.4-.8 1.4-1.6 3-1.6 3.1 0 3.6 2 3.6 4.7V19h-3v-4.8c0-1.2 0-2.6-1.6-2.6s-1.9 1.2-1.9 2.5V19h-3z" fill="currentColor"/>'),
    ('YouTube', 'https://www.youtube.com/channel/UCb6_d6NoGgfmT2QZICGkJwg', '<path d="M21 8.2a2.7 2.7 0 00-1.9-1.9C17.4 5.9 12 5.9 12 5.9s-5.4 0-7.1.4A2.7 2.7 0 003 8.2 28 28 0 002.6 12c0 1.3.1 2.6.4 3.8a2.7 2.7 0 001.9 1.9c1.7.4 7.1.4 7.1.4s5.4 0 7.1-.4a2.7 2.7 0 001.9-1.9c.3-1.2.4-2.5.4-3.8s-.1-2.6-.4-3.8zM10.2 14.6V9.4l4.6 2.6z" fill="currentColor"/>'),
]
social_html = '\n'.join(
    f'        <a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">{p}</svg></a>'
    for n, u, p in social)

out = (SRC / 'index.template.html').read_text()
for key, val in {
    '<!--REVIEWS-->': '\n'.join(cards),
    '<!--BA-->': '\n'.join(ba_case(i, *c) for i, c in enumerate(ba_cases)),
    '<!--TEAMTABS-->': '\n'.join(team_tab(i, t) for i, t in enumerate(team)),
    '<!--TEAMPANELS-->': '\n'.join(team_panel(i, t) for i, t in enumerate(team)),
    '<!--TREAT-->': '\n'.join(treat_item(i, t) for i, t in enumerate(treatments)),
    '<!--INSURERS-->': ins_html.rstrip('\n'),
    '<!--FAQ-->': '\n'.join(faq_item(i, f) for i, f in enumerate(faqs)),
    '<!--SOCIAL-->': social_html,
    '<!--GLOGO34-->': glogo(28),
    '<!--GLOGO22-->': glogo(20),
}.items():
    assert key in out, key
    out = out.replace(key, val)

assert '—' not in out, 'Em dash found in output'
(ROOT / 'dermatology').mkdir(exist_ok=True)
(ROOT / 'dermatology' / 'index.html').write_text(out)
print('Wrote dermatology/index.html', len(out), 'bytes,', len(reviews), 'reviews')
