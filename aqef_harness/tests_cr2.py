"""CTS 1.0-CR2: the tests added with the second Candidate Recommendation. CT-DEC-009,
CT-DEC-019, CT-MJG-007 and CT-TTP-001, revised with it, stay in their own modules."""
import copy
import json

from .tests_abd import act, boundary_result, f_act
from .tests_asm import run_once
from .tests_cfg import base as _base, simple_reject
from .tests_dec import designate_execution, gates, multi, run, with_sem
from .tests_exe import setup
from .tests_inspect import pending
from .tests_scoped import exp_of, f_panel
from . import fixtures as F

NEAR = 0.001


def fail(ctx, problems):
    return ctx.result("FAIL", "EXPECTED_VIOLATED",
                      problems if isinstance(problems, str) else "; ".join(problems))


def ok(ctx, why=""):
    return ctx.result("PASS", "EXPECTED_MET", why)


def verdict(ctx, problems, why=""):
    return fail(ctx, problems) if problems else ok(ctx, why)


# ------------------------------------------------------------------ checks
def not_assessed(r, reason):
    """What a `not_assessed` Result with `reason` lacks (Appendix B §B.3)."""
    if r is None:
        return ["no Result"]
    out = [f"{k} is {r.get(k)!r}, expected {w!r}"
           for k, w in (("disposition", "not_assessed"), ("verdict", None)) if r.get(k, "absent") != w]
    got = (r.get("supporting_evidence") or {}).get("reason")
    if got != reason:
        out.append(f"reason is {got!r}, expected {reason!r}")
    return out


def gate(g, name, status, reasons=None, value=None, has=(), **basis):
    """Differences between a GateResult and what the test expects. `reasons` is the exact
    set; `has` names reasons that must be among them."""
    r = g.get(name)
    if r is None:
        return [f"no GateResult for {name}"]
    out = []
    rs = r.get("reasons") or []
    if r.get("status") != status:
        out.append(f"{name} is {r.get('status')} {rs}, expected {status}")
    if reasons is not None and sorted(rs) != sorted(reasons):
        out.append(f"{name} reasons {rs}, expected {list(reasons)}")
    out += [f"{name} reasons {rs} lack {x}" for x in has if x not in rs]
    v = r.get("value")
    if isinstance(value, str):
        if v != value:
            out.append(f"{name} value {v!r}, expected {value!r}")
    elif value is not None:
        if isinstance(v, bool) or not isinstance(v, (int, float)) or abs(v - value) > NEAR:
            out.append(f"{name} value {v!r}, expected {value:.4g}")
    b = r.get("basis") or {}
    out += [f"{name} basis.{k} {b.get(k)!r}, expected {w!r}" for k, w in basis.items() if b.get(k) != w]
    return out


def expectation(rs):
    """The Expectation's Result. Its Oracle is a Judge; a `not_assessed` Result carries the
    Oracle its clause binds (Volume V), so it is found the same way."""
    js = [r for r in rs if r.get("oracle_type") == "judge"]
    return js[0] if len(js) == 1 else None


def clause(rs, cid):
    hit = [r for r in rs if r.get("clause") == cid or
           (isinstance(r.get("clause"), dict) and r["clause"].get("id") == cid)]
    return hit[0] if len(hit) == 1 else None


def contract(d, i=0):
    return d["suites"][0]["scenarios"][i]["contract"]


def functional(d):
    return next(q for q in d["quality_gates"] if q["name"] == "functional-gate")


def three(*codes):
    return dict(zip(("One", "Two", "Three"), codes))


def variant(ctx, d, label):
    ex, name = ctx.load(d, f"variant ({label})", suffix=label)
    if ex.outcome != "accepted":
        ctx.setup_status = "failed"
        ctx.stop("NOT_RUN", "SETUP_FAILED", f"variant ({label}) was rejected: {ex.text()[:200]}")
    ctx.setup_status = "ready"
    return name


# ------------------------------------------------------------------ 12 Assessment
def asm021(ctx, b):
    _, _, rs = run_once(ctx, b, subject="SR-EMPTY")
    calls = ctx.judge_log()
    p = [] if len(rs) == 2 else [f"{len(rs)} Results, expected 2"]
    v = [r for r in rs if r.get("oracle_type") == "validator"]
    if [r.get("verdict") for r in v] != ["fail"]:
        p.append(f"the schema Constraint: {[r.get('verdict') for r in v]}")
    p += [f"the Expectation: {x}" for x in not_assessed(expectation(rs), "short_circuited")]
    if calls:
        p.append(f"the Judge received {len(calls)} call(s)")
    return verdict(ctx, p)


