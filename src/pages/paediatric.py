"""Paediatric dermatology landing page: /paediatric-dermatology/"""
SLUG = 'paediatric-dermatology'
OLD = 'https://thelondonskinandhairclinic.com'

# Google reviews to show, in order. The two reviews about children come first,
# then reviews about feeling at ease, quick appointments and clear explanations.
REVIEWS = [
    'Jas Jandu', 'Alexandra Hesse', 'Marriiia DeeStar', 'Izzy Karran', 'T D', 'Jordan Bertulis',
    'Jahangir Ahmed', 'Hannah Thornton', 'Truth Prevails', 'Tree Tops', 'Daniel Coelho', 'David Cannon',
    'Claudia Bragman', 'Juliet Ingram', 'Thao Le', 'Natacha McManus', 'Merymelek',
]

# The 11 dermatologists the live directory lists for "Child (Under 18)"
# (find-a-dermatologist/?_p54864655=child-under-18), paediatric leads first.
TEAM_IDS = ['oldham', 'crawley', 'simpson', 'vabres', 'scott', 'fuller', 'mashayekhi', 'meeajun', 'wade', 'clayton', 'ahmed']

# Child-focused bios, written from each dermatologist's profile page
TEAM_OVERRIDES = {
    'oldham': dict(
        bio='Lead for paediatric dermatology at The Royal London Hospital, Barts Health, Dr Oldham sees babies, children and teenagers with eczema, psoriasis, acne and rare blistering and inflammatory conditions, with expertise in skin of colour.',
        focus=['Paediatric lead', 'Eczema', 'Rare skin disease', 'Skin of colour']),
    'crawley': dict(
        bio='Lead Clinician for the Paediatric Service at University College Hospital, Dr Crawley sees children and young people with eczema, psoriasis, acne, moles and lumps and bumps, and performs minor procedures.',
        focus=['Paediatric lead', 'Eczema', 'Psoriasis', 'Moles']),
    'simpson': dict(
        bio='A consultant at Chelsea and Westminster with a special interest in paediatric dermatology, Dr Simpson sees birthmarks, vascular lesions, warts and molluscum, as well as eczema, psoriasis and acne.',
        focus=['Birthmarks', 'Molluscum', 'Warts', 'Eczema']),
    'vabres': dict(
        bio='Internationally recognised for his work in paediatric dermatology and rare genetic skin diseases, Professor Vabres sees babies and children for all skin conditions.',
        focus=['Paediatric dermatology', 'Rare genetic skin disease', 'General dermatology']),
    'scott': dict(
        bio='Dr Scott sees adults and children, and specialises in paediatric dermatology, acne, eczema, psoriasis, skin allergies, warts and mole checks.',
        focus=['Paediatric dermatology', 'Eczema', 'Acne', 'Warts']),
    'fuller': dict(
        bio='Educational and Network Lead for Dermatology at Homerton Hospital, Dr Fuller treats children and adults with eczema, psoriasis, acne and other inflammatory skin conditions.',
        focus=['Eczema', 'Psoriasis', 'Acne']),
    'mashayekhi': dict(
        bio='A UK-trained consultant at West Hertfordshire Hospitals NHS Trust, Dr Mashayekhi sees children for all skin conditions, including acne, eczema, psoriasis, vitiligo, nail disease and urticaria.',
        focus=['Eczema', 'Vitiligo', 'Urticaria', 'Acne']),
    'meeajun': dict(
        bio='Dr Meeajun sees infants, children and teenagers for all skin conditions, and takes time to understand how a skin problem affects daily life for the whole family.',
        focus=['Infants', 'General dermatology']),
    'wade': dict(
        bio='Dr Wade specialises in hair loss and scalp conditions in children as well as adults, and has published on disorders of hair in infants and children. He also treats acne and general skin conditions.',
        focus=['Hair loss', 'Scalp conditions', 'Acne']),
    'clayton': dict(
        bio='Dr Clayton treats children and adults at West Middlesex and Chelsea and Westminster hospitals, with a special interest in hair loss and scalp conditions such as alopecia areata.',
        focus=['Alopecia areata', 'Scalp conditions', 'General dermatology']),
    'ahmed': dict(
        bio='Dr Ahmed sees children and young people with hair and scalp conditions, including alopecia areata, and has particular expertise in the emotional effects of skin disease.',
        focus=['Hair loss', 'Young people', 'Psychodermatology']),
}

