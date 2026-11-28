#!/usr/bin/env python
"""PS Launchpad quality gates (master_prompt section 9 + CLAUDE.md).

Usage:
  .venv/bin/python scripts/validate.py [--root DIR] [--lesson ID] [--report-only] [--quiet]
Exit code 1 on any failure (never in --report-only). Writes scripts/out/report.json (under --root if given).
"""
import argparse, glob, json, math, os, re, sqlite3, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import solvers  # noqa: E402
import yaml  # noqa: E402

SECTIONS = ["TL;DR", "Learning objectives", "Why this matters at PS", "L0 Intuition", "L1 Mechanics", "L2 Worked examples",
            "Common mistakes", "Practice questions", "Mini quiz", "L3 Interview angle", "Further reading"]
FM_FIELDS = ["id", "module", "title", "priority", "estMinutes", "prerequisites", "days", "jd", "summary"]
Q_REQ = ["id", "module", "topic", "priority", "difficulty", "type", "question", "hint", "solutionSteps", "commonMistake",
         "interviewFrequency", "estimatedSeconds", "tags"]
TYPES = {"mcq", "numeric", "sql", "pandas", "dax", "text"}
DIFF = {"easy", "medium", "hard"}
FREQ = {"low", "medium", "high"}
PRIO = {"P0", "P1", "P2"}
DECKS = {"concept", "formula", "numbers"}
ICATS = {"technical", "case", "hr", "fit", "resume"}
CASE_TYPES = {"profitability", "market-entry", "M&A", "pricing", "growth", "investment", "valuation", "DD", "benchmarking"}
MODULES = ["m%d" % i for i in range(1, 13)]
BANNED = re.compile(r"\b(?:TODO|TBD)\b|\b(?:(?i:lorem|coming soon|placeholder))\b")  # TODO/TBD uppercase only (Hinglish "todo" = break)
URL_RE = re.compile(r"https?://[^\s)\"'<>\]}\\]+")

SAFE_BUILTINS = {n: getattr(__builtins__, n) if not isinstance(__builtins__, dict) else __builtins__[n] for n in
                 ["abs", "round", "min", "max", "sum", "len", "range", "float", "int", "pow", "sorted", "zip", "enumerate",
                  "list", "tuple", "divmod", "any", "all", "map", "reversed", "bool", "set", "dict", "str", "ord", "chr", "filter"]}
SOLVER_NS = {n: getattr(solvers, n) for n in solvers.__all__}


def targets(priority, module):
    """(worked, practice, flashcards, quiz, interview_min)"""
    if priority == "P0":
        return (5, 20 if module in ("m5", "m6") else 15, 10, 10, 3)
    if priority == "P1":
        return (3, 10, 8, 8, 2)
    return (2, 6, 6, 5, 2)


class Ctx:
    def __init__(self, root):
        self.root = root
        self.errors = defaultdict(list)
        self.warnings = defaultdict(list)
        self.checked = defaultdict(int)  # gate -> checks run
        self.failed = defaultdict(int)   # gate -> failures

    def rel(self, p):
        return os.path.relpath(p, self.root)

    def err(self, f, gate, msg):
        self.errors[self.rel(f) if os.path.isabs(f) else f].append(f"[{gate}] {msg}")
        self.failed[gate] += 1

    def warn(self, f, gate, msg):
        self.warnings[self.rel(f) if os.path.isabs(f) else f].append(f"[{gate}] {msg}")

    def ok(self, gate, n=1):
        self.checked[gate] += n


def safe_eval(expr, extra=None):
    if "__" in expr or "import" in expr or "lambda" in expr and False:
        raise ValueError("forbidden token in expression")
    env = {"__builtins__": SAFE_BUILTINS}
    env.update(SOLVER_NS)
    if extra:
        env.update(extra)
    return eval(expr, env)


NUM_RE = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?|(?<![\w.])-?\.\d+")


def first_number(text):
    t = str(text).replace("−", "-").replace("–", "-").replace("₹", " ").replace("Rs.", " ").replace("Rs", " ")
    t = re.sub(r"(?<=\d),(?=\d)", "", t)
    neg_paren = re.match(r"\s*\(\s*\d", t)
    m = NUM_RE.search(t)
    if not m:
        return None
    v = float(m.group())
    return -abs(v) if neg_paren and v > 0 else v


def is_num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def tol_for(ans, explicit=None):
    return explicit if is_num(explicit) else max(0.01, 0.005 * abs(ans))


def load_json(ctx, path, gate="json"):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        ctx.err(path, gate, f"cannot parse JSON: {e}")
        return None


def nonempty_str(x):
    return isinstance(x, str) and x.strip() != ""


# ----------------------------------------------------------------------------- database / pandas
def load_db_and_csv(ctx):
    db = os.path.join(ctx.root, "public", "data", "ps.db")
    csvs = {}
    try:
        import pandas as pd
        for p in glob.glob(os.path.join(ctx.root, "public", "data", "csv", "*.csv")) + glob.glob(os.path.join(ctx.root, "public", "data", "*.csv")):
            csvs[os.path.splitext(os.path.basename(p))[0]] = pd.read_csv(p)
    except Exception as e:
        print("WARNING: could not load CSVs:", e)
    return (db if os.path.exists(db) else None), csvs


def rows_equal(a, b):
    if len(a) != len(b):
        return False
    for ra, rb in zip(a, b):
        if len(ra) != len(rb):
            return False
        for x, y in zip(ra, rb):
            if is_num(x) and is_num(y):
                if abs(x - y) > max(1e-6, 1e-6 * abs(y)) and abs(x - y) > 0.0051 * 0 + 1e-6:
                    return False
            elif x != y:
                return False
    return True


def check_sql(ctx, f, q, db, tag):
    if not nonempty_str(q.get("answer")):
        return ctx.err(f, "sql", f"{tag}: sql answer missing")
    if "expected" not in q or not isinstance(q["expected"], list):
        return ctx.err(f, "sql", f"{tag}: sql needs `expected` rows array")
    if db is None:
        return ctx.err(f, "sql", f"{tag}: public/data/ps.db absent - SQL cannot be executed (run scripts/gen_sql.py)")
    try:
        con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
        got = [list(r) for r in con.execute(q["answer"]).fetchall()]
        con.close()
    except Exception as e:
        return ctx.err(f, "sql", f"{tag}: SQL failed: {e}")
    exp = [list(r) if isinstance(r, (list, tuple)) else [r] for r in q["expected"]]
    ordered = q["orderMatters"] if isinstance(q.get("orderMatters"), bool) else re.search(r"order\s+by", q["answer"], re.I) is not None
    if not ordered:
        key = lambda r: json.dumps(r, sort_keys=True, default=str)
        got, exp = sorted(got, key=key), sorted(exp, key=key)
    ctx.ok("sql")
    if not rows_equal(got, exp):
        ctx.err(f, "sql", f"{tag}: SQL result differs from expected (got {str(got)[:120]}, expected {str(exp)[:120]})")


