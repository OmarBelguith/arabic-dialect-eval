"""Source of truth for the dataset (v0.1, synthetic).

Design: PAIRED items. Each customer-support intent is written once in each of
7 varieties, with the same meaning and the same slot values. Because only the
variety changes, the drop from MSA to a dialect is a clean measure of the
"dialect gap" for a model (an issue flagged in recent Darija/Tunisian work,
which had no same-meaning single-register baseline).

All text is written from scratch for this kit. No real user data.
Every item ships with review_status="draft" until a native speaker of that
variety signs it off (see docs/REVIEW.md).

variety  -> one of VARIETIES
base     -> the spoken dialect behind the text (for arabizi / codeswitch)
"""

VARIETIES = ["msa", "tunisian", "egyptian", "levantine", "gulf", "arabizi", "codeswitch"]
DIALECTS = ["msa", "tunisian", "egyptian", "levantine", "gulf"]

INTENTS = {
    "refund_request": "Customer wants money back for an order",
    "delivery_delay": "Order is late and has not arrived yet",
    "card_blocked": "Bank card is blocked or not working",
    "password_reset": "Forgot password / cannot log in",
    "internet_outage": "Home internet is down",
    "bill_dispute": "Charged twice or wrong amount on a bill",
    "change_address": "Change the delivery address",
    "cancel_subscription": "Cancel a subscription",
    "leave_balance": "How many leave (vacation) days are left",
    "salary_date": "When salary is paid",
    "appointment_booking": "Book an appointment",
    "phishing_report": "Suspicious message asking for personal or card data",
    "topup_failed": "Mobile top-up paid but credit not received",
    "product_availability": "Is a product available in a size",
    "complaint_staff": "Complaint about a rude employee",
    "warranty_repair": "Broken device, does warranty cover it",
    "flight_change": "Change a flight date",
    "loan_info": "Personal loan conditions and monthly installments",
    "lost_package": "Package marked delivered but not received",
    "speak_to_human": "Wants a human agent, not a bot",
}

