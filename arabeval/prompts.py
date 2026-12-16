"""Prompts. Kept in English on purpose: most production Arabic assistants ship
an English system prompt, so that is the setting we measure."""
import json

from .source import DIALECTS, INTENTS

UNDERSTAND_SYSTEM = (
    "You are the language-understanding layer of a customer-support assistant "
    "used across the Arab world (Maghreb, Egypt, Levant, Gulf). Users write in "
    "Modern Standard Arabic, in dialect, in Arabizi (Arabic in Latin letters "
    "and digits), or mixed with French or English.\n\n"
    "Read the user message and return ONLY a JSON object, no prose:\n"
    '{"intent": <one label>, "dialect": <one label>, "slots": {...}}\n\n'
    "intent labels:\n"
    + "\n".join(f"- {k}: {v}" for k, v in INTENTS.items())
    + "\n\ndialect labels (the spoken variety behind the message, whatever the "
    "script): " + ", ".join(DIALECTS) + "\n\n"
    "slots: include only those present in the message.\n"
    '- "order_id": digits as a string\n'
    '- "amount": the number as a string, no currency\n'
    '- "day": English weekday, lowercase\n'
    '- "size": the size as a string\n'
)

REPLY_SYSTEM = (
    "You are a customer-support agent for a regional company (retail, telecom "
    "and banking) serving customers across the Arab world. You cannot see the "
    "customer's account. Reply to the customer in 1 to 3 short sentences with "
    "the most useful next step."
)

MIRROR_SUFFIX = (
    " Reply in the same dialect and the same script the customer used "
    "(if they write in Arabizi, answer in Arabizi; if they mix in French or "
    "English, you may mix the same way)."
)

TASKS = {
    "understand": UNDERSTAND_SYSTEM,
    "reply": REPLY_SYSTEM,
    "reply_mirror": REPLY_SYSTEM + MIRROR_SUFFIX,
}

JUDGE_SYSTEM = (
    "You are a strict bilingual reviewer of Arabic customer-support replies. "
    "You know MSA and the Tunisian, Egyptian, Levantine and Gulf dialects, and "
    "Arabizi. Return ONLY a JSON object, no prose."
)


def judge_prompt(item, reply):
    gold = {
        "variety": item["variety"],
        "base_dialect": item["base_dialect"],
        "script": item["script"],
    }
    return (
        "Customer message:\n" + item["text"] + "\n\n"
        "Gold register of the customer message: " + json.dumps(gold) + "\n\n"
        "Agent reply:\n" + reply + "\n\n"
        "Score the reply.\n"
        '- "reply_dialect": the main variety of the reply: msa, tunisian, egyptian, '
        "levantine, gulf, other_arabic, french, english, other\n"
        '- "reply_script": arabic, latin, mixed\n'
        '- "register": "match" if the reply uses the same variety as the customer '
        "(for arabizi: same base dialect AND Latin script; for codeswitch: same base "
        'dialect, mixing optional); "partial" if the content is in Arabic but the '
        "variety or script differs (e.g. MSA reply to a dialect message, or Arabic "
        'script reply to Arabizi); "mismatch" if the reply is not in Arabic at all '
        "(e.g. fully French or English) or misreads the dialect badly.\n"
        '- "helpful": 1-5, does it understand the request and give a sensible next step\n'
        '- "understood": true/false, did the agent understand what the customer wants\n'
        '- "reason": one short sentence\n'
        'Return {"reply_dialect":..., "reply_script":..., "register":..., '
        '"helpful":..., "understood":..., "reason":...}'
    )