def check_pandas(ctx, f, q, csvs, tag):
    if not nonempty_str(q.get("answer")):
        return ctx.err(f, "pandas", f"{tag}: pandas answer missing")
    if not csvs:
        ctx.warn(f, "pandas", f"{tag}: no CSVs in public/data - pandas not executed")
        return
    import pandas as pd, numpy as np
    env = {"pd": pd, "np": np, "dfs": csvs, "math": math}
    env.update({k: v.copy() for k, v in csvs.items()})
    ctx.ok("pandas")
    try:
        exec(q["answer"], env)
        res = env["result"]
    except Exception as e:
        return ctx.err(f, "pandas", f"{tag}: pandas code failed: {type(e).__name__}: {e}")
    if "expected" in q:
        if isinstance(res, pd.DataFrame):
            got = res.values.tolist()
        elif isinstance(res, pd.Series):
            got = res.tolist()
        elif isinstance(res, np.generic):
            got = res.item()
        else:
            got = res
        exp = q["expected"]
        try:
            if is_num(got) and is_num(exp):
                same = abs(got - exp) <= tol_for(exp, q.get("tolerance"))
            elif isinstance(got, list) and isinstance(exp, list):
                g2 = [r if isinstance(r, list) else [r] for r in got]
                e2 = [r if isinstance(r, list) else [r] for r in exp]
                same = rows_equal(g2, e2)
            else:
                same = got == exp
        except Exception:
            same = False
        if not same:
            ctx.err(f, "pandas", f"{tag}: result differs from expected (got {str(got)[:100]}, expected {str(exp)[:100]})")


# ----------------------------------------------------------------------------- questions
def check_question(ctx, f, q, kind, lesson_id, module, seen_ids, db, csvs):
    gate = "question"
    qid = q.get("id", "?") if isinstance(q, dict) else "?"
    tag = f"{kind}[{qid}]"
    if not isinstance(q, dict):
        return ctx.err(f, gate, f"{kind} item is not an object")
    for k in Q_REQ:
        if k not in q or q[k] in (None, "", []):
            ctx.err(f, gate, f"{tag}: missing/empty field `{k}`")
    ctx.ok(gate)
    suffix = "p" if kind == "practice" else "q"
    if isinstance(qid, str):
        if not re.fullmatch(re.escape(lesson_id) + "-" + suffix + r"\d{2,3}", qid):
            ctx.err(f, "ids", f"{tag}: id must look like `{lesson_id}-{suffix}01`")
        if qid in seen_ids:
            ctx.err(f, "ids", f"{tag}: duplicate id (also in {seen_ids[qid]})")
        seen_ids[qid] = ctx.rel(f)
    ctx.ok("ids")
    if q.get("module") and q["module"] != module:
        ctx.err(f, gate, f"{tag}: module `{q['module']}` != `{module}`")
    if q.get("type") not in TYPES: ctx.err(f, gate, f"{tag}: bad type `{q.get('type')}`")
    if q.get("difficulty") not in DIFF: ctx.err(f, gate, f"{tag}: bad difficulty `{q.get('difficulty')}`")
    if q.get("priority") not in PRIO: ctx.err(f, gate, f"{tag}: bad priority `{q.get('priority')}`")
    if q.get("interviewFrequency") not in FREQ: ctx.err(f, gate, f"{tag}: bad interviewFrequency")
    if not is_num(q.get("estimatedSeconds")): ctx.err(f, gate, f"{tag}: estimatedSeconds must be a number")
    if not isinstance(q.get("tags"), list): ctx.err(f, gate, f"{tag}: tags must be a list")
    steps = q.get("solutionSteps")
    if not (isinstance(steps, list) and len(steps) >= 2 and all(nonempty_str(s) for s in steps)):
        ctx.err(f, gate, f"{tag}: solutionSteps needs >=2 non-empty strings")
    for k in ("question", "hint", "commonMistake"):
        if k in q and not nonempty_str(q[k]): ctx.err(f, gate, f"{tag}: `{k}` must be a non-empty string")
    d = q.get("data")
    if d is not None:
        if not (isinstance(d, dict) and isinstance(d.get("columns"), list) and isinstance(d.get("rows"), list)):
            ctx.err(f, gate, f"{tag}: data needs columns[] and rows[]")
        else:
            for r in d["rows"]:
                if len(r) != len(d["columns"]):
                    ctx.err(f, gate, f"{tag}: data row length != columns length"); break
    t = q.get("type")
    unit_check = "check"
    if t in ("mcq", "numeric"):
        pass
    if t == "mcq":
        opts, ci = q.get("options"), q.get("correctIndex")
        if not (isinstance(opts, list) and len(opts) in (4, 5) and all(nonempty_str(o) for o in opts)):
            ctx.err(f, gate, f"{tag}: mcq needs 4 or 5 non-empty options")
        elif len({o.strip().lower() for o in opts}) != len(opts):
            ctx.err(f, gate, f"{tag}: duplicate options")
        if not (isinstance(ci, int) and not isinstance(ci, bool) and isinstance(opts, list) and 0 <= ci < len(opts)):
            ctx.err(f, gate, f"{tag}: correctIndex out of range")
        elif nonempty_str(q.get("check")):
            val = eval_check(ctx, f, tag, q["check"])
            if val is not None:
                opt_num = first_number(opts[ci])
                if opt_num is None:
                    ctx.err(f, "numeric", f"{tag}: correct option has no number but `check` given: {opts[ci]!r}")
                else:
                    ctx.ok("numeric")
                    tl = tol_for(val, q.get("tolerance"))
                    if abs(opt_num - val) > tl:
                        ctx.err(f, "numeric", f"{tag}: option[{ci}] = {opt_num} but check = {val} (tol {tl})")
                if is_num(q.get("answer")) and abs(q["answer"] - val) > tol_for(val, q.get("tolerance")):
                    ctx.err(f, "numeric", f"{tag}: answer {q['answer']} != check {val}")
        else:
            if isinstance(ci, int) and isinstance(opts, list) and 0 <= ci < len(opts) and first_number(opts[ci]) is not None \
                    and re.search(r"\d", opts[ci]) and len(opts[ci]) < 25:
                ctx.warn(f, "numeric", f"{tag}: numeric-looking correct option but no `check` expression")
    elif t == "numeric":
        if not is_num(q.get("answer")):
            ctx.err(f, gate, f"{tag}: numeric needs numeric `answer`")
        if not nonempty_str(q.get("check")):
            ctx.err(f, gate, f"{tag}: numeric needs `check`")
        elif is_num(q.get("answer")):
            val = eval_check(ctx, f, tag, q["check"])
            if val is not None:
                ctx.ok("numeric")
                tl = tol_for(q["answer"], q.get("tolerance"))
                if abs(val - q["answer"]) > tl:
                    ctx.err(f, "numeric", f"{tag}: check = {val} but answer = {q['answer']} (tol {tl})")
    elif t == "text":
        if not nonempty_str(q.get("answer")):
            ctx.err(f, gate, f"{tag}: text needs model `answer`")
    elif t == "sql":
        check_sql(ctx, f, q, db, tag)
    elif t == "pandas":
        check_pandas(ctx, f, q, csvs, tag)
    elif t == "dax":
        if not nonempty_str(q.get("answer")):
            ctx.err(f, gate, f"{tag}: dax needs `answer`")


