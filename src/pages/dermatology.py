"""Adult dermatology landing page: /dermatology/"""
SLUG = 'dermatology'
OLD = 'https://thelondonskinandhairclinic.com'

# Google reviews to show, in order (names from src/data/reviews.json)
REVIEWS = ['Tree Tops', 'Marriiia DeeStar', 'Thao Le', 'Truth Prevails', 'Claudia Bragman', 'Catherine Marks', 'Daniel Coelho', 'Hannah Thornton', 'Peter Symonds', 'Jahangir Ahmed', 'T D', 'Juliet Ingram', 'Jas Jandu', 'David Cannon', 'Luke Fry', 'Merymelek', 'Natacha McManus', 'Jordan Bertulis', 'Izzy Karran']

# All 23 dermatologists, in the order of src/team.py
TEAM_IDS = None
TEAM_OVERRIDES = {}

BA_CASES = [
    ('Adult acne', 'Case photos and description to be added'),
    ('Rosacea', 'Case photos and description to be added'),
    ('Psoriasis', 'Case photos and description to be added'),
    ('Eczema', 'Case photos and description to be added'),
    ('Pigmentation', 'Case photos and description to be added'),
    ('Keloid scar', 'Case photos and description to be added'),
]
P = '/assets/img/photos'
A = '/assets/img/ai'
TREATMENTS = [
    ('Mole mapping and skin cancer checks', 'Full-body dermoscopy and digital mole mapping track changes over time, so suspicious moles are caught early and removed when needed.', f'{P}/mole-check.webp', f'{A}/dermatoscope.webp', 'A dermatologist checking moles on a patient’s back'),
    ('Skin biopsy and pathology', 'A small sample taken under local anaesthetic gives a definite diagnosis. One invoice covers the procedure and the laboratory analysis.', f'{P}/surgery.webp', f'{A}/pathology-sm.webp', 'A dermatologist performing a skin procedure'),
    ('Skin surgery and lesion removal', 'Cysts, moles and skin cancers such as BCC are removed in our own surgical theatre, with careful attention to scarring.', f'{P}/surgery-room.webp', f'{P}/surgery-sm.webp', 'The clinic’s surgical theatre'),
    ('Cryotherapy', 'Liquid nitrogen freezing for warts, seborrhoeic keratoses and pre-cancerous sun damage, usually completed in minutes.', f'{P}/cryo.webp', f'{P}/cryo-smile-sm.webp', 'A dermatologist treating a patient with cryotherapy'),
    ('Phototherapy', 'Narrowband UVB light treatment in our full-body cabinet for psoriasis, eczema, vitiligo and other inflammatory skin conditions.', f'{P}/phototherapy-booth.webp', f'{A}/psoriasis-sm.webp', 'A patient in the phototherapy cabinet'),
    ('Photodynamic therapy', 'A light-activated cream treats actinic keratoses and some superficial skin cancers without surgery.', f'{P}/phototherapy-laser.webp', f'{A}/skin-macro-sm.webp', 'A clinician delivering light treatment to a patient’s arm'),
    ('Acne treatment and isotretinoin', 'Prescription plans for adult and hormonal acne, including consultant-supervised isotretinoin (Roaccutane) and light-based options.', f'{A}/acne-mirror.webp', f'{A}/blog-hormonal-acne.webp', 'A woman checking her skin in a mirror'),
    ('Patch and allergy testing', 'Patch testing identifies the triggers behind contact dermatitis, so you know exactly what to avoid.', f'{P}/skin-exam-arm.webp', f'{A}/urticaria-sm.webp', 'A dermatologist examining a patient’s forearm'),
]


FAQS = [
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