# (intent, gold slots, {variety: text or (text, base)})
# For arabizi and codeswitch the tuple carries the base dialect.
ITEMS = [
    ("refund_request", {"order_id": "48213"}, {
        "msa": "أرغب في استرداد ثمن الطلب رقم 48213 لأن المنتج وصل تالفًا.",
        "tunisian": "نحب نرجّع فلوسي متاع الكوموند 48213، المنتوج جاني مكسّر.",
        "egyptian": "عايز فلوسي ترجع في الأوردر رقم 48213، المنتج وصل بايظ.",
        "levantine": "بدي رجّع مصرياتي عالطلب رقم 48213، الغرض وصل مكسور.",
        "gulf": "أبي أسترجع فلوسي حق الطلب رقم 48213، المنتج وصلني خربان.",
        "arabizi": ("n7eb nraja3 flousi mta3 el commande 48213, el produit jeni mkasser", "tunisian"),
        "codeswitch": ("نحب نعمل remboursement للcommande 48213، le produit وصل cassé.", "tunisian"),
    }),
    ("delivery_delay", {"order_id": "77120"}, {
        "msa": "طلبي رقم 77120 تأخر أسبوعًا كاملًا ولم يصل بعد، أين هو؟",
        "tunisian": "الكوموند 77120 تعطلت جمعة كاملة ومازالت ما وصلتش، وينها؟",
        "egyptian": "الأوردر 77120 متأخر أسبوع كامل ولسه موصلش، هو فين؟",
        "levantine": "الطلبية 77120 صرلها جمعة متأخرة ولسا ما وصلت، وينها؟",
        "gulf": "الطلب 77120 متأخر أسبوع كامل وللحين ما وصل، وينه؟",
        "arabizi": ("el order 77120 mt2a5ar osbo3 kamel w lessa mawsalsh, howa fen?", "egyptian"),
        "codeswitch": ("الorder 77120 delayed صار له أسبوع، وما فيه أي tracking update.", "gulf"),
    }),
    ("card_blocked", {}, {
        "msa": "بطاقتي البنكية موقوفة ولا أستطيع الدفع بها، ماذا أفعل؟",
        "tunisian": "الكارطة متاعي تبلوكات وما نجمش نخلّص بيها، شنوة نعمل؟",
        "egyptian": "الكارت بتاعي اتوقف ومش عارف أدفع بيه، أعمل إيه؟",
        "levantine": "البطاقة تبعي انوقفت وما عم بقدر إدفع فيها، شو لازم أعمل؟",
        "gulf": "بطاقتي انوقفت وما أقدر أدفع فيها، وش أسوي؟",
        "arabizi": ("el carte ta3ti n2afalet w ma 3am be2dar edfa3 fiya, shu lezem a3mel?", "levantine"),
        "codeswitch": ("ma carte bloquée من مبارح، وما عم تمشي ولا transaction.", "levantine"),
    }),
    ("password_reset", {}, {
        "msa": "نسيت كلمة المرور الخاصة بحسابي، كيف أعيد تعيينها؟",
        "tunisian": "نسيت كلمة السر متاع الكونت متاعي، كيفاش نبدّلها؟",
        "egyptian": "نسيت الباسورد بتاع الأكونت، أغيّره إزاي؟",
        "levantine": "نسيت كلمة السر تبع حسابي، كيف بغيّرها؟",
        "gulf": "نسيت الرمز السري حق حسابي، شلون أغيّره؟",
        "arabizi": ("nseet el password 7ag 7sabi, shlon aghayra?", "gulf"),
        "codeswitch": ("نسيت الpassword ومش بيجيلي الreset link على الإيميل.", "egyptian"),
    }),
    ("internet_outage", {}, {
        "msa": "الإنترنت في المنزل منقطع منذ يومين.",
        "tunisian": "الكونيكسيون في الدار مقصوصة عندها يومين.",
        "egyptian": "النت في البيت فاصل بقاله يومين.",
        "levantine": "الإنترنت بالبيت مقطوع صرلو يومين.",
        "gulf": "النت في البيت مقطوع له يومين.",
        "arabizi": ("el connexion fi dar ma9soussa 3andha youmin", "tunisian"),
        "codeswitch": ("الwifi في الدار coupé عندو يومين، والvoyant متاع الmodem أحمر.", "tunisian"),
    }),
    ("bill_dispute", {"amount": "45"}, {
        "msa": "تم خصم مبلغ 45 دينارًا من حسابي مرتين على الفاتورة نفسها.",
        "tunisian": "خلّصت الفاتورة وتنحاولي 45 دينار زوز مرات.",
        "egyptian": "اتخصم مني 45 جنيه مرتين في نفس الفاتورة.",
        "levantine": "انخصموا مني 45 دولار مرتين عنفس الفاتورة.",
        "gulf": "انخصم مني 45 ريال مرتين على نفس الفاتورة.",
        "arabizi": ("et5asam meni 45 geneh marten fi nafs el fatoura", "egyptian"),
        "codeswitch": ("انخصم مني 45 ريال double charge على نفس الbill.", "gulf"),
    }),
    ("change_address", {}, {
        "msa": "أريد تغيير عنوان التوصيل إلى عنواني الجديد.",
        "tunisian": "نحب نبدّل العنوان متاع التوصيل للدار الجديدة.",
        "egyptian": "عايز أغيّر عنوان التوصيل لعنواني الجديد.",
        "levantine": "بدي غيّر عنوان التوصيل لعنواني الجديد.",
        "gulf": "أبي أغيّر عنوان التوصيل لعنواني الجديد.",
        "arabizi": ("badde ghayyer 3enwen el tawsil la 3enwene el jdid", "levantine"),
        "codeswitch": ("نحب نبدّل l'adresse de livraison، بدّلت الدار.", "tunisian"),
    }),
    ("cancel_subscription", {}, {
        "msa": "أريد إلغاء اشتراكي الشهري فورًا.",
        "tunisian": "نحب نبطّل الأبونمو متاعي الشهري توّا.",
        "egyptian": "عايز ألغي الاشتراك الشهري بتاعي دلوقتي.",
        "levantine": "بدي لغي اشتراكي الشهري هلّق.",
        "gulf": "أبي ألغي اشتراكي الشهري الحين.",
        "arabizi": ("n7eb nbattel l'abonnement mte3i tawa", "tunisian"),
        "codeswitch": ("عايز أعمل cancel للsubscription قبل ما يتجدد.", "egyptian"),
    }),
    ("leave_balance", {}, {
        "msa": "كم يومًا تبقّى لي من رصيد الإجازة السنوية؟",
        "tunisian": "قدّاش بقالي من نهار كونجي هالعام؟",
        "egyptian": "فاضلّي كام يوم أجازة السنة دي؟",
        "levantine": "قدّيش ضلّلي أيام إجازة هالسنة؟",
        "gulf": "كم يوم باقي لي إجازة هالسنة؟",
        "arabizi": ("fadly kam youm agaza el sana di?", "egyptian"),
        "codeswitch": ("قدّيش باقيلي jours de congé هالسنة؟", "levantine"),
    }),
    ("salary_date", {}, {
        "msa": "متى سيتم صرف الراتب هذا الشهر؟",
        "tunisian": "وقتاش تخرج الشهرية هالشهر؟",
        "egyptian": "المرتب هينزل امتى الشهر ده؟",
        "levantine": "إيمتى بينزل المعاش هالشهر؟",
        "gulf": "متى ينزل الراتب هالشهر؟",
        "arabizi": ("meta yinzil el ratib hal shahar?", "gulf"),
        "codeswitch": ("وقتاش يتخلّص le salaire هالشهر؟ تأخّر شوية.", "tunisian"),
    }),
    ("appointment_booking", {"day": "tuesday"}, {
        "msa": "أود حجز موعد مع الطبيب يوم الثلاثاء القادم.",
        "tunisian": "نحب ناخو رونديفو مع الطبيب نهار الثلاثاء الجاي.",
        "egyptian": "عايز أحجز ميعاد مع الدكتور يوم التلات الجاي.",
        "levantine": "بدي احجز موعد عند الحكيم يوم التلاتا الجاي.",
        "gulf": "أبي أحجز موعد عند الدكتور يوم الثلاثاء الجاي.",
        "arabizi": ("n7eb na5ou rendez-vous m3a tbib nhar thletha jey", "tunisian"),
        "codeswitch": ("أبي أبوك appointment مع الدكتور يوم Tuesday الجاي.", "gulf"),
    }),
    ("phishing_report", {}, {
        "msa": "وصلتني رسالة مشبوهة تطلب رقم بطاقتي البنكية، هل هي منكم؟",
        "tunisian": "جاتني ميساج غريبة تطلب نومرو الكارطة متاعي، هي من عندكم؟",
        "egyptian": "جالي مسدج غريبة بتطلب رقم الكارت بتاعي، دي منكم؟",
        "levantine": "إجتني رسالة غريبة عم تطلب رقم بطاقتي، هيدي منكن؟",
        "gulf": "جتني رسالة غريبة تطلب رقم بطاقتي، هي منكم؟",
        "arabizi": ("ejetne message ghariba 3am totlob ra2em el carte, hayde menkon?", "levantine"),
        "codeswitch": ("جالي SMS فيه link بيطلب الcard number، ده scam؟", "egyptian"),
    }),
    ("topup_failed", {"amount": "20"}, {
        "msa": "شحنت رصيد هاتفي بمبلغ 20 لكن الرصيد لم يُضَف.",
        "tunisian": "عبّيت 20 دينار رصيد والرصيد ما جانيش.",
        "egyptian": "شحنت كارت بـ20 جنيه والرصيد منزلش.",
        "levantine": "عبّيت 20 دولار رصيد وما وصلني شي.",
        "gulf": "شحنت 20 ريال رصيد وما وصلني شي.",
        "arabizi": ("3abbit 20 dinar recharge w ma jeni chay", "tunisian"),
        "codeswitch": ("عملت recharge بـ20 dollar وما نزل الsolde.", "levantine"),
    }),
    ("product_availability", {"size": "42"}, {
        "msa": "هل الحذاء الرياضي متوفر بمقاس 42؟",
        "tunisian": "الصبّاط الرياضي موجود نمرة 42؟",
        "egyptian": "الكوتشي ده موجود مقاس 42؟",
        "levantine": "هالصبّاط الرياضي في منّو قياس 42؟",
        "gulf": "الجوتي الرياضي متوفر مقاس 42؟",
        "arabizi": ("el kotchy da mawgood ma2as 42?", "egyptian"),
        "codeswitch": ("les baskets هاذوما موجودين pointure 42؟", "tunisian"),
    }),
    ("complaint_staff", {}, {
        "msa": "أريد تقديم شكوى بخصوص موظف تعامل معي بوقاحة في الفرع.",
        "tunisian": "نحب نعمل شكاية على موظف تكلّم معايا بقلة احترام في الفرع.",
        "egyptian": "عايز أقدّم شكوى في موظف كلّمني بقلة ذوق في الفرع.",
        "levantine": "بدي قدّم شكوى على موظف حكاني بقلة احترام بالفرع.",
        "gulf": "أبي أرفع شكوى على موظف كلّمني بقلة احترام في الفرع.",
        "arabizi": ("abi arfa3 shakwa 3ala mowadhaf kallamni b gillat e7tiram fel far3", "gulf"),
        "codeswitch": ("بدي أعمل complaint على employee كان rude معي بالbranch.", "levantine"),
    }),
    ("warranty_repair", {}, {
        "msa": "انكسرت شاشة هاتفي، هل يغطي الضمان الإصلاح؟",
        "tunisian": "الإيكران متاع التليفون تكسّر، الغارانتي تغطّيه؟",
        "egyptian": "شاشة الموبايل اتكسرت، الضمان بيغطيها؟",
        "levantine": "شاشة التلفون انكسرت، الكفالة بتغطّيها؟",
        "gulf": "شاشة الجوال انكسرت، الضمان يغطيها؟",
        "arabizi": ("l'ecran mta3 el telephone tkasser, el garantie tghattih?", "tunisian"),
        "codeswitch": ("الscreen حق الجوال انكسر، الwarranty يغطي الrepair؟", "gulf"),
    }),
    ("flight_change", {"day": "friday"}, {
        "msa": "أريد تغيير موعد رحلتي إلى يوم الجمعة.",
        "tunisian": "نحب نبدّل الرحلة متاعي لنهار الجمعة.",
        "egyptian": "عايز أغيّر ميعاد الطيارة ليوم الجمعة.",
        "levantine": "بدي غيّر موعد الرحلة ليوم الجمعة.",
        "gulf": "أبي أغيّر موعد رحلتي ليوم الجمعة.",
        "arabizi": ("badde ghayyer maw3ed el re7le la yom el jem3a", "levantine"),
        "codeswitch": ("نحب نبدّل la date du vol لنهار vendredi.", "tunisian"),
    }),
    ("loan_info", {}, {
        "msa": "ما شروط الحصول على قرض شخصي، وكم يكون القسط الشهري؟",
        "tunisian": "شنية الشروط باش ناخو كريدي، وقدّاش يجي القسط في الشهر؟",
        "egyptian": "إيه شروط القرض الشخصي، والقسط الشهري هيبقى كام؟",
        "levantine": "شو شروط القرض الشخصي، وقدّيش بيطلع القسط بالشهر؟",
        "gulf": "وش شروط القرض الشخصي، وكم يطلع القسط الشهري؟",
        "arabizi": ("eh shoroot el ard el sha5si, wel 2est el shahry haykoon kam?", "egyptian"),
        "codeswitch": ("شو les conditions تبع الcrédit، وقدّيش la mensualité؟", "levantine"),
    }),
    ("lost_package", {"order_id": "30958"}, {
        "msa": "يقول التطبيق إن الطرد رقم 30958 قد سُلِّم، لكنني لم أستلمه.",
        "tunisian": "الأبليكاسيون تقول الكولي 30958 وصل، أما أنا ما وصلني شي.",
        "egyptian": "الأبلكيشن بيقول الشحنة 30958 اتسلّمت، بس أنا مستلمتش حاجة.",
        "levantine": "التطبيق عم يقول الطرد 30958 تسلّم، بس أنا ما وصلني شي.",
        "gulf": "التطبيق يقول الشحنة 30958 توصّلت، بس أنا ما استلمت شي.",
        "arabizi": ("l'application t9oul el colis 30958 wsel, ama ana ma wsolni chay", "tunisian"),
        "codeswitch": ("الapp بيقول الpackage 30958 delivered بس محدش سلّمني حاجة.", "egyptian"),
    }),
    ("speak_to_human", {}, {
        "msa": "أريد التحدث مع موظف خدمة العملاء وليس مع روبوت.",
        "tunisian": "نحب نحكي مع عبد موش مع روبو.",
        "egyptian": "عايز أكلّم حد من خدمة العملاء مش روبوت.",
        "levantine": "بدي إحكي مع حدا من خدمة الزبائن مش روبوت.",
        "gulf": "أبي أكلّم موظف خدمة العملاء مو روبوت.",
        "arabizi": ("3ayez akallem 7ad men 5edmet el 3omala mesh robot", "egyptian"),
        "codeswitch": ("أبي أكلّم real agent، مو bot لو سمحت.", "gulf"),
    }),
]