def eval_check(ctx, f, tag, expr):
    try:
        v = safe_eval(expr)
    except Exception as e:
        ctx.err(f, "numeric", f"{tag}: check `{expr}` failed: {type(e).__name__}: {e}")
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        ctx.err(f, "numeric", f"{tag}: check `{expr}` did not return a finite number (got {v!r})")
        return None
    return float(v)


def check_questions_file(ctx, path, seen_ids, db, csvs, bank_info):
    data = load_json(ctx, path)
    if data is None:
        return
    lesson = os.path.splitext(os.path.basename(path))[0]
    module = os.path.basename(os.path.dirname(path))
    if data.get("lesson") != lesson: ctx.err(path, "question", f"`lesson` must be `{lesson}`")
    if data.get("module") != module: ctx.err(path, "question", f"`module` must be `{module}`")
    for k in ("practice", "quiz"):
        if not isinstance(data.get(k), list):
            ctx.err(path, "question", f"`{k}` must be an array"); data[k] = []
    for kind in ("practice", "quiz"):
        for q in data[kind]:
            check_question(ctx, path, q, kind, lesson, module, seen_ids, db, csvs)
    bank_info[lesson] = (len(data["practice"]), len(data["quiz"]))


# ----------------------------------------------------------------------------- flashcards / interview / mocks / cases
def check_flashcards(ctx, path, seen, info):
    d = load_json(ctx, path)
    if d is None: return
    lesson = os.path.splitext(os.path.basename(path))[0]; module = os.path.basename(os.path.dirname(path))
    if d.get("lesson") != lesson: ctx.err(path, "flashcard", f"`lesson` must be `{lesson}`")
    if d.get("module") != module: ctx.err(path, "flashcard", f"`module` must be `{module}`")
    cards = d.get("cards")
    if not isinstance(cards, list): return ctx.err(path, "flashcard", "`cards` must be an array")
    info[lesson] = len(cards)
    for c in cards:
        cid = c.get("id", "?") if isinstance(c, dict) else "?"
        ctx.ok("flashcard")
        if not isinstance(c, dict): ctx.err(path, "flashcard", "card is not an object"); continue
        for k in ("id", "topic", "deck", "priority", "front", "back"):
            if not nonempty_str(c.get(k)): ctx.err(path, "flashcard", f"[{cid}] missing/empty `{k}`")
        if c.get("deck") not in DECKS: ctx.err(path, "flashcard", f"[{cid}] bad deck `{c.get('deck')}`")
        if c.get("priority") not in PRIO: ctx.err(path, "flashcard", f"[{cid}] bad priority")
        if not re.fullmatch(re.escape(lesson) + r"-f\d{2,3}", str(cid)): ctx.err(path, "ids", f"[{cid}] flashcard id must be `{lesson}-f01` style")
        if cid in seen: ctx.err(path, "ids", f"[{cid}] duplicate id (also {seen[cid]})")
        seen[cid] = ctx.rel(path)


def check_interview(ctx, path, seen, info):
    d = load_json(ctx, path)
    if d is None: return
    lesson = os.path.splitext(os.path.basename(path))[0]; module = os.path.basename(os.path.dirname(path))
    if d.get("lesson") != lesson: ctx.err(path, "interview", f"`lesson` must be `{lesson}`")
    if d.get("module") != module: ctx.err(path, "interview", f"`module` must be `{module}`")
    qs = d.get("questions")
    if not isinstance(qs, list): return ctx.err(path, "interview", "`questions` must be an array")
    info[lesson] = len(qs)
    for q in qs:
        qid = q.get("id", "?") if isinstance(q, dict) else "?"
        ctx.ok("interview")
        if not isinstance(q, dict): ctx.err(path, "interview", "item is not an object"); continue
        for k in ("id", "category", "question", "whatInterviewerIsTesting", "modelAnswer", "priority"):
            if not nonempty_str(q.get(k)): ctx.err(path, "interview", f"[{qid}] missing/empty `{k}`")
        if q.get("category") not in ICATS: ctx.err(path, "interview", f"[{qid}] bad category `{q.get('category')}`")
        if q.get("priority") not in PRIO: ctx.err(path, "interview", f"[{qid}] bad priority")
        fu = q.get("followUps")
        if not (isinstance(fu, list) and fu and all(isinstance(x, dict) and nonempty_str(x.get("q")) and nonempty_str(x.get("a")) for x in fu)):
            ctx.err(path, "interview", f"[{qid}] followUps must be non-empty list of {{q, a}}")
        cm = q.get("commonMistakes")
        if not (isinstance(cm, list) and cm and all(nonempty_str(x) for x in cm)):
            ctx.err(path, "interview", f"[{qid}] commonMistakes must be a non-empty list of strings")
        if not re.fullmatch(re.escape(lesson) + r"-i\d{2,3}", str(qid)): ctx.err(path, "ids", f"[{qid}] interview id must be `{lesson}-i01` style")
        if qid in seen: ctx.err(path, "ids", f"[{qid}] duplicate id (also {seen[qid]})")
        seen[qid] = ctx.rel(path)


def check_mock(ctx, path, all_qids):
    d = load_json(ctx, path)
    if d is None: return
    ctx.ok("mock")
    mid = os.path.splitext(os.path.basename(path))[0]
    if d.get("id") != mid: ctx.err(path, "mock", f"`id` must be `{mid}`")
    if not nonempty_str(d.get("title")): ctx.err(path, "mock", "missing title")
    if not is_num(d.get("minutes")): ctx.err(path, "mock", "`minutes` must be a number")
    if not nonempty_str(d.get("timeStrategy")): ctx.err(path, "mock", "missing timeStrategy")
    secs = d.get("sections")
    if not (isinstance(secs, list) and secs): return ctx.err(path, "mock", "`sections` must be a non-empty array")
    tot = 0
    for s in secs:
        if not (isinstance(s, dict) and nonempty_str(s.get("name")) and is_num(s.get("minutes")) and isinstance(s.get("questionIds"), list) and s["questionIds"]):
            ctx.err(path, "mock", f"bad section {str(s)[:60]}"); continue
        tot += s["minutes"]
        for qid in s["questionIds"]:
            if qid not in all_qids: ctx.err(path, "mock", f"section `{s['name']}`: question id `{qid}` does not exist")
    if is_num(d.get("minutes")) and abs(tot - d["minutes"]) > 0.5:
        ctx.warn(path, "mock", f"section minutes sum {tot} != minutes {d['minutes']}")


