import json

from arabeval import core
from arabeval.__main__ import main
from arabeval.providers import make
from arabeval.source import INTENTS, VARIETIES, build_items


def test_dataset_is_paired_and_complete():
    rows = build_items()
    assert len(rows) == len(INTENTS) * len(VARIETIES)
    assert len(core.load_items()) == len(rows) - 5  # rejected in review
    assert len({r["id"] for r in rows}) == len(rows)
    for intent in INTENTS:
        vs = [r for r in rows if r["intent"] == intent]
        assert sorted(r["variety"] for r in vs) == sorted(VARIETIES)
        assert len({json.dumps(r["slots"], sort_keys=True) for r in vs}) == 1


def test_slot_values_appear_in_text():
    for r in build_items():
        for k, v in r["slots"].items():
            if k in ("order_id", "amount", "size"):
                assert v in r["text"], r["id"]


def test_arabizi_is_latin_and_dialects_are_arabic():
    for r in build_items():
        has_arabic = any("\u0600" <= ch <= "\u06ff" for ch in r["text"])
        has_latin = any("a" <= ch.lower() <= "z" for ch in r["text"])
        if r["variety"] == "arabizi":
            assert not has_arabic and has_latin, r["id"]
        elif r["variety"] == "codeswitch":
            assert has_arabic and has_latin, r["id"]
        else:
            assert has_arabic and not has_latin, r["id"]
        if r["variety"] in ("arabizi", "codeswitch"):
            assert r["base_dialect"] in ("tunisian", "egyptian", "levantine", "gulf")


def test_score_understand_lenient_parse():
    it = {"intent": "bill_dispute", "base_dialect": "gulf", "slots": {"amount": "45"}}
    s = core.score_understand(it, 'Sure:\n```json\n{"intent":"bill_dispute","dialect":"Gulf","slots":{"amount":45}}\n```')
    assert s == {"parsed": 1, "intent": 1, "dialect": 1, "slots": 1}
    assert core.score_understand(it, "no json")["parsed"] == 0


def test_end_to_end_mock(tmp_path):
    out = str(tmp_path)
    main(["run", "--model", "mock:msa-only", "--out", out, "--workers", "2"])
    main(["judge", "--judge", "mock:judge", "--out", out])
    main(["report", "--out", out])
    summary = json.loads((tmp_path / "summary.json").read_text())
    m = summary["models"]["mock:msa-only"]
    assert m["intent"]["msa"] == 1.0
    assert round(m["intent"]["gap"], 2) == 0.95  # mock guesses speak_to_human everywhere
    assert m["reply_register"]["msa"] == 1.0
    assert "Intent accuracy" in (tmp_path / "leaderboard.md").read_text()
    # resume: a second run makes no new calls
    p = tmp_path / "raw" / "mock_msa-only.jsonl"
    before = len(p.read_text().splitlines())
    main(["run", "--model", "mock:msa-only", "--out", out])
    assert len(p.read_text().splitlines()) == before


def test_vendor_family_for_cross_judging(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "x")
    assert core.family_of("openrouter:anthropic/claude-x") == "anthropic"
    assert core.family_of("anthropic:claude-x") == "anthropic"
    import pytest
    pytest.importorskip("openai")
    assert make("openrouter:mistralai/mistral-large").family == "mistralai"


def test_budget_cap_stops_calls(tmp_path, monkeypatch):
    monkeypatch.setenv("MOCK_COST_USD", "0.01")
    out = str(tmp_path)
    main(["run", "--model", "mock:m", "--out", out, "--workers", "1", "--max-usd", "0.05"])
    rows = core.read_jsonl(tmp_path / "raw" / "mock_m.jsonl")
    ok = [r for r in rows if not r.get("error")]
    assert len(ok) == 5
    assert all(r["error"] == core.BUDGET_ERROR for r in rows if r.get("error"))
    # spend survives restarts: nothing new runs
    main(["run", "--model", "mock:m", "--out", out, "--max-usd", "0.05"])
    rows = core.read_jsonl(tmp_path / "raw" / "mock_m.jsonl")
    assert len([r for r in rows if not r.get("error")]) == 5


def test_rate_limit_paces_calls():
    import time
    p = make("mock:m").set_rpm(600)  # 0.1 s apart
    t = time.time()
    for _ in range(4):
        p.pace()
    assert time.time() - t >= 0.29


def test_run_lock_blocks_second_run(tmp_path):
    import pytest
    with core.RunLock(tmp_path):
        with pytest.raises(SystemExit):
            with core.RunLock(tmp_path):
                pass
    with core.RunLock(tmp_path):  # released
        pass


def test_hard_split_is_paired_and_normalised():
    import re
    from arabeval.source_hard import HARD_ITEMS, build_hard_items
    rows = build_hard_items()
    assert len(rows) == len(HARD_ITEMS) * len(VARIETIES)
    assert len({r["id"] for r in rows}) == len(rows)
    assert all(r["traps"] for r in rows)
    for r in rows:
        for k, v in r["slots"].items():
            if k in ("order_id", "amount"):
                assert re.fullmatch(r"[0-9]+", v), r["id"]
            if k == "day":
                assert v in ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")
        if r["variety"] == "arabizi":
            assert not any("\u0600" <= ch <= "\u06ff" for ch in r["text"]), r["id"]
        if r["variety"] == "codeswitch":
            assert any("a" <= ch.lower() <= "z" for ch in r["text"]), r["id"]


def test_report_counts_requests_in_hard_split(tmp_path):
    from arabeval.source_hard import build_hard_items
    items = build_hard_items()
    path = tmp_path / "h.jsonl"
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in items), encoding="utf-8")
    main(["run", "--model", "mock:x", "--tasks", "understand", "--data", str(path), "--out", str(tmp_path)])
    main(["report", "--data", str(path), "--out", str(tmp_path)])
    assert "70 scored items (10 requests x 7 varieties" in (tmp_path / "leaderboard.md").read_text(encoding="utf-8")
