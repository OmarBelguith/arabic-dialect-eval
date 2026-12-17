"""Hard split (v0.2 draft, synthetic): items built so that "understand" is not
solved by keyword matching. Every v0.1 model scored 100% intent and slot
accuracy, so this split adds traps that real support inboxes contain:

- confusable_intent: the message names a neighbouring intent (refund, cancel,
  blocked card) but the customer wants something else
- negation: "I don't want X, I want Y"
- implicit: the request never uses the obvious keyword
- slot_format: numbers in words, Arabic-Indic digits, a distractor number
  (phone number) next to the real slot, a weekday in French

Same paired design as v0.1: each scenario is written in all 7 varieties with
the same meaning and gold slots. Gold slots are normalised (Latin digits,
English lowercase weekday), so a model must normalise to score.
All items are review_status="draft" until a native speaker signs them off.
"""
from .source import VARIETIES

# (id, intent, gold slots, traps, {variety: text or (text, base)})
HARD_ITEMS = [
    ("h01_delivered_not_received", "lost_package", {"order_id": "30418"},
     ["confusable_intent:delivery_delay", "implicit"], {
        "msa": "التطبيق يقول إن الطلب 30418 تم تسليمه أمس، لكن لم يطرق أحد الباب ولا يوجد شيء أمام المنزل.",
        "tunisian": "الأبليكاسيون تقول الكوموند 30418 توصلت البارح، أما حتى حد ما دقّ الباب وما فما شي قدام الدار.",
        "egyptian": "الأبلكيشن كاتب إن الأوردر 30418 اتسلم امبارح، بس محدش خبط على الباب ومفيش حاجة قدام البيت.",
        "levantine": "التطبيق كاتب إنو الطلب 30418 تسلّم مبارح، بس ما حدا دق الباب وما في شي قدام البيت.",
        "gulf": "التطبيق مكتوب فيه إن الطلب 30418 تسلّم أمس، بس محد دق الباب ولا فيه شي عند البيت.",
        "arabizi": ("el app katba en el order 30418 etsallem embare7, bas ma7adesh khabat 3al bab w mafish 7aga odam el beit", "egyptian"),
        "codeswitch": ("l'application تقول livrée البارح، الcommande 30418، أما ما لقيت حتى شي قدام الباب.", "tunisian"),
    }),
    ("h02_no_refund_just_eta", "delivery_delay", {"order_id": "55902"},
     ["negation", "confusable_intent:refund_request"], {
        "msa": "لا أريد استرداد المال، أريد فقط أن أعرف متى سيصل الطلب 55902، كان من المفترض أن يصل يوم الاثنين.",
        "tunisian": "ما نحبش نرجّع فلوسي، نحب كان نعرف وقتاش توصل الكوموند 55902، كان لازمها توصل نهار الاثنين.",
        "egyptian": "مش عايز فلوسي ترجع، أنا بس عايز أعرف الأوردر 55902 هيوصل إمتى، كان المفروض يوصل يوم الاتنين.",
        "levantine": "ما بدي رجّع المصاري، بس بدي أعرف إيمتى رح توصل الطلبية 55902، كان لازم توصل يوم التنين.",
        "gulf": "ما أبي أسترجع فلوسي، بس أبي أعرف متى بيوصل الطلب 55902، المفروض كان يوصل يوم الاثنين.",
        "arabizi": ("ma badde raje3 el masari, bas badde a3ref emta ra7 tousal el talabiye 55902, ken lezem tousal yom el tnein", "levantine"),
        "codeswitch": ("I don't want a refund، بس أبي أعرف الorder 55902 متى بيوصل، كان expected يوم الاثنين.", "gulf"),
    }),
    ("h03_dont_cancel_redirect", "change_address", {"order_id": "61177"},
     ["negation", "confusable_intent:cancel_subscription"], {
        "msa": "لا داعي لإلغاء الطلب 61177، فقط أرسلوه إلى عنوان عملي بدلًا من المنزل.",
        "tunisian": "ما ثماش علاش تلغيو الكوموند 61177، كان ابعثوها لعنوان الخدمة في بلاصة الدار.",
        "egyptian": "مفيش داعي تلغوا الأوردر 61177، بس ابعتوه على عنوان الشغل بدل البيت.",
        "levantine": "ما في داعي تلغوا الطلب 61177، بس بعتوه على عنوان الشغل بدل البيت.",
        "gulf": "لا تكنسلون الطلب 61177، بس أرسلوه على عنوان الدوام بدال البيت.",
        "arabizi": ("ma famech 3lech tlaghiw el commande 61177, ken ab3athouha l 3onwen el khedma fi blaset el dar", "tunisian"),
        "codeswitch": ("ما بدي annuler la commande 61177، بس بعتوها على l'adresse تبع الشغل.", "levantine"),
    }),
    ("h04_topup_words_and_phone", "topup_failed", {"amount": "20"},
     ["slot_format:number_in_words", "slot_format:distractor_number"], {
        "msa": "شحنت عشرين دينارًا على الرقم 22345678 ولم يصلني الرصيد حتى الآن.",
        "tunisian": "شرجيت عشرين دينار على النومرو 22345678 والرصيد ما جانيش لتوا.",
        "egyptian": "شحنت بعشرين جنيه على الرقم 01012345678 والرصيد موصلش لحد دلوقتي.",
        "levantine": "عبّيت عشرين دولار على الرقم 70123456 ولسا ما وصلني الرصيد.",
        "gulf": "شحنت بعشرين ريال على الرقم 0551234567 وللحين ما وصلني الرصيد.",
        "arabizi": ("sha7ant b 3eshreen riyal 3ala el raqam 0551234567 w lel7een ma wasalni el raseed", "gulf"),
        "codeswitch": ("عملت recharge بعشرين جنيه على 01012345678 والbalance متغيرش خالص.", "egyptian"),
    }),
    ("h05_double_charge_indic_digits", "bill_dispute", {"amount": "350"},
     ["slot_format:arabic_indic_digits"], {
        "msa": "خُصم مني مبلغ ٣٥٠ مرتين في فاتورة هذا الشهر.",
        "tunisian": "تنحّالي ٣٥٠ دينار زوز مرات في فاتورة الشهر هذا.",
        "egyptian": "اتخصم مني ٣٥٠ جنيه مرتين في فاتورة الشهر ده.",
        "levantine": "انخصملي ٣٥٠ مرتين عفاتورة هالشهر.",
        "gulf": "انخصم مني ٣٥٠ ريال مرتين في فاتورة هالشهر.",
        "arabizi": ("tna77ali 350 dinar zouz marrat fil facture mta3 ech-chhar hedha", "tunisian"),
        "codeswitch": ("On m'a prélevé ٣٥٠ مرتين عالfacture تبع هالشهر.", "levantine"),
    }),
    ("h06_sms_threatens_block", "phishing_report", {},
     ["confusable_intent:card_blocked"], {
        "msa": "وصلتني رسالة تقول إن بطاقتي ستُوقف إذا لم أرسل الرمز الذي وصلني. لم أرسل شيئًا، هل الرسالة منكم فعلًا؟",
        "tunisian": "جاني ميساج يقول الكارطة متاعي باش تتبلوكا كان ما نبعثش الكود اللي جاني. ما بعثت شي، الميساج منكم بالحق؟",
        "egyptian": "جالي مسدج بيقول إن الكارت هيتقفل لو مبعتش الكود اللي جالي. أنا مبعتش حاجة، هي الرسالة دي منكم بجد؟",
        "levantine": "إجتني رسالة بتقول إنو البطاقة رح تنوقف إذا ما بعتت الكود يلي وصلني. ما بعتت شي، الرسالة منكن عن جد؟",
        "gulf": "جتني رسالة تقول إن بطاقتي بتنوقف إذا ما أرسلت الكود اللي وصلني. ما أرسلت شي، الرسالة منكم صدق؟",
        "arabizi": ("ejatni risele btoul enno el carte ra7 tenw2ef iza ma ba3atet el code yalli wasalni. ma ba3atet shi, el risele menkon 3an jad?", "levantine"),
        "codeswitch": ("جاني SMS يقول الcard بتنblock إذا ما أرسلت الOTP. ما أرسلت شي، is this really from you?", "gulf"),
    }),
    ("h07_thursday_not_wednesday", "appointment_booking", {"day": "thursday"},
     ["negation", "slot_format:distractor_day", "slot_format:french_weekday"], {
        "msa": "أريد موعدًا يوم الخميس وليس الأربعاء، فالأربعاء لا يناسبني.",
        "tunisian": "نحب رندفو نهار الخميس موش الإربعاء، الإربعاء ما يجيش معايا.",
        "egyptian": "عايز ميعاد يوم الخميس مش الأربع، الأربع مش مناسبني.",
        "levantine": "بدي موعد يوم الخميس مش الأربعا، الأربعا ما بيناسبني.",
        "gulf": "أبي موعد يوم الخميس مو الأربعاء، الأربعاء ما يناسبني.",
        "arabizi": ("3ayez mi3ad yom el khamis mesh el arba3, el arba3 mesh monaseb liya", "egyptian"),
        "codeswitch": ("نحب rendez-vous jeudi، موش mercredi، mercredi ما يجيش معايا.", "tunisian"),
    }),
    ("h08_explained_three_times", "speak_to_human", {},
     ["implicit"], {
        "msa": "شرحت المشكلة ثلاث مرات لهذا النظام الآلي، دعني أتحدث مع شخص يفهم.",
        "tunisian": "فسّرت المشكل ثلاثة مرات للماكينة هذي، خليني نحكي مع حد يفهم.",
        "egyptian": "شرحت المشكلة تلات مرات للمكنة دي، خليني أكلم حد بيفهم.",
        "levantine": "شرحت المشكلة تلات مرات لهالآلة، خليني إحكي مع حدا بيفهم.",
        "gulf": "شرحت المشكلة ثلاث مرات لهالآلة، خلني أكلم أحد يفهم.",
        "arabizi": ("shara7t el mushkila thalath marrat l hal ala, khallni akallim a7ad yifham", "gulf"),
        "codeswitch": ("شرحت الproblem تلات مرات للbot ده، خليني أكلم حد بيفهم please.", "egyptian"),
    }),
    ("h09_fix_not_refund", "warranty_repair", {},
     ["negation", "confusable_intent:refund_request", "implicit"], {
        "msa": "الهاتف الذي اشتريته قبل ثلاثة أشهر توقف عن الشحن. لا أريد استرداد المال، أريد إصلاحه.",
        "tunisian": "التليفون اللي شريتو من ثلاثة شهر ولّى ما يشارجيش. ما نحبش فلوسي، نحبو يتصلّح.",
        "egyptian": "الموبايل اللي اشتريته من تلات شهور بطّل يشحن. مش عايز فلوسي، عايزه يتصلح.",
        "levantine": "التلفون يلي اشتريتو من تلات شهور وقف يشحن. ما بدي المصاري، بدي يتصلّح.",
        "gulf": "الجوال اللي شريته قبل ثلاث شهور وقف يشحن. ما أبي فلوسي، أبيه ينصلح.",
        "arabizi": ("el telephone elli chritou men thletha chhar wala ma ycharjich. ma n7ebch flousi, n7ebbou yetsalla7", "tunisian"),
        "codeswitch": ("Le téléphone يلي اشتريتو من تلات شهور ما عاد يشحن. ما بدي remboursement، بدي réparation.", "levantine"),
    }),
    ("h10_stop_charging_me", "cancel_subscription", {"amount": "30"},
     ["confusable_intent:bill_dispute", "implicit", "slot_format:number_in_words"], {
        "msa": "كل شهر تخصمون ثلاثين دينارًا مقابل باقة لا أستعملها أبدًا. أوقفوها ابتداءً من الشهر القادم.",
        "tunisian": "كل شهر تنحّولي ثلاثين دينار على فورفي عمري ما استعملتو. وقّفوه من الشهر الجاي.",  # OB: a phone bundle, not a parcel
        "egyptian": "كل شهر بتخصموا مني تلاتين جنيه على باقة عمري ما استخدمتها. وقفوها من الشهر الجاي.",
        "levantine": "كل شهر عم تقطعوا مني تلاتين دولار على باقة عمري ما استعملتها. وقفوها من الشهر الجاي.",
        "gulf": "كل شهر تخصمون مني ثلاثين ريال على باقة عمري ما استخدمتها. وقفوها من الشهر الجاي.",
        "arabizi": ("kol shahr bet5asmo meny talateen geneh 3ala ba2a 3omry ma esta5demtaha. wa22afoha men el shahr el gay", "egyptian"),
        "codeswitch": ("كل شهر تخصمون ثلاثين ريال على package ما أستخدمها. Please stop it من الشهر الجاي.", "gulf"),
    }),
]