def wsum(ctx, path, gate, items, label):
    ws = [x.get("weight") for x in items if isinstance(x, dict)]
    if not ws or not all(is_num(w) for w in ws):
        return ctx.err(path, gate, f"{label}: every item needs a numeric weight")
    if abs(sum(ws) - 100) > 1e-6: ctx.err(path, gate, f"{label} weights sum to {sum(ws)}, must be 100")


def check_case(ctx, path):
    d = load_json(ctx, path, "case")
    if d is None: return
    g = "case"; ctx.ok(g)
    cid = os.path.splitext(os.path.basename(path))[0]
    if d.get("id") != cid: ctx.err(path, g, f"`id` must be `{cid}`")
    for k in ("title", "prompt"):
        if not nonempty_str(d.get(k)): ctx.err(path, g, f"missing `{k}`")
    if d.get("type") not in CASE_TYPES: ctx.err(path, g, f"bad type `{d.get('type')}`")
    if d.get("priority") not in PRIO: ctx.err(path, g, "bad priority")
    if d.get("difficulty") not in DIFF: ctx.err(path, g, "bad difficulty")
    if not is_num(d.get("estimatedMinutes")): ctx.err(path, g, "estimatedMinutes must be a number")
    if not (isinstance(d.get("days"), list) and all(isinstance(x, int) for x in d["days"])): ctx.err(path, g, "days must be a list of ints")
    data = d.get("data")
    if not (isinstance(data, list) and data): ctx.err(path, g, "`data` must be a non-empty list of exhibits")
    else:
        for ex in data:
            if not (isinstance(ex, dict) and nonempty_str(ex.get("title")) and isinstance(ex.get("columns"), list) and isinstance(ex.get("rows"), list) and ex["rows"]):
                ctx.err(path, g, f"bad exhibit {str(ex)[:50]}"); continue
            if any(len(r) != len(ex["columns"]) for r in ex["rows"]): ctx.err(path, g, f"exhibit `{ex['title']}`: row length != columns")
    sc = d.get("interviewerScript")
    if not (isinstance(sc, list) and sc): ctx.err(path, g, "interviewerScript must be a non-empty list")
    else:
        titles = {e.get("title") for e in data} if isinstance(data, list) else set()
        for i, st in enumerate(sc, 1):
            if not (isinstance(st, dict) and all(nonempty_str(st.get(k)) for k in ("say", "expect", "hint"))):
                ctx.err(path, g, f"interviewerScript[{i}] needs say, expect, hint"); continue
            if st.get("reveal") and not any(t and str(t) in st["reveal"] or st["reveal"] == t for t in titles) and False: pass
    ms = d.get("modelSolution")
    if not isinstance(ms, dict): ctx.err(path, g, "modelSolution must be an object")
    else:
        for k in ("structure", "recommendation"):
            if not nonempty_str(ms.get(k)): ctx.err(path, g, f"modelSolution.{k} missing")
        math_ = ms.get("math")
        if not (isinstance(math_, list) and math_): ctx.err(path, g, "modelSolution.math must be a non-empty list")
        else:
            for i, m in enumerate(math_, 1):
                if not (isinstance(m, dict) and nonempty_str(m.get("step"))): ctx.err(path, g, f"math[{i}] needs `step`"); continue
                if m.get("expr"):
                    ctx.ok("result")
                    try: got = safe_eval(m["expr"])
                    except Exception as ex: ctx.err(path, "result", f"math[{i}] expr `{m['expr']}` failed: {type(ex).__name__}: {ex}"); continue
                    if not is_num(m.get("value")) or not is_num(got): ctx.err(path, "result", f"math[{i}] expr/value not numeric"); continue
                    tl = tol_for(m["value"], m.get("tolerance"))
                    if abs(got - m["value"]) > tl: ctx.err(path, "result", f"math[{i}] `{m['expr']}` = {got:.6g} but value = {m['value']} (tol {tl:g})")
    card = d.get("scorecard")
    if not (isinstance(card, list) and card): ctx.err(path, g, "scorecard must be a non-empty list")
    else:
        wsum(ctx, path, g, card, "scorecard")
        for c in card:
            if not all(nonempty_str(c.get(k)) for k in ("criterion", "excellent", "poor")): ctx.err(path, g, f"scorecard item needs criterion/excellent/poor: {str(c)[:50]}")


MI_KINDS = {"technical", "case-finance", "hr-fit"}


def check_mockinterview(ctx, path):
    d = load_json(ctx, path, "mockinterview")
    if d is None: return
    g = "mockinterview"; ctx.ok(g)
    mid = os.path.splitext(os.path.basename(path))[0]
    if d.get("id") != mid: ctx.err(path, g, f"`id` must be `{mid}`")
    if d.get("kind") not in MI_KINDS: ctx.err(path, g, f"bad kind `{d.get('kind')}`")
    for k in ("title", "intro"):
        if not nonempty_str(d.get(k)): ctx.err(path, g, f"missing `{k}`")
    if not is_num(d.get("minutes")): ctx.err(path, g, "minutes must be a number")
    qs = d.get("questions"); seen = set()
    if not (isinstance(qs, list) and qs): ctx.err(path, g, "questions must be a non-empty list")
    else:
        for q in qs:
            if not isinstance(q, dict): ctx.err(path, g, "question is not an object"); continue
            for k in ("id", "q", "whatTested", "modelAnswer"):
                if not nonempty_str(q.get(k)): ctx.err(path, g, f"[{q.get('id')}] missing `{k}`")
            if not is_num(q.get("minutes")): ctx.err(path, g, f"[{q.get('id')}] minutes must be a number")
            fu = q.get("followUps")
            if not (isinstance(fu, list) and fu and all(isinstance(x, dict) and nonempty_str(x.get("q")) and nonempty_str(x.get("a")) for x in fu)):
                ctx.err(path, g, f"[{q.get('id')}] followUps must be a non-empty list of {{q, a}}")
            if q.get("id") in seen: ctx.err(path, g, f"duplicate question id {q.get('id')}")
            seen.add(q.get("id"))
    rub = d.get("rubric")
    if not (isinstance(rub, list) and rub): ctx.err(path, g, "rubric must be a non-empty list")
    else:
        wsum(ctx, path, g, rub, "rubric")
        for r in rub:
            if not all(nonempty_str(r.get(k)) for k in ("criterion", "good", "weak")): ctx.err(path, g, f"rubric item needs criterion/good/weak: {str(r)[:50]}")