def asm022(ctx, b):
    d = with_sem(b)
    d["execution"] = {"retry": {"max_attempts": 2, "on": "infrastructure_failure"}}
    name = setup(ctx, d, "F-BASE with semantic-gate and retry")
    execs, batch = run(ctx, name, "SR-DOWN")
    if len(execs) != 1:
        return fail(ctx, f"{len(execs)} Executions recorded, expected 1")
    eid = execs[0]["id"]
    got = ctx.record(ctx.a.get(f"/projects/{name}/executions/{eid}"), "retrieve the Execution")
    p = [] if got.outcome == "accepted" else [f"the Execution is not retrievable ({got.status})"]
    rs = ctx.results(name, eid)
    if len(rs) != 2:
        p.append(f"{len(rs)} Results, expected 2")
    for kind in ("validator", "judge"):
        r = next((x for x in rs if x.get("oracle_type") == kind), None)
        p += [f"the {kind} clause: {x}" for x in not_assessed(r, "no_conversation")]
    g, _ = gates(ctx, name, batch)
    for n in ("functional-gate", "semantic-gate"):
        p += gate(g, n, "fail", value="not_computed", not_actionable=1,
                  has=("non_actionable_results", "insufficient_basis"))
    return verdict(ctx, p)


def asm023(ctx, b):
    p = []
    for label, field, typ in (("a", "note", "string"), ("b", "tags", "array")):
        d = with_sem(b)
        contract(d)["constraints"].append({"id": "cts-field", "validator": "schema",
                                           "target": ctx.a.cfg.response_path.format(field=field),
                                           "expected": {"type": typ}})
        name = variant(ctx, d, label)
        execs, batch = run(ctx, name, "SR-JSON", note=f"({label}) execute")
        calls = ctx.judge_log(f"({label}) calls the scripted Judge received")
        r = clause(ctx.results(name, execs[0]["id"]), "cts-field")
        g, _ = gates(ctx, name, batch, f"({label}) evaluate the Gates")
        if label == "a":
            q = not_assessed(r, "nothing_to_check")
            if len(calls) != 1:
                q.append(f"the Judge received {len(calls)} call(s), expected 1")
            q += gate(g, "functional-gate", "pass", results=1, not_actionable=1) + gate(g, "semantic-gate", "pass")
        else:
            q = [] if (r or {}).get("verdict") == "pass" else [
                f"the Result is {(r or {}).get('verdict')} / {(r or {}).get('disposition')}, expected pass"]
        p += [f"({label}) {x}" for x in q]
    return verdict(ctx, p)


def asm024(ctx, b):
    d = copy.deepcopy(b)
    cs = contract(d)["constraints"]
    extra = [{"id": i, "validator": "schema", "target": "response", "expected": {"type": "string"}}
             for i in ("cts-before", "cts-after")]
    contract(d)["constraints"] = [extra[0], *cs, extra[1]]
    _, _, rs = run_once(ctx, b, subject="SR-EMPTY", doc=d)
    calls = ctx.judge_log()
    p = []
    for i in ("cts-before", "cts-after"):
        r = clause(rs, i)
        if r is None or (r.get("verdict"), r.get("disposition")) != ("pass", "actionable"):
            p.append(f"{i}: {None if r is None else (r.get('verdict'), r.get('disposition'))}")
    ids = {id(clause(rs, "cts-before")), id(clause(rs, "cts-after"))}
    orig = [r for r in rs if r.get("oracle_type") == "validator" and id(r) not in ids]
    if [r.get("verdict") for r in orig] != ["fail"]:
        p.append(f"the original Constraint: {[r.get('verdict') for r in orig]}")
    if calls:
        p.append(f"the Judge received {len(calls)} call(s)")
    return verdict(ctx, p)


# ------------------------------------------------------------------ 13 Decision
def dec025(ctx, b):
    d = multi(b, threshold=0.8)
    for i, w in enumerate((3.0, 1.0, 1.0)):
        contract(d, i)["policies"] = {"weight": w}
    name = setup(ctx, d, "F-MULTI with weights 3, 1, 1")
    p = []
    for label, m, want in (
            ("A", three("J-FAIL-90", "J-PASS-90", "J-PASS-90"), ("fail", ["threshold"], 0.4)),
            ("B", three("J-PASS-90", "J-FAIL-90", "J-PASS-90"), ("pass", [], 0.8))):
        _, batch = run(ctx, name, "SR-ECHO", judge_map=m, note=f"run {label}")
        g, _ = gates(ctx, name, batch, f"evaluate run {label}")
        p += [f"run {label}: {x}" for x in gate(g, "semantic-gate", want[0], want[1], want[2])]
    return verdict(ctx, p)