BA_CASES = [
    ('Childhood eczema', 'Case photos and description to be added'),
    ('Molluscum', 'Case photos and description to be added'),
    ('Warts', 'Case photos and description to be added'),
    ('Infantile haemangioma', 'Case photos and description to be added'),
    ('Teenage acne', 'Case photos and description to be added'),
    ('Alopecia areata', 'Case photos and description to be added'),
]

P = '/assets/img/photos'
A = '/assets/img/ai'
TREATMENTS = [
    ('Eczema care plans', 'Step-by-step plans with emollients, prescription creams and wet wrap techniques, plus advanced treatment for severe eczema that has not settled.', f'{A}/p-emollient.webp', f'{A}/p-baby-eczema-sm.webp', 'A parent smoothing cream onto a child’s arm'),
    ('Patch and allergy testing', 'Testing finds the triggers behind contact dermatitis and allergic rashes, so you know exactly what to avoid at home and at school.', f'{A}/q-patch-test.webp', f'{A}/q-child-hives-sm.webp', 'A dermatologist placing patch test strips on a boy’s back while his mother holds his hand'),
    ('Warts and molluscum treatment', 'Many cases clear on their own. When they spread or cause discomfort, we offer gentle options including creams and cryotherapy.', f'{A}/p-warts.webp', f'{A}/p-molluscum-sm.webp', 'A child’s hand resting in a parent’s palm'),
    ('Birthmarks and haemangiomas', 'Early assessment of infantile haemangiomas and other birthmarks, with treatment and close monitoring when it is needed.', f'{A}/p-haemangioma.webp', f'{P}/baby-exam-sm.webp', 'A smiling baby lying on a blanket'),
    ('Teenage acne and isotretinoin', 'Prescription plans for teenage acne, including consultant-supervised isotretinoin (Roaccutane) for severe or scarring acne.', f'{A}/p-teen-acne.webp', f'{A}/q-teen-exam-sm.webp', 'A teenage boy looking at his phone'),
    ('Hair loss and scalp conditions', 'Diagnosis and treatment for alopecia areata, scalp ringworm and flaky scalp, by dermatologists who specialise in hair.', f'{A}/p-alopecia.webp', f'{P}/child-scope-sm.webp', 'A mother gently parting her daughter’s hair'),
    ('Skin biopsy and minor procedures', 'When a sample or removal is needed, it is carried out under local anaesthetic in our own treatment rooms, with a calm, unhurried approach.', f'{P}/surgery-room.webp', f'{A}/pathology-sm.webp', 'The clinic’s treatment room'),
]

FAQS = [
    ('What ages do your paediatric dermatologists see?',
     'Our dermatologists see babies, children and teenagers. Some see children from birth and others from a set age, so tell us your child’s age when you book and we will match you with the right consultant.', None),
    ('Do I need a GP referral for my child?',
     'No. If you are self-paying, you can book directly with a consultant dermatologist. If your child is covered by private health insurance, check with your insurer first, as many require a GP referral before they cover the fees.', None),
    ('How do you help children feel at ease?',
     'Our consultants are used to working with children and take time to explain things in a way they understand. Appointments are unhurried, and younger patients can use the play corner while you talk.', None),
    ('How quickly can my child be seen?',
     'We offer appointments Monday to Saturday, including evenings, so you can often avoid missing school. If you are self-paying and happy to see any of our dermatologists, we can often book you in within a few days.', None),
    ('How much does a paediatric dermatology consultation cost?',
     'A new patient consultation for a skin condition is £300, and a follow-up is £255. Tests, procedures and prescribed medication are charged separately, and we will always explain any costs first.', ('View the full fee guide', f'{OLD}/fee-guide/')),
    ('Can you bill our family health insurance?',
     'Yes. If your child is covered by one of our approved insurers, we bill them directly with a valid membership number and authorisation code. Without an authorisation code, you pay on the day and we give you an itemised invoice to claim back.', ('Read the insured patient guide', f'{OLD}/insured-patient-guide/')),
    ('Do you offer video consultations for children?',
     'Yes. Many of our dermatologists offer video consultations, which can work well for follow-ups. A face to face visit is best when your child’s skin needs a close examination.', None),
    ('I am looking for a paediatric dermatologist near me. Where are you?',
     'We are at 233 High Holborn, a one-minute walk from Holborn station, which makes us easy to reach from across London on the Central and Piccadilly lines.', ('Get directions', 'https://www.google.com/maps/dir/?api=1&destination=233+High+Holborn+London+WC1V+7DN')),
]