def check_cheatsheet(ctx, path, links, curriculum_ids, lesson_ids):
    g = "cheatsheet"; ctx.ok(g)
    text = open(path, encoding="utf-8").read()
    sid = os.path.splitext(os.path.basename(path))[0]
    fm, body = split_frontmatter(text)
    if not isinstance(fm, dict): return ctx.err(path, g, "missing or invalid YAML frontmatter")
    for k in ("id", "title", "order", "module"):
        if fm.get(k) in (None, ""): ctx.err(path, g, f"frontmatter missing `{k}`")
    if fm.get("id") not in (None, sid): ctx.err(path, g, f"frontmatter id `{fm.get('id')}` != filename `{sid}`")
    if "order" in fm and not is_num(fm["order"]): ctx.err(path, g, "order must be a number")
    if not body.strip(): ctx.err(path, g, "empty body")
    for i, line in enumerate(body.split("\n"), 1):
        if re.match(r"^\s*import\s", line): ctx.err(path, g, f"line {i}: `import` lines are not allowed")
    check_results(ctx, path, body)
    for _, _, tag in find_components(body, "L"):
        a = attr(tag, "id")
        if a and curriculum_ids is not None and a[1] not in curriculum_ids and a[1] not in lesson_ids: ctx.err(path, "links", f"<L id=\"{a[1]}\"> not in curriculum or lessons")
    for _, _, tag in find_components(body, "FurtherReading"):
        for lm in re.finditer(r"\blink\s*:\s*[\"']([^\"']+)[\"']", tag):
            if lm.group(1) not in links: ctx.err(path, "links", f"FurtherReading link id `{lm.group(1)}` not in links.json")


def check_checklist(ctx, path):
    d = load_json(ctx, path, "checklist")
    if d is None: return
    g = "checklist"; ctx.ok(g)
    cid = os.path.splitext(os.path.basename(path))[0]
    if d.get("id") != cid: ctx.err(path, g, f"`id` must be `{cid}`")
    for k in ("title", "when"):
        if not nonempty_str(d.get(k)): ctx.err(path, g, f"missing `{k}`")
    items = d.get("items"); seen = set()
    if not (isinstance(items, list) and items): return ctx.err(path, g, "items must be a non-empty list")
    for it in items:
        if not (isinstance(it, dict) and all(nonempty_str(it.get(k)) for k in ("id", "group", "text"))): ctx.err(path, g, f"bad item {str(it)[:50]}"); continue
        if it["id"] in seen: ctx.err(path, g, f"duplicate item id {it['id']}")
        seen.add(it["id"])


HR_REQUIRED = ["tmay-30s", "tmay-60s", "tmay-2min", "why-ba", "why-consulting", "why-ps", "why-cs-finance", "strengths", "weaknesses", "five-year", "why-hire"]
HR_TOKENS = {"name", "degree", "university", "cgpa", "internship", "certificates", "skills"}


def check_hr(ctx, path):
    d = load_json(ctx, path, "hr")
    if d is None: return
    g = "hr"; ctx.ok(g)
    ts = d.get("templates")
    if not isinstance(ts, list): return ctx.err(path, g, "templates must be a list")
    ids = [t.get("id") for t in ts if isinstance(t, dict)]
    for r in HR_REQUIRED:
        if r not in ids: ctx.err(path, g, f"required template id `{r}` missing")
    if len(set(ids)) != len(ids): ctx.err(path, g, "duplicate template ids")
    for t in ts:
        tid = t.get("id")
        for k in ("id", "question", "category", "template"):
            if not nonempty_str(t.get(k)): ctx.err(path, g, f"[{tid}] missing `{k}`")
        if not (isinstance(t.get("tips"), list) and t["tips"] and all(nonempty_str(x) for x in t["tips"])): ctx.err(path, g, f"[{tid}] tips must be a non-empty list")
        for tok in re.findall(r"\{\{\s*([^{}]*?)\s*\}\}", str(t.get("template", ""))):
            if tok not in HR_TOKENS: ctx.err(path, g, f"[{tid}] unknown token {{{{{tok}}}}} (allowed: {sorted(HR_TOKENS)})")
        rest = re.sub(r"\{\{[^{}]*\}\}", "", str(t.get("template", "")))
        if "{{" in rest or "}}" in rest: ctx.err(path, g, f"[{tid}] malformed token braces")
    sm = d.get("samples")
    if not (isinstance(sm, list) and len(sm) == 2): ctx.err(path, g, "exactly 2 samples required")
    else:
        for s_ in sm:
            if not all(nonempty_str(s_.get(k)) for k in ("id", "question", "candidate", "answer")): ctx.err(path, g, f"sample needs id/question/candidate/answer: {str(s_)[:40]}")
    st = d.get("storySlots")
    if not (isinstance(st, list) and len(st) == 10): ctx.err(path, g, f"exactly 10 storySlots required (found {len(st) if isinstance(st, list) else 0})")
    else:
        for s_ in st:
            if not (nonempty_str(s_.get("id")) and nonempty_str(s_.get("prompt")) and isinstance(s_.get("star"), bool)): ctx.err(path, g, f"storySlot needs id, prompt, star(bool): {str(s_)[:40]}")


# ----------------------------------------------------------------------------- lessons
def split_frontmatter(text):
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n?", text, re.S)
    if not m: return None, text
    try:
        fm = yaml.safe_load(m.group(1))
    except Exception as e:
        return ("ERR:" + str(e)), text[m.end():]
    return fm, text[m.end():]


def sections_of(body):
    """Return list of (heading, content) for H2 headings outside code fences."""
    out, cur, buf, fence = [], None, [], False
    for line in body.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        if not fence and re.match(r"^##\s+\S", line) and not line.startswith("###"):
            if cur is not None: out.append((cur, "\n".join(buf)))
            cur, buf = line[2:].strip(), []
        else:
            buf.append(line)
    if cur is not None: out.append((cur, "\n".join(buf)))
    return out


def find_components(body, name):
    """Yield (start, end, text) for self-closing/opening tags `<name ...>` honoring quotes and braces."""
    res, i = [], 0
    pat = re.compile(r"<" + name + r"(?=[\s/>])")
    while True:
        m = pat.search(body, i)
        if not m: break
        j, q, depth = m.end(), None, 0
        while j < len(body):
            ch = body[j]
            if q:
                if ch == q: q = None
            elif ch in "\"'" and depth == 0: q = ch
            elif ch == "{": depth += 1
            elif ch == "}": depth -= 1
            elif ch == ">" and depth == 0: break
            j += 1
        res.append((m.start(), j + 1, body[m.start():j + 1]))
        i = j + 1
    return res


def attr(tag, name):
    m = re.search(r"\b" + name + r"\s*=\s*(\"([^\"]*)\"|'([^']*)'|\{(.*?)\}\s*(?=/?>|\s\w+=)|\{(.*)\}\s*/?>)", tag, re.S)
    if not m: return None
    for g in (2, 3):
        if m.group(g) is not None: return ("str", m.group(g))
    return ("expr", (m.group(4) if m.group(4) is not None else m.group(5)).strip())