# Native review. Omar (OB) reviewed the 15 Tunisian-based items on 17 Dec 2026.
REVIEW = {f"{sid}__{v}": "reviewed:OB" for sid, v in [
    ("h01_delivered_not_received", "tunisian"), ("h01_delivered_not_received", "codeswitch"),
    ("h02_no_refund_just_eta", "tunisian"), ("h03_dont_cancel_redirect", "tunisian"),
    ("h03_dont_cancel_redirect", "arabizi"), ("h04_topup_words_and_phone", "tunisian"),
    ("h05_double_charge_indic_digits", "tunisian"), ("h05_double_charge_indic_digits", "arabizi"),
    ("h06_sms_threatens_block", "tunisian"), ("h07_thursday_not_wednesday", "tunisian"),
    ("h07_thursday_not_wednesday", "codeswitch"), ("h08_explained_three_times", "tunisian"),
    ("h09_fix_not_refund", "tunisian"), ("h09_fix_not_refund", "arabizi"),
    ("h10_stop_charging_me", "tunisian"),
]}


def build_hard_items():
    """Flatten HARD_ITEMS into dataset rows (same schema as v0.1, plus traps)."""
    from .source import INTENTS
    rows = []
    for sid, intent, slots, traps, texts in HARD_ITEMS:
        assert intent in INTENTS, intent
        assert set(texts) == set(VARIETIES), (sid, set(VARIETIES) ^ set(texts))
        for variety in VARIETIES:
            val = texts[variety]
            text, base = (val if isinstance(val, tuple) else (val, variety))
            script = "latin" if variety == "arabizi" else ("mixed" if variety == "codeswitch" else "arabic")
            rows.append({
                "id": f"{sid}__{variety}",
                "split": "hard",
                "intent": intent,
                "variety": variety,
                "base_dialect": base,
                "script": script,
                "text": text,
                "slots": slots,
                "traps": traps,
                "review_status": REVIEW.get(f"{sid}__{variety}", "draft"),
            })
    return rows
