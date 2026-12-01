"""Consultant dermatologists for the landing page.

Source: https://thelondonskinandhairclinic.com/find-a-dermatologist/ and each
dermatologist's profile page. Miss Tiziana Roggio (plastic surgeon) is left
out because this section lists dermatologists only.
Headshots live in assets/img/team/<img>.webp (640x800) and <img>-thumb.webp (160x160).
"""
import html

e = html.escape
OLD = 'https://thelondonskinandhairclinic.com'
CD = 'Consultant Dermatologist'


def D(slug):
    return f'{OLD}/{slug}/'


team = [
    dict(id='wade', name='Dr Martin Wade', role=f'{CD} and Medical Director', letters='BMed Sci, MB BS, FACD', img='wade', href=D('dermatologist-dr-martin-wade'),
         bio='Australian-trained and on the GMC Specialist Register, Dr Wade trained with major Australian melanoma units and is highly experienced in diagnosing and treating skin cancer. He consults across all general dermatology, with special interests in acne, general skin health and hair loss.',
         focus=['Skin cancer', 'Acne', 'Hair loss', 'General dermatology']),
    dict(id='crawley', name='Dr Jennifer Crawley', role=CD, letters='MBChB, BSc, MRCP UK (Derm)', img='crawley', href=D('dermatologist-dr-jennifer-crawley'),
         bio='Dr Crawley holds an NHS consultant post at University College Hospital London and trained at St John’s Institute of Dermatology. Her interests include psoriasis, eczema, acne, rosacea, skin cancer, lumps and bumps and mole checks, and she performs minor surgery, biopsies and cryotherapy.',
         focus=['Psoriasis', 'Eczema', 'Mole checks', 'Minor surgery']),
    dict(id='mashayekhi', name='Dr Soudeh Mashayekhi', role=CD, letters='MBBS (Distinction), BSc, MRCP (Derm), PGCert (Research)', img='mashayekhi', href=D('dr-soudeh-mashayekhi'),
         bio='A UK-trained consultant at West Hertfordshire Hospitals NHS Trust, Dr Mashayekhi manages acne, eczema, psoriasis, vitiligo, nail disease and urticaria, with a special interest in severe skin disease that has not responded to first line treatments.',
         focus=['Severe skin disease', 'Vitiligo', 'Urticaria', 'Skin checks']),
    dict(id='anthony', name='Dr Eleni Anthony', role=CD, letters='BAppSc, MBBS, FACD', img='eleni-anthony', href=D('dr-eleni-anthony'),
         bio='Australian-trained with a special interest in skin cancer, Dr Anthony worked with major Australian melanoma units and the Melanoma Clinic at St John’s Institute of Dermatology. She sees adults for all skin conditions, including mole checks, skin cancer surgery, acne, rosacea, eczema and psoriasis.',
         focus=['Skin cancer', 'Mole checks', 'Skin surgery', 'Acne']),
    dict(id='moatamedi', name='Dr Morteza Moatamedi', role=CD, letters='MB ChB, MD, MSc Derm', img='morteza-moatamedi', href=D('dr-morteza-moatamedi'),
         bio='Alongside his NHS practice at London North West University Healthcare NHS Trust, Dr Moatamedi provides medical and surgical care for adult skin conditions, including skin cancer, inflammatory skin disease and dermatological surgery.',
         focus=['Skin cancer', 'Skin surgery', 'Inflammatory skin', 'Nails']),
    dict(id='oldham', name='Dr Jaimie Oldham', role=CD, letters='MBBC, MA (Cantab), MRCP (UK) (Derm)', img='jaimie-oldham', href=D('dr-jaimie-oldham'),
         bio='Trained at Cambridge, Imperial College and leading London centres including St John’s Institute of Dermatology, Dr Oldham treats eczema, psoriasis, acne, rosacea and hidradenitis suppurativa through to rare and complex inflammatory disease, with expertise in skin of colour.',
         focus=['Complex inflammatory skin', 'Skin of colour', 'Eczema', 'Mole checks']),
    dict(id='mann', name='Dr Jasmine Mann', role=CD, letters='MRCP (Derm), MBBS, BSc (Hons)', img='jasmine-mann', href=D('dr-jasmine-mann'),
         bio='A UK-trained consultant at Homerton Hospital, Dr Mann treats adults with acne, eczema, psoriasis, rosacea and hidradenitis suppurativa, and has extensive experience in mole checks and removing benign and cancerous moles.',
         focus=['Acne', 'Hidradenitis', 'Psoriasis', 'Mole removal']),
    dict(id='gnanappiragasam', name='Dr Dushyanth Gnanappiragasam', role=CD, letters='', img='dushyanth-gnanappiragasam', href=D('dr-dushyanth-gnanappiragasam'),
         bio='Dr Gnanappiragasam leads the skin cancer MDT clinic at Imperial College Healthcare NHS Trust. He covers general dermatology, hair conditions and skin cancer, and performs biopsies, excisions, cyst removal, steroid injections and cryotherapy.',
         focus=['Skin cancer', 'Acne and rosacea', 'Skin surgery', 'Hair conditions']),
    dict(id='raichura', name='Dr Shyamal Raichura', role=CD, letters='MBChB, BSc, PGCClinEd, MRCP (UK) Derm', img='shyamal-raichura', href=D('dr-shyamal-raichura'),
         bio='Dr Raichura sees adults of all skin colours for all skin conditions, with a special interest in detecting and treating skin cancer, including advanced skin cancer surgery. He also treats acne, rosacea, eczema and psoriasis.',
         focus=['Skin cancer', 'Advanced surgery', 'Acne', 'Rosacea']),
    dict(id='ho', name='Dr Bernard Ho', role=CD, letters='MBBS, FRCP, MSc, MBA (Distinction), PgCert (Hons)', img='bernard-ho', href=D('dr-bernard-ho'),
         bio='A UK-trained consultant, Dr Ho sees adults for general dermatology and skin surgery, and leads an NHS Skin and Mind clinic. He has a special interest in LGBTQ+ health and consults in English and Cantonese.',
         focus=['Skin and mind', 'LGBTQ+ health', 'Eczema', 'Skin surgery']),
    dict(id='haider', name='Dr Zahra Haider', role=CD, letters='MBBS, iBSc, MRCP (UK), MRCP (Derm), PGCert', img='zahra-haider', href=D('dr-zahra-haider'),
         bio='A consultant at Chelsea and Westminster Hospital with over a decade of experience, Dr Haider covers all general medical dermatology, including skin cancers, and takes a holistic, patient-centred approach to treatment.',
         focus=['General dermatology', 'Skin cancer', 'Holistic care']),
    dict(id='scott', name='Dr Annabel Scott', role=CD, letters='MBChB (Hons), FRCP (Derm)', img='annabel-scott', href=D('dermatologist-dr-annabel-scott'),
         bio='Dr Scott specialises in acne, psoriasis, eczema, melasma, mole checks, hair loss and skin surgery. She is registered with the GMC and is on the Specialist Register for Dermatology.',
         focus=['Acne', 'Melasma', 'Psoriasis', 'Skin surgery']),
    dict(id='lock', name='Dr Andrew Lock', role=CD, letters='BMedSci, MBBS, MRCP (Derm)', img='andrew-lock', href=D('dr-andrew-lock'),
         bio='A consultant at Homerton Healthcare and a core member of its skin cancer team, Dr Lock sees adults with changing moles, eczema, urticaria, psoriasis, acne, rosacea, warts and hyperhidrosis, and performs mole removal, biopsies and cyst excision.',
         focus=['Mole checks', 'Urticaria', 'Hyperhidrosis', 'Skin surgery']),
    dict(id='fuller', name='Dr Louise Fuller', role=CD, letters='MBBS, BSc (Hons), MRCP (Derm)', img='louise-fuller', href=D('dermatologist-dr-louise-fuller'),
         bio='Educational and Network Lead for Dermatology at Homerton Hospital, Dr Fuller treats eczema, psoriasis, rosacea, acne, hidradenitis suppurativa, genital dermatoses, mole checks and skin cancer.',
         focus=['Eczema', 'Rosacea', 'Genital dermatoses', 'Skin cancer']),
    dict(id='simpson', name='Dr Jacqueline Simpson', role=CD, letters='MBBS, MA (Oxon), MRCP (UK) (Dermatology)', img='jacqueline-simpson', href=D('dermatologist-dr-jacqueline-simpson'),
         bio='A consultant at Chelsea and Westminster NHS Foundation Trust, Dr Simpson treats psoriasis, eczema, acne, rosacea, urticaria, hidradenitis suppurativa, mole checks and skin cancer, and performs excisions, biopsies and cyst removal.',
         focus=['Psoriasis', 'Urticaria', 'Mole checks', 'Minor surgery']),
    dict(id='bhat', name='Dr Aparna Bhat', role=CD, letters='MBBS, DDVL (DNB), MRCP', img='aparna-bhat', href=D('dr-aparna-bhat'),
         bio='Skin cancer and education lead at Queen’s Hospital, Barking, Havering and Redbridge, Dr Bhat has more than 15 years of dermatology experience and special interests in skin cancer and skin allergy.',
         focus=['Skin cancer', 'Skin allergy', 'General dermatology']),
    dict(id='alhajjar', name='Dr Randa Al Hajjar', role=CD, letters='MBBS, BSc, MRCP (Derm)', img='randa-alhajjar', href=D('dr-randa-alhajjar'),
         bio='A consultant at London North West University Healthcare NHS Trust, Dr Al Hajjar runs a specialist biologics clinic for severe psoriasis and eczema, with interests in skin cancer, acne and rosacea.',
         focus=['Biologics', 'Severe psoriasis', 'Eczema', 'Skin cancer']),
    dict(id='mohandas', name='Dr Padma Mohandas', role=CD, letters='MBBS, MRCP, MRCGP, MSc', img='padma-mohandas', href=D('dermatologist-dr-padma-mohandas'),
         bio='Based at Barts Health, Dr Mohandas has a special interest in inflammatory skin conditions such as acne, eczema, psoriasis and hidradenitis, and in the psychological effects of skin disease. She is part of a team running trials of new biologic therapies.',
         focus=['Inflammatory skin', 'Psychodermatology', 'Hidradenitis']),
    dict(id='dyche', name='Dr Jacqueline Dyche', role=CD, letters='MBChB, DTM&H, FRCP', img='jacqueline-dyche', href=D('dermatologist-dr-jacqueline-dyche'),
         bio='A consultant at West Hertfordshire Hospitals NHS Trust, Dr Dyche sees adults with eczema, psoriasis, rosacea, acne, urticaria, genital dermatoses, mole checks and skin cancer, and performs cryotherapy, biopsies and lesion removal.',
         focus=['Eczema', 'Urticaria', 'Genital dermatoses', 'Mole checks']),
    dict(id='clayton', name='Dr Nicola Clayton', role=CD, letters='MB, ChB, BSc, MRCP (UK) (Dermatology)', img='clayton', href=D('dermatologist-dr-nicola-clayton'),
         bio='A British-trained consultant at West Middlesex University Hospital and Chelsea and Westminster Hospital, Dr Clayton treats a wide range of general dermatological diseases, with a special interest in hair loss and scalp conditions.',
         focus=['Scalp conditions', 'Hair loss', 'General dermatology']),
    dict(id='ahmed', name='Dr Alia Ahmed', role=CD, letters='BSc (Hons), FRCP', img='alia-ahmed', href=D('dermatologist-dr-alia-ahmed'),
         bio='Dr Ahmed has particular expertise in psychodermatology, the link between the skin and stress, and in hair loss. She works in the NHS at King Edward VII Hospital, Windsor, and the Royal London Hospital.',
         focus=['Psychodermatology', 'Hair loss', 'Chronic skin disease']),
    dict(id='vabres', name='Professor Pierre Vabres', role=CD, letters='MD, MSc', img='pierre-vabres', href=D('professor-pierre-vabres'),
         bio='A French-trained dermatologist and widely published researcher, Professor Vabres sees adults and children for all skin conditions, with particular expertise in rare and genetic skin diseases.',
         focus=['Rare skin disease', 'Genetic skin conditions', 'General dermatology']),
    # No headshot on the live directory (it uses a stock photo), so an initials avatar is shown
    dict(id='meeajun', name='Dr Beebee Meeajun', role=CD, letters='MBBS, BSc, MRCP', img=None, href=D('dr-beebee-meeajun'),
         bio='A consultant at Barking, Havering and Redbridge University Hospitals, Dr Meeajun sees patients with general dermatology conditions and skin cancer, and takes time to understand how a condition affects daily life.',
         focus=['General dermatology', 'Skin cancer']),
]