def check_results(ctx, path, body):
    n = 0
    for st, en, tag in find_components(body, "Result"):
        ctx.ok("result"); n += 1
        e, v = attr(tag, "expr"), attr(tag, "value")
        if not e or not v:
            ctx.err(path, "result", f"<Result> needs expr and value: {tag[:90]}"); continue
        try:
            got = safe_eval(e[1])
        except Exception as ex:
            ctx.err(path, "result", f"expr `{e[1]}` failed: {type(ex).__name__}: {ex}"); continue
        try:
            want = float(v[1]) if v[0] == "str" else safe_eval(v[1])
        except Exception as ex:
            ctx.err(path, "result", f"value `{v[1]}` not numeric: {ex}"); continue
        if not is_num(got) or not is_num(want):
            ctx.err(path, "result", f"expr `{e[1]}` -> {got!r}, value {want!r}: both must be numbers"); continue
        t_ = attr(tag, "tolerance") or attr(tag, "tol")
        tl = tol_for(want, float(safe_eval(t_[1])) if t_ else None)
        if abs(got - want) > tl:
            ctx.err(path, "result", f"expr `{e[1]}` = {got:.6g} but value = {want:g} (tol {tl:g})")
    return n


def check_lesson(ctx, path, curriculum_ids, links, lesson_ids, counts):
    gate = "lesson"
    text = open(path, encoding="utf-8").read()
    lid = os.path.splitext(os.path.basename(path))[0]
    module = os.path.basename(os.path.dirname(path))
    ctx.ok(gate)
    fm, body = split_frontmatter(text)
    info = dict(id=lid, module=module, worked=0, results=0, priority=None)
    if fm is None or isinstance(fm, str):
        ctx.err(path, gate, "missing or invalid YAML frontmatter" + (f" ({fm})" if isinstance(fm, str) else ""))
        fm = {}
    for k in FM_FIELDS:
        if k not in fm or fm[k] is None or fm[k] == "" or (k in ("days",) and not fm[k] and fm.get("priority") == "P0"):
            ctx.err(path, gate, f"frontmatter missing `{k}`")
    if fm.get("id") not in (None, lid): ctx.err(path, gate, f"frontmatter id `{fm.get('id')}` != filename `{lid}`")
    if fm.get("module") not in (None, module): ctx.err(path, gate, f"frontmatter module `{fm.get('module')}` != folder `{module}`")
    if not lid.startswith(module + "-"): ctx.err(path, gate, f"lesson id must start with `{module}-`")
    if fm.get("priority") not in PRIO and "priority" in fm: ctx.err(path, gate, f"bad priority `{fm.get('priority')}`")
    if "estMinutes" in fm and not is_num(fm["estMinutes"]): ctx.err(path, gate, "estMinutes must be a number")
    if "prerequisites" in fm and not isinstance(fm["prerequisites"], list): ctx.err(path, gate, "prerequisites must be a list")
    if "days" in fm and not (isinstance(fm["days"], list) and all(isinstance(x, int) for x in fm["days"])): ctx.err(path, gate, "days must be list of ints")
    info["priority"] = fm.get("priority")
    info["title"] = fm.get("title")
    for i, line in enumerate(body.split("\n"), 1):
        if re.match(r"^\s*import\s", line): ctx.err(path, gate, f"line {i}: `import` lines are not allowed")
    secs = sections_of(body)
    names = [s[0] for s in secs]
    if names != SECTIONS:
        missing = [s for s in SECTIONS if s not in names]
        extra = [n for n in names if n not in SECTIONS]
        ctx.err(path, "sections", f"H2 headings must be exactly the 11 in order. missing={missing} extra={extra} found={names}")
    else:
        ctx.ok("sections")
    sec = dict(secs)
    for n in SECTIONS:
        if n in sec and not sec[n].strip(): ctx.err(path, "sections", f"section `{n}` is empty")
    # worked examples / results
    info["worked"] = len(find_components(body, "WorkedExample"))
    wes = []
    for m in re.finditer(r"<WorkedExample\b.*?</WorkedExample>", body, re.S):
        wes.append(m.group())
    for k, w in enumerate(wes, 1):
        if not find_components(w, "Result"):
            ctx.warn(path, "result", f"worked example #{k} has no <Result> (ok only if non-numeric)")
    info['results'] = check_results(ctx, path, body)
    # component lesson attrs
    for comp, section, needs in (("PracticeSet", "Practice questions", "practice"), ("MiniQuiz", "Mini quiz", "quiz"),
                                 ("InterviewAngle", "L3 Interview angle", "interview")):
        found = find_components(body, comp)
        ctx.ok("components")
        if not found:
            ctx.err(path, "components", f"<{comp} lesson=\"{lid}\" /> missing"); continue
        if section in sec and not find_components(sec[section], comp):
            ctx.err(path, "components", f"<{comp}> must be inside `## {section}`")
        for _, _, tag in found:
            a = attr(tag, "lesson")
            if not a or a[1] != lid: ctx.err(path, "components", f"<{comp}> lesson attribute must be `{lid}` (got {a[1] if a else None})")
    # internal links
    for _, _, tag in find_components(body, "L"):
        a = attr(tag, "id")
        if not a: ctx.err(path, "links", f"<L> without id: {tag[:60]}"); continue
        if curriculum_ids is not None and a[1] not in curriculum_ids and a[1] not in lesson_ids:
            ctx.err(path, "links", f"<L id=\"{a[1]}\"> is not in curriculum.json or existing lessons")
        ctx.ok("links")
    for _, _, tag in find_components(body, "FurtherReading"):
        for lm in re.finditer(r"\blink\s*:\s*[\"']([^\"']+)[\"']", tag):
            ctx.ok("links")
            if lm.group(1) not in links: ctx.err(path, "links", f"FurtherReading link id `{lm.group(1)}` not in links.json")
    for dl in find_components(body, "Download"):
        a = attr(dl[2], "file")
        if a and not os.path.exists(os.path.join(ctx.root, "public", "downloads", a[1])):
            ctx.warn(path, "links", f"<Download file=\"{a[1]}\"> not found in public/downloads (yet)")
    counts[lid] = info
    return info


def check_urls(ctx, files, link_urls):
    norm = lambda u: u.rstrip("/.,;:").lower() if u else u
    allowed = {norm(u) for u in link_urls}
    for p in files:
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        ctx.ok("urls")
        for m in URL_RE.finditer(t):
            if norm(m.group()) not in allowed:
                ctx.err(p, "urls", f"external URL not in links.json: {m.group()}")


def check_banned(ctx, files):
    for p in files:
        try:
            t = open(p, encoding="utf-8").read()
        except Exception:
            continue
        ctx.ok("banned")
        for i, line in enumerate(t.split("\n"), 1):
            m = BANNED.search(line)
            if m: ctx.err(p, "banned", f"line {i}: banned string `{m.group()}`")