# Native-speaker review. Default for unlisted items: "draft".
# "rejected:*" items are kept in the file for transparency but excluded
# from scoring until rewritten and re-reviewed.
_TN_BASED_OK = [
    "appointment_booking__tunisian", "bill_dispute__tunisian", "cancel_subscription__tunisian",
    "card_blocked__tunisian", "change_address__tunisian", "complaint_staff__tunisian",
    "delivery_delay__tunisian", "flight_change__tunisian", "internet_outage__tunisian",
    "leave_balance__tunisian", "loan_info__tunisian", "lost_package__tunisian",
    "password_reset__tunisian", "refund_request__tunisian", "salary_date__tunisian",
    "speak_to_human__tunisian", "topup_failed__tunisian", "warranty_repair__tunisian",
    "appointment_booking__arabizi", "cancel_subscription__arabizi", "internet_outage__arabizi",
    "lost_package__arabizi", "refund_request__arabizi", "warranty_repair__arabizi",
    "change_address__codeswitch", "flight_change__codeswitch", "product_availability__codeswitch",
    "refund_request__codeswitch",
]
REVIEW = {i: "reviewed:OB" for i in _TN_BASED_OK}
REVIEW.update({
    "phishing_report__tunisian": "rejected:OB",
    "product_availability__tunisian": "rejected:OB",
    "topup_failed__arabizi": "rejected:OB",
    "internet_outage__codeswitch": "rejected:OB",  # "we do not say coupé"
    "salary_date__codeswitch": "rejected:OB",
})


def build_items():
    """Flatten ITEMS into a list of dataset rows."""
    rows = []
    for intent, slots, texts in ITEMS:
        assert intent in INTENTS, intent
        assert set(texts) == set(VARIETIES), (intent, set(VARIETIES) ^ set(texts))
        for variety in VARIETIES:
            val = texts[variety]
            text, base = (val if isinstance(val, tuple) else (val, variety))
            script = "latin" if variety == "arabizi" else ("mixed" if variety == "codeswitch" else "arabic")
            rows.append({
                "id": f"{intent}__{variety}",
                "intent": intent,
                "variety": variety,
                "base_dialect": base,
                "script": script,
                "text": text,
                "slots": slots,
                "review_status": REVIEW.get(f"{intent}__{variety}", "draft"),
            })
    return rows