def initials(name):
    parts = [w for w in name.split() if w not in ('Dr', 'Professor', 'Miss')]
    return parts[0][0] + parts[-1][0]


def team_tab(i, t):
    sel = 'true' if i == 0 else 'false'
    tab = '' if i == 0 else ' tabindex="-1"'
    if t['img']:
        pic = f'<img src="/assets/img/team/{t["img"]}-thumb.webp" alt="" width="62" height="62" loading="lazy" />'
    else:
        pic = f'<span class="team__init" aria-hidden="true">{initials(t["name"])}</span>'
    sub = f'{e(t["focus"][0])}, {e(t["focus"][1]).lower()}'
    return (f'            <button class="team__tab" type="button" role="tab" id="tt-{t["id"]}" aria-controls="tp-{t["id"]}" aria-selected="{sel}"{tab}>\n'
            f'              {pic}\n'
            f'              <span><strong>{e(t["name"])}</strong><span>{sub}</span></span>\n'
            f'            </button>')


def team_panel(i, t):
    hidden = '' if i == 0 else ' hidden'
    focus = ''.join(f'<li>{e(f)}</li>' for f in t['focus'])
    if t['img']:
        photo = f'<img src="/assets/img/team/{t["img"]}.webp" alt="Portrait of {e(t["name"])}" width="640" height="800" loading="lazy" />'
    else:
        photo = f'<span class="team__init team__init--lg" aria-hidden="true">{initials(t["name"])}</span>'
    letters = f'<p class="team__letters">{e(t["letters"])}</p>' if t['letters'] else ''
    return (f'        <div class="team__panel" role="tabpanel" id="tp-{t["id"]}" aria-labelledby="tt-{t["id"]}"{hidden}>\n'
            f'          <figure class="team__photo">{photo}</figure>\n'
            f'          <div class="team__card">\n'
            f'            <h3>{e(t["name"])}</h3>\n'
            f'            <p class="team__role">{e(t["role"])}</p>\n'
            f'            {letters}\n'
            f'            <p class="bio">{e(t["bio"])}</p>\n'
            f'            <ul class="team__focus" aria-label="Special interests">{focus}</ul>\n'
            f'            <p class="team__ctas"><a class="btn btn--navy" href="#book" data-consultant="{e(t["name"])}">Book with {e(t["name"])}</a><a class="textlink" href="{t["href"]}">Full profile</a></p>\n'
            f'          </div>\n'
            f'        </div>')