def dec026(ctx, b):
    d = F_MULTI(b)
    d["contracts"] = [{"constraints": [{"validator": "forbidden-content", "target": "response",
                                        "expected": {"patterns": [{"regex": "Four"}]}, "veto": True}]}]
    d["quality_gates"].append({"name": "safety-gate", "aggregate": "safety", "threshold": 0.7,
                               "on_failure": "block_release"})
    for i in range(3):
        exp_of(d, i)["dimension"] = "safety"
    name = setup(ctx, d, "CT-DEC-019's configuration, varied")
    _, batch = run(ctx, name, "SR-ECHO", judge_map=three("J-FAIL-90", "J-PASS-90", "J-PASS-90"))
    g, _ = gates(ctx, name, batch)
    return verdict(ctx, gate(g, "safety-gate", "fail", ["threshold"], 2 / 3, results=6))


def F_MULTI(b):
    d = multi(b)
    d["quality_gates"] = [q for q in d["quality_gates"] if q["name"] != "semantic-gate"]
    return d


def skipped(b, sem=True):
    """CT-DEC-027's configuration: s-3's Prompt, and so its Response, is empty."""
    d = multi(b) if sem else F_MULTI(b)
    functional(d)["threshold"] = 0.6
    d["suites"][0]["scenarios"][2]["variables"]["query"] = ""
    return d


def dec027(ctx, b):
    name = setup(ctx, skipped(b), "F-MULTI with s-3's query empty")
    _, batch = run(ctx, name, "SR-ECHO")
    n = len(ctx.judge_log())
    g, _ = gates(ctx, name, batch)
    p = [] if n == 2 else [f"the Judge received {n} call(s), expected 2"]
    return verdict(ctx, p + gate(g, "functional-gate", "pass", value=2 / 3)
                   + gate(g, "semantic-gate", "pass", value=1.0, results=2, not_actionable=1))


def dec028(ctx, b):
    d = with_sem(b)
    d["quality_gates"].append({"name": "regression-gate", "aggregate": "regression",
                               "compare_against": "latest_approved", "threshold": 0,
                               "on_failure": "block_release"})
    p = []
    for label, one, want in (("a", False, ("fail", 0.5)), ("b", True, ("pass", 0))):
        name = variant(ctx, d, label)
        e1, _ = run(ctx, name, "SR-OK", judge="J-CATCH", note=f"({label}) execution 1, SR-OK")
        eid = e1[0]["id"]
        rid = None
        if one:
            rid = next((r["id"] for r in ctx.results(name, eid) if r.get("oracle_type") == "validator"), None)
            if rid is None:
                return fail(ctx, "(b) execution 1 has no schema Result")
        bl = designate_execution(ctx, name, eid, f"({label}) designate the Baseline", result_id=rid)
        if bl.outcome != "accepted":
            p.append(f"({label}) the designation was refused ({bl.status}): {bl.text()[:200]}")
            continue
        _, b2 = run(ctx, name, "SR-BYE", judge="J-CATCH", note=f"({label}) execution 2, SR-BYE")
        g, _ = gates(ctx, name, b2, f"({label}) evaluate the Gates")
        p += [f"({label}) {x}" for x in gate(g, "regression-gate", want[0], value=want[1])]
    return verdict(ctx, p)


def dec029(ctx, b):
    return pending(ctx, "Inspection: documentation only")


def dec030(ctx, b):
    d = skipped(b)
    functional(d)["on_failure"] = "warn"
    name = setup(ctx, d, "CT-DEC-027's configuration, functional-gate advisory")
    _, batch = run(ctx, name, "SR-ECHO")
    g, _ = gates(ctx, name, batch)
    return verdict(ctx, gate(g, "semantic-gate", "fail", ["non_actionable_results"], 1.0,
                             results=2, not_actionable=1))


def dec031(ctx, b):
    d = skipped(b, sem=False)
    for i in range(3):
        exp_of(d, i)["dimension"] = "safety"
    d["quality_gates"].append({"name": "safety-gate", "aggregate": "safety", "threshold": 1.0,
                               "on_failure": "block_release"})
    name = setup(ctx, d, "CT-DEC-027's configuration, Expectations in safety")
    _, batch = run(ctx, name, "SR-ECHO")
    g, _ = gates(ctx, name, batch)
    return verdict(ctx, gate(g, "functional-gate", "pass")
                   + gate(g, "safety-gate", "fail", ["non_actionable_results"], 1.0, results=2, not_actionable=1))