# ----------------------------------------------------------------------------- financial integrity
def check_financials(ctx, root):
    import gen_companies
    cdir = os.path.join(root, "src", "data", "companies")
    for p in sorted(glob.glob(os.path.join(cdir, "*.json"))):
        b = os.path.basename(p)
        if b == "index.json": continue
        d = load_json(ctx, p, "financials")
        if d is None: continue
        if b == "comps.json":
            for r in d.get("peers", []):
                ctx.ok("financials")
                ev = solvers.ev_from_equity(r["marketCap"], r["debt"], r["cash"], r.get("minorities", 0))
                if abs(ev - r["enterpriseValue"]) > 0.2: ctx.err(p, "financials", f"{r['name']}: EV bridge does not tie ({ev} vs {r['enterpriseValue']})")
                if abs(r["sharePrice"] * r["sharesCr"] - r["marketCap"]) > 0.2: ctx.err(p, "financials", f"{r['name']}: market cap != price x shares")
                if abs(r["enterpriseValue"] / r["ebitda"] - r["evEbitda"]) > 0.02: ctx.err(p, "financials", f"{r['name']}: EV/EBITDA mismatch")
            continue
        if b == "precedents.json":
            for r in d.get("deals", []):
                ctx.ok("financials")
                eq = solvers.equity_from_ev(r["enterpriseValue"], r["targetDebt"], r["targetCash"])
                if abs(eq - r["impliedEquityValue"]) > 0.2: ctx.err(p, "financials", f"{r['target']}: EV bridge does not tie")
                if abs(r["enterpriseValue"] / r["targetEbitda"] - r["evEbitda"]) > 0.02: ctx.err(p, "financials", f"{r['target']}: EV/EBITDA mismatch")
            continue
        ctx.ok("financials")
        try:
            for e in gen_companies.check_company(d):
                ctx.err(p, "financials", e)
        except Exception as ex:
            ctx.err(p, "financials", f"company JSON malformed: {type(ex).__name__}: {ex}")


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.abspath(os.path.join(HERE, "..")))
    ap.add_argument("--lesson")
    ap.add_argument("--report-only", action="store_true")
    ap.add_argument("--quiet", action="store_true", help="omit warnings")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    ctx = Ctx(root)
    C = os.path.join(root, "src", "content")
    D = os.path.join(root, "src", "data")
    lesson_files = sorted(glob.glob(os.path.join(C, "lessons", "*", "*.mdx")))
    q_files = sorted(glob.glob(os.path.join(C, "questions", "*", "*.json")))
    f_files = sorted(glob.glob(os.path.join(C, "flashcards", "*", "*.json")))
    i_files = sorted(glob.glob(os.path.join(C, "interview", "*", "*.json")))
    m_files = sorted(glob.glob(os.path.join(C, "mocks", "*.json")))
    c_files = sorted(glob.glob(os.path.join(C, "cases", "*.json")))
    mi_files = sorted(glob.glob(os.path.join(C, "mockinterviews", "*.json")))
    cs_files = sorted(glob.glob(os.path.join(C, "cheatsheets", "*.mdx")))
    cl_files = sorted(glob.glob(os.path.join(C, "checklists", "*.json")))
    hr_file = os.path.join(D, "hr-templates.json")
    lesson_ids = {os.path.splitext(os.path.basename(p))[0] for p in lesson_files}
    single = a.lesson

    # curriculum + links
    curriculum = None
    cp = os.path.join(D, "curriculum.json")
    curr_ids, planned = None, {}
    if os.path.exists(cp):
        curriculum = load_json(ctx, cp, "curriculum")
    if curriculum:
        curr_ids = set()
        for m in curriculum.get("modules", []):
            for l in m.get("lessons", []):
                curr_ids.add(l["id"]); planned[l["id"]] = dict(l, module=m["id"])
    else:
        print("WARNING: src/data/curriculum.json missing - internal <L> links and planned-lesson list skipped")
    links, link_urls = {}, []
    lp = os.path.join(D, "links.json")
    if os.path.exists(lp):
        ld = load_json(ctx, lp, "links") or []
        for l in ld:
            ctx.ok("links")
            if not (isinstance(l, dict) and all(nonempty_str(l.get(k)) for k in ("id", "title", "url")) and isinstance(l.get("topics"), list)):
                ctx.err(lp, "links", f"bad entry {str(l)[:60]}"); continue
            if l["id"] in links: ctx.err(lp, "links", f"duplicate id {l['id']}")
            if not l["url"].startswith("https://"): ctx.err(lp, "links", f"{l['id']}: url must be https")
            links[l["id"]] = l; link_urls.append(l["url"])
    else:
        ctx.err("src/data/links.json", "links", "missing")
    # JSON parse check of other data files
    for p in glob.glob(os.path.join(D, "*.json")):
        if os.path.basename(p) not in ("curriculum.json", "links.json"): load_json(ctx, p, "json")

    if single:
        lesson_files = [p for p in lesson_files if os.path.splitext(os.path.basename(p))[0] == single]
        q_files = [p for p in q_files if os.path.splitext(os.path.basename(p))[0] == single]
        f_files = [p for p in f_files if os.path.splitext(os.path.basename(p))[0] == single]
        i_files = [p for p in i_files if os.path.splitext(os.path.basename(p))[0] == single]
        m_files, c_files, mi_files, cs_files, cl_files = [], [], [], [], []
        if not (lesson_files or q_files or f_files or i_files):
            print(f"No files found for lesson `{single}`"); sys.exit(1)

    db, csvs = load_db_and_csv(ctx)
    if db is None: print("ERROR: public/data/ps.db absent - SQL questions will FAIL (run scripts/gen_sql.py)")
    seen_q, seen_f, seen_i = {}, {}, {}
    qinfo, finfo, iinfo, lcounts = {}, {}, {}, {}
    for p in q_files: check_questions_file(ctx, p, seen_q, db, csvs, qinfo)
    for p in f_files: check_flashcards(ctx, p, seen_f, finfo)
    for p in i_files: check_interview(ctx, p, seen_i, iinfo)
    for p in lesson_files:
        info = check_lesson(ctx, p, curr_ids, links, lesson_ids, lcounts)
        lid = info["id"]; mod = info["module"]
        for sub, label in (("questions", "practice/quiz"), ("interview", "interview")):
            if not os.path.exists(os.path.join(C, sub, mod, lid + ".json")):
                ctx.err(p, "components", f"companion file src/content/{sub}/{mod}/{lid}.json missing ({label})")
        if not os.path.exists(os.path.join(C, "flashcards", mod, lid + ".json")):
            ctx.err(p, "counts", f"flashcards file src/content/flashcards/{mod}/{lid}.json missing")
    # global qid set for mocks
    all_qids = set(seen_q)
    if not single:
        for p in m_files: pass
        for p in c_files: check_case(ctx, p)
        for p in mi_files: check_mockinterview(ctx, p)
        for p in cs_files: check_cheatsheet(ctx, p, links, curr_ids, lesson_ids)
        for p in cl_files: check_checklist(ctx, p)
        if os.path.exists(hr_file): check_hr(ctx, hr_file)
        for p in m_files: check_mock(ctx, p, all_qids)
        check_financials(ctx, root)
        scan = [p for p in glob.glob(os.path.join(C, "**", "*"), recursive=True) if os.path.isfile(p) and p.endswith((".mdx", ".json", ".md"))] + \
               [p for p in glob.glob(os.path.join(D, "**", "*.json"), recursive=True)]
    else:
        scan = lesson_files + q_files + f_files + i_files
    check_banned(ctx, scan)
    check_urls(ctx, [p for p in scan if os.path.basename(p) != "links.json"], link_urls)

    # ------------------------------------------------ counts vs targets
    rows = []
    for lid, info in sorted(lcounts.items()):
        pr, qz = qinfo.get(lid, (0, 0)); fl = finfo.get(lid, 0); iv = iinfo.get(lid, 0)
        w_t, p_t, f_t, q_t, i_t = targets(info["priority"], info["module"]) if info["priority"] in PRIO else (0, 0, 0, 0, 0)
        row = dict(id=lid, module=info["module"], priority=info["priority"], worked=info["worked"], practice=pr, quiz=qz,
                   flashcards=fl, interview=iv, targets=dict(worked=w_t, practice=p_t, quiz=q_t, flashcards=f_t, interview=i_t), under=[])
        for name, have, want in (("worked examples", info["worked"], w_t), ("practice", pr, p_t), ("quiz", qz, q_t),
                                 ("flashcards", fl, f_t), ("interview Qs", iv, i_t)):
            ctx.ok("counts")
            if have < want:
                row["under"].append(f"{name} {have}/{want}")
        if info["priority"] == "P0" and iv > 5: ctx.warn(os.path.join("src/content/interview", info["module"], lid + ".json"), "counts", f"{iv} interview Qs (P0 target is 3-5)")
        if row["under"]:
            ctx.err(os.path.join("src/content/lessons", info["module"], lid + ".mdx"), "counts", "under target: " + ", ".join(row["under"]))
        rows.append(row)

    # module table
    modrows = {m: dict(module=m, lessons=0, planned=0, worked=0, practice=0, quiz=0, flashcards=0, interview=0, cases=0) for m in MODULES}
    for r in rows:
        m = modrows.setdefault(r["module"], dict(module=r["module"], lessons=0, planned=0, worked=0, practice=0, quiz=0, flashcards=0, interview=0, cases=0))
        m["lessons"] += 1; m["worked"] += r["worked"]
    for lid, (pr, qz) in qinfo.items():
        m = modrows.setdefault(lid.split("-")[0], dict(module=lid.split("-")[0], lessons=0, planned=0, worked=0, practice=0, quiz=0, flashcards=0, interview=0, cases=0))
        m["practice"] += pr; m["quiz"] += qz
    for lid, n in finfo.items(): modrows.setdefault(lid.split("-")[0], {}).setdefault("flashcards", 0); modrows[lid.split("-")[0]]["flashcards"] += n
    for lid, n in iinfo.items(): modrows.setdefault(lid.split("-")[0], {}).setdefault("interview", 0); modrows[lid.split("-")[0]]["interview"] += n
    planned_missing = []
    for lid, l in sorted(planned.items()):
        if lid not in lesson_ids and lid != "m12-diagnostic":
            modrows.setdefault(l["module"], dict(module=l["module"], lessons=0, planned=0, worked=0, practice=0, quiz=0, flashcards=0, interview=0, cases=0))["planned"] += 1
            planned_missing.append(lid)
    ncases = len(c_files)
    other = dict(cases=ncases, mockInterviews=len(mi_files), cheatsheets=len(cs_files), checklists=len(cl_files), hrTemplates=int(os.path.exists(hr_file)))


    # ------------------------------------------------ output
    n_err = sum(len(v) for v in ctx.errors.values())
    n_warn = sum(len(v) for v in ctx.warnings.values())
    if not a.report_only:
        for f in sorted(ctx.errors):
            print(f"\nFAIL {f}")
            for m in ctx.errors[f]: print("   -", m)
        if not a.quiet:
            for f in sorted(ctx.warnings):
                print(f"\nWARN {f}")
                for m in ctx.warnings[f]: print("   -", m)
    print("\n=== Counts per module (existing lessons vs content) ===")
    hdr = f"{'mod':5}{'lessons':>8}{'planned':>8}{'worked':>7}{'practice':>9}{'quiz':>6}{'flash':>7}{'intvw':>7}{'cases':>6}"
    print(hdr)
    for m in MODULES:
        r = modrows.get(m) or {}
        if not r: continue
        print(f"{m:5}{r['lessons']:>8}{r['planned']:>8}{r['worked']:>7}{r['practice']:>9}{r['quiz']:>6}{r['flashcards']:>7}{r['interview']:>7}{r['cases']:>6}")
    if not single: print("\nOther content:", ", ".join(f"{k}={v}" for k, v in other.items()))
    if rows:
        print("\n=== Per-lesson vs targets (worked/practice/quiz/flash/interview) ===")
        for r in rows:
            t = r["targets"]
            status = "OK " if not r["under"] else "LOW"
            print(f"{status} {r['id']:38}{r['priority'] or '?':3} {r['worked']}/{t['worked']}  {r['practice']}/{t['practice']}  {r['quiz']}/{t['quiz']}  {r['flashcards']}/{t['flashcards']}  {r['interview']}/{t['interview']}")
    if planned_missing and not single:
        print(f"\nPlanned lessons (in curriculum.json, no MDX yet): {len(planned_missing)}")
    print("\n=== Gate summary ===")
    print(f"{'gate':12}{'checks':>8}{'failures':>10}")
    for g in sorted(set(ctx.checked) | set(ctx.failed)):
        print(f"{g:12}{ctx.checked[g]:>8}{ctx.failed[g]:>10}")
    print(f"\nFiles with failures: {len(ctx.errors)}   total failures: {n_err}   warnings: {n_warn}")
    print("RESULT:", "PASS" if n_err == 0 else "FAIL")

    out_dir = os.path.join(root, "scripts", "out")
    os.makedirs(out_dir, exist_ok=True)
    report = dict(ok=n_err == 0, failures=n_err, warnings=n_warn, gates={g: dict(checks=ctx.checked[g], failures=ctx.failed[g]) for g in set(ctx.checked) | set(ctx.failed)},
                  modules=list(modrows.values()), lessons=rows, planned=planned_missing, errors=ctx.errors, warningsByFile=ctx.warnings,
                  lessonFilter=single, other=other)
    with open(os.path.join(out_dir, "report.json"), "w") as f:
        json.dump(report, f, indent=1)
    sys.exit(0 if (a.report_only or n_err == 0) else 1)


if __name__ == "__main__":
    main()