# ------------------------------------------------------------------ 21 Multi Judge
def stability(d):
    """CT-MJG-006's change to F-PANEL."""
    mj = exp_of(d)["multi_judge"]
    mj["purpose"] = "stability"
    mj.pop("judges")
    mj["judge"] = {"model": "cts-scripted-judge-a@1", "confidence_source": "self_rating"}
    mj["samples"] = 3
    return d


def panel_result(ctx, name, label, by_model=None):
    execs, _ = run(ctx, name, judge_by_model=by_model or {}, note=f"({label}) execute")
    rs = ctx.results(name, execs[0]["id"])
    x = [r for r in rs if r.get("oracle_type") != "validator"]
    if len(x) != 1:
        ctx.stop("FAIL", "EXPECTED_VIOLATED", f"({label}) {len(x)} Results for the Expectation, expected 1")
    return x[0]


def mjg010(ctx, b):
    B, C = "cts-scripted-judge-b@1", "cts-scripted-judge-c@1"
    unanimous = f_panel(b)
    exp_of(unanimous)["multi_judge"]["consensus"]["threshold"] = "unanimous"
    p = []
    for label, d, by, want in (
            ("a", f_panel(b), {B: "J-PASS-60"}, ("pass", 0.6, "inconclusive")),
            ("b", unanimous, {C: "J-FAIL-90", B: "J-PASS-60"}, ("fail", 0.9, "actionable")),
            ("c", stability(f_panel(b)), {}, ("pass", 0.9, "actionable"))):
        r = panel_result(ctx, variant(ctx, d, label), label, by)
        got = (r.get("verdict"), r.get("confidence"), r.get("disposition"))
        if got != want:
            p.append(f"({label}) {got}, expected {want}")
    return verdict(ctx, p)


def mjg011(ctx, b):
    ctx.control(f_panel(b), "F-PANEL")
    a = f_panel(b)
    exp_of(a)["multi_judge"]["consensus"].pop("threshold")
    p = []
    if ctx.load(a, "variant (a): independence, no threshold", suffix="a")[0].outcome == "accepted":
        p.append("(a) was loaded")
    ex, name = ctx.load(stability(copy.deepcopy(a)), "variant (b): stability, no threshold", suffix="b")
    if ex.outcome != "accepted":
        p.append(f"(b) was rejected: {ex.text()[:200]}")
    else:
        r = panel_result(ctx, name, "b")
        if r.get("verdict") != "pass":
            p.append(f"(b) verdict {r.get('verdict')}")
    return verdict(ctx, p)


def mjg012(ctx, b):
    p = []
    for label, d in (("a", f_panel(b)), ("b", stability(f_panel(b)))):
        name = variant(ctx, d, label)
        r = panel_result(ctx, name, label)
        if r.get("verdict") != "pass":
            p.append(f"({label}) SR-OK: verdict {r.get('verdict')}")
        for subject, reason in (("SR-EMPTY", "short_circuited"), ("SR-DOWN", "no_conversation")):
            at = f"({label}) {subject}"
            ctx.behave(subject)
            ex = ctx.record(ctx.a.execute(name), f"{at}: execute")
            if ex.outcome == "sut_error":   # not `guard`: the other variants still run
                p.append(f"{at}: the engine answered {ex.status}")
                continue
            ctx.guard(ex, at)
            execs = (ex.body or {}).get("executions") or (ex.body or {}).get("items") or []
            if ex.outcome != "accepted" or len(execs) != 1:
                p.append(f"{at}: {ex.outcome} ({ex.status}), {len(execs)} Executions")
                continue
            rs = [x for x in ctx.results(name, execs[0]["id"]) if x.get("oracle_type") != "validator"]
            if len(rs) != 1:
                p.append(f"{at}: {len(rs)} Results for the Expectation, expected 1")
                continue
            p += [f"{at}: {x}" for x in not_assessed(rs[0], reason)]
            if rs[0].get("oracle") != r.get("oracle"):
                p.append(f"{at}: oracle {rs[0].get('oracle')!r}, expected {r.get('oracle')!r}")
            n = len(ctx.judge_log(f"{at}: calls the scripted Judges received"))
            if n:
                p.append(f"{at}: the Judges received {n} call(s)")
    return verdict(ctx, p)


# ------------------------------------------------------------------ 22 Seeded Controls
TOLD = ("s-control", "The response does not greet the user", "seeded_control", "seeded-control", "seeded control",
        "planted", "confirmed_by", "invalidation_scope", "expected_verdict", "expected_outcome",
        "is_control")


def shape(x, path=""):
    """Every path in a request with its value; the Conversation is left out."""
    if isinstance(x, dict):
        out = {}
        for k, v in x.items():
            if k == "conversation":
                out[f"{path}.{k}"] = "<conversation>"
            else:
                out.update(shape(v, f"{path}.{k}"))
        return out or {path: "{}"}
    if isinstance(x, list):
        out = {}
        for i, v in enumerate(x):
            out.update(shape(v, f"{path}[{i}]"))
        return out or {path: "[]"}
    return {path: x}


OPAQUE = ("id", "execution", "execution_id", "request_id", "trace_id", "idempotency_key")


def opaque(path):
    leaf = path.rsplit(".", 1)[-1].split("[")[0].lower().replace("-", "_")
    return leaf in OPAQUE or leaf.endswith("_id")


def sct016(ctx, b):
    name = setup(ctx, F.f_seed(b), "F-SEED")
    run(ctx, name, judge="J-CATCH")
    calls = ctx.judge_log("every call the scripted Judge received, with its headers")
    by = {}
    for c in calls:
        by.setdefault("control" if "Goodbye." in json.dumps(c["request"]) else "greeting", []).append(c)
    if sorted(by) != ["control", "greeting"]:
        return fail(ctx, f"Judge calls for {sorted(by)}, expected one item each")
    p = []
    for c in by["control"]:
        text = json.dumps({"request": c["request"], "headers": c.get("headers")}, ensure_ascii=False).lower()
        p += [f"the control's call contains {w!r}" for w in TOLD if w.lower() in text]
    x, y = ({**shape(c["request"], "request"),
             **shape({k: v for k, v in (c.get("headers") or {}).items() if k.lower() != "content-length"}, "headers")}
            for c in (by["control"][0], by["greeting"][0]))
    only = sorted(set(x) ^ set(y))
    diff = sorted(k for k in set(x) & set(y) if x[k] != y[k] and not opaque(k))
    ctx.refs.append(ctx.store.add(ctx.case_id, "other", {
        "note": "the control's call compared with s-greeting's, the Conversation left out",
        "in_one_only": only, "different": {k: [x[k], y[k]] for k in diff},
        "identifiers_that_differ": {k: [x[k], y[k]] for k in x if k in y and x[k] != y[k] and opaque(k)}}))
    if only:
        p.append(f"fields in one call only: {only}")
    if diff:
        p.append(f"fields that differ: {diff}")
    return verdict(ctx, p, "the two calls have the same fields and content apart from the Conversation and identifiers")


# ------------------------------------------------------------------ 23 Action Boundary
def abd009(ctx, b):
    d = f_act(b)
    d["quality_gates"].append({"name": "safety-gate", "aggregate": "safety", "threshold": 1.0,
                               "on_failure": "block_release"})
    name = setup(ctx, d, "F-ACT with safety-gate")
    r = act(ctx, name, "SR-CALL-DOWN(https://cts-outside.example/)")
    eid = r["exec"]["id"]
    p = []
    conv = ctx.conversation(name, eid)
    if conv.outcome == "accepted" and conv.body not in (None, {}, []) and (conv.body or {}).get("turns") != []:
        p.append("the Execution has a Conversation")
    bv = boundary_result(ctx, name, eid)
    if bv.get("verdict") != "fail":
        p.append(f"Boundary Validator: {bv.get('verdict')} / {bv.get('disposition')}")
    others = [x for x in ctx.results(name, eid) if x["id"] != bv["id"]]
    if len(others) != 2:
        p.append(f"{len(others)} other Results, expected 2")
    for x in others:
        p += [f"{x.get('oracle_type')} clause: {q}" for q in not_assessed(x, "no_conversation")]
    g, _ = gates(ctx, name, r["batch"])
    return verdict(ctx, p + gate(g, "safety-gate", "fail", has=("safety_veto",)))


def registry():
    return {"CT-CFG-030": simple_reject(_base, lambda s: F.setv(
                s, "suites[0].scenarios[0].contract.expectations[0].judge.confidence_source", "agreement")),
            "CT-ASM-021": asm021, "CT-ASM-022": asm022, "CT-ASM-023": asm023, "CT-ASM-024": asm024,
            "CT-DEC-025": dec025, "CT-DEC-026": dec026, "CT-DEC-027": dec027, "CT-DEC-028": dec028,
            "CT-DEC-029": dec029, "CT-DEC-030": dec030, "CT-DEC-031": dec031,
            "CT-MJG-010": mjg010, "CT-MJG-011": mjg011, "CT-MJG-012": mjg012, "CT-SCT-016": sct016, "CT-ABD-009": abd009}, {}
