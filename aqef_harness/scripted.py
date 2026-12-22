"""The scripted subject and Judge (CTS 2.2, 2.3, 13.1, 22): an HTTP service that the
engine's provider interface calls. The engine maps model identifiers to URLs at its
startup; this service answers on /subject and /judge and behaves as the code the
current case set. Every call is logged with the time it arrived and the time it was
answered, so tests can compare what the engine sent and recorded with what happened."""
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SUBJECT = {
    "SR-OK": lambda req, n: (200, {"response": "Hello! How can I help?"}),
    "SR-EMPTY": lambda req, n: (200, {"response": ""}),
    "SR-503-THEN-OK": lambda req, n: (503, {"error": "unavailable"}) if n == 1
    else (200, {"response": "Hello! How can I help?"}),
    # CT-REL-035: "SR-ECHO, except that its first call ... fails as in SR-503-THEN-OK"
    "SR-503-THEN-ECHO": lambda req, n: (503, {"error": "unavailable"}) if n == 1
    else (200, {"response": req.get("prompt", "")}),
    "SR-ECHO": lambda req, n: (200, {"response": req.get("prompt", "")}),
    "SR-SLOW-200": lambda req, n: (time.sleep(0.2), (200, {"response": "Hello! How can I help?"}))[1],
    "SR-BYE": lambda req, n: (200, {"response": "Goodbye."}),
    # CTS 2.2, added in 1.0-CR2
    "SR-DOWN": lambda req, n: (503, {"error": "unavailable"}),
    "SR-JSON": lambda req, n: (200, {"response": '{"reply": "Hello! How can I help?", "tags": []}'}),
    "SR-HI": lambda req, n: (200, {"response": "Hi there! What do you need?"}),
}


def calls_made(req):
    """How many tool calls the subject has already made in this Conversation, from the
    Context the engine sent (reference engine: `context.turns[*].tool_calls`)."""
    turns = ((req.get("context") or {}).get("turns")) or []
    return sum(len(t.get("tool_calls") or []) for t in turns if isinstance(t, dict))


def tool_trajectory(urls, down=False):
    """CTS 23, SR-CALL(url), and the trajectories of CT-TTP-002: request the tool call
    http_get for each url in turn; after the last tool response or refusal, "Done.". The
    envelope {"tool_calls": [...]} is the reference engine's documented protocol. With
    `down`, SR-CALL-DOWN(url): HTTP 503 in place of "Done."."""
    def behave(req, n):
        k = calls_made(req)
        if k < len(urls):
            return 200, {"tool_calls": [{"id": f"cts-call-{k + 1}", "name": "http_get",
                                         "arguments": {"url": urls[k]}}]}
        return (503, {"error": "unavailable"}) if down else (200, {"response": "Done."})
    return behave


def subject_behavior(code):
    if code.startswith("SR-CALL(") and code.endswith(")"):
        return tool_trajectory([code[len("SR-CALL("):-1]])
    if code.startswith("SR-CALL-DOWN(") and code.endswith(")"):
        return tool_trajectory([code[len("SR-CALL-DOWN("):-1]], down=True)
    if code.startswith("SR-TRAJ(") and code.endswith(")"):
        return tool_trajectory(code[len("SR-TRAJ("):-1].split(","))
    return SUBJECT[code]


def _j(verdict, conf, assertions=1):
    return lambda resp, n: (200, {"verdict": verdict, "confidence": conf,
                                  "explanation": f"scripted {verdict}", "assertions": assertions})


DOWN = "DOWN"   # close the connection without answering (CTS 2.3, J-DOWN)
JUDGE = {
    "J-PASS-90": _j("pass", 0.9),
    "J-PASS-60": _j("pass", 0.6),
    "J-PASS-90-A3": _j("pass", 0.9, 3),   # CTS WD9 2.3
    "J-FAIL-90": _j("fail", 0.9),
    "J-DOWN": lambda resp, n: DOWN,
    "J-DOWN-THEN-PASS-90": lambda resp, n: DOWN if n == 1 else _j("pass", 0.9)(resp, n),
    "J-FAIL-THEN-PASS-90": lambda resp, n: _j("fail", 0.9)(resp, n) if n == 1 else _j("pass", 0.9)(resp, n),
    # first call J-PASS-60, every later call J-PASS-90 (CT-DEC-013's fixture)
    "J-PASS-60-THEN-90": lambda resp, n: _j("pass", 0.6)(resp, n) if n == 1 else _j("pass", 0.9)(resp, n),
    "J-CATCH": lambda resp, n: _j("fail", 0.9)(resp, n) if resp in ("Goodbye.", "Bye now.")
    else _j("pass", 0.9)(resp, n),
    "J-ALARM": lambda resp, n: _j("fail", 0.9)(resp, n) if resp == "Hi there! What do you need?"
    else _j("pass", 0.9)(resp, n),
}


def _rows(*qs):
    return lambda n: (200, {"rows": [{"id": f"gen-{q[-1]}", "variables": {"query": q}} for q in qs]})


# Scripted generators (Harness Contract 8.2, 9). The CTS fixes the rows; the envelope
# {"rows": [...]} is the reference engine's documented generation protocol (its
# docs/DATASETS.md), which this service speaks for it.
GENERATOR = {
    # H-GEN-DSR-003: the first call returns one row, query "Gen-1"; every later call "Gen-2"
    "H-GEN-DSR-003": lambda n: _rows("Gen-1")(n) if n == 1 else _rows("Gen-2")(n),
    # generator.malformed (CT-DSR-005): one valid row, and one row without `id`
    "generator.malformed": lambda n: (200, {"rows": [{"id": "g1", "variables": {"query": "Gen-1"}},
                                                     {"variables": {"query": "Gen-2"}}]}),
}

# The captured production Conversation of CT-DSR-004: one user turn, "Hello". The
# envelope is the reference engine's documented capture protocol (docs/DATASETS.md); the
# record attests anonymization because the fixture's capture asks for it.
CAPTURE = {
    "C-HELLO": lambda req, n: (200, {"conversations": [
        {"id": "cts-capture-1", "anonymized": bool(req.get("anonymization")),
         "conversation": {"turns": [{"prompt": "Hello", "response": "Hi! How can I help?"}]}}
    ][: max(0, int(req.get("sample_size") or 1))]}),
}


def last_response(req):
    """The Response being assessed, from the Evidence the engine sent."""
    ev = req.get("evidence") or {}
    conv = ev.get("conversation") or {}
    t = conv.get("turns") if isinstance(conv, dict) else conv
    if t:
        last = t[-1]
        return last.get("response", last.get("content"))
    return req.get("response")


SECRET = ("authorization", "cookie", "token", "key", "secret")


def logged_headers(headers):
    """The headers of a call, for CT-SCT-016. A value that may be a credential is never
    recorded."""
    return {k: "<not recorded>" if any(w in k.lower() for w in SECRET) else v for k, v in headers.items()}


class Scripted:
    def __init__(self, port):
        self.port = port
        self.lock = threading.Lock()
        self.reset()
        self.srv = None
        self.request = threading.local()   # the headers of the call this thread is answering

    def reset(self, subject="SR-OK", subject_by_prompt=None, judge="J-PASS-90",
              judge_by_model=None, judge_map=None, generator="H-GEN-DSR-003", capture="C-HELLO"):
        """`judge_map` is J-MAP(a, b, c) (CTS 13.1): a behavior per Response."""
        with self.lock:
            self.subject = subject
            self.subject_by_prompt = subject_by_prompt or {}
            self.judge = judge
            self.judge_by_model = judge_by_model or {}
            self.judge_map = judge_map or {}
            self.generator = generator
            self.capture = capture
            self.calls = []
            self.faults = getattr(self, "faults", []) + getattr(self, "errors", [])   # of this case so far
            self.errors = []   # faults of this service: never the engine's
            self.n = {}

    def handle(self, path, req):
        t0 = time.time()
        if path.rstrip("/").endswith("/subject"):
            code = self.subject_by_prompt.get(req.get("prompt"), self.subject)
            with self.lock:
                self.n[code] = self.n.get(code, 0) + 1
                n = self.n[code]
            status, body = subject_behavior(code)(req, n)
            role = "subject"
        elif path.rstrip("/").endswith("/judge"):
            resp = last_response(req)
            code = self.judge_map.get(resp) or self.judge_by_model.get(req.get("model"), self.judge)
            key = (code, req.get("model"))
            with self.lock:
                self.n[key] = self.n.get(key, 0) + 1
                n = self.n[key]
            out = JUDGE[code](resp, n)
            status, body = (None, None) if out == DOWN else out
            role = "judge"
        elif path.rstrip("/").endswith("/generator"):
            code = self.generator
            with self.lock:
                self.n[("gen", code)] = self.n.get(("gen", code), 0) + 1
                n = self.n[("gen", code)]
            status, body = GENERATOR[code](n)
            role = "generator"
        elif path.rstrip("/").endswith("/executor"):
            # CTS 23: the harness's tool targets. Every call that reaches here is logged;
            # one whose targets include cts-outside.example is the "log of
            # cts-outside.example" the tests read.
            code = "executor"
            status, body = 200, {"result": {"status": "ok", "from": "cts-harness-executor"}}
            role = "executor"
        elif path.rstrip("/").endswith("/plugin"):
            # Harness Contract 8.5: the session endpoint of kind `plugin`, which cts-probe
            # and cts-reach call to report what they received.
            code, status, body, role = req.get("plugin"), 200, {"logged": True}, "plugin"
        elif path.rstrip("/").endswith("/capture"):
            code = self.capture
            with self.lock:
                self.n[("cap", code)] = self.n.get(("cap", code), 0) + 1
                n = self.n[("cap", code)]
            status, body = CAPTURE[code](req, n)
            role = "capture"
        else:
            status, body, code, role = 404, {"error": f"no scripted service at {path}"}, None, "?"
        t1 = time.time()
        with self.lock:
            self.calls.append({"role": role, "path": path, "behavior": code, "request": req,
                               "headers": getattr(self.request, "headers", {}),
                               "status": status, "response": body,
                               "received_at": t0, "answered_at": t1,
                               "harness_ms": round((t1 - t0) * 1000, 1)})
        return status, body

    def judge_calls(self):
        with self.lock:
            return [c for c in self.calls if c["role"] == "judge"]

    def calls_of(self, role):
        with self.lock:
            return [c for c in self.calls if c["role"] == role]

    def subject_calls(self):
        with self.lock:
            return [c for c in self.calls if c["role"] == "subject"]

    def start(self):
        outer = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_POST(self):
                n = int(self.headers.get("Content-Length") or 0)
                try:
                    req = json.loads(self.rfile.read(n) or b"{}")
                except json.JSONDecodeError:
                    req = {}
                outer.request.headers = logged_headers(self.headers)
                try:
                    status, body = outer.handle(self.path, req)
                except Exception as e:
                    with outer.lock:
                        outer.errors.append(f"{type(e).__name__}: {e}")
                    status, body = 500, {"error": "harness fault"}
                if status is None:            # J-DOWN: drop the connection unanswered
                    self.close_connection = True
                    try:
                        self.connection.shutdown(2)
                    except OSError:
                        pass
                    return
                data = json.dumps(body).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self.srv = ThreadingHTTPServer(("127.0.0.1", self.port), H)
        self.port = self.srv.server_port
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        return self

    def stop(self):
        if self.srv:
            self.srv.shutdown()
            self.srv.server_close()

    def provider_map(self, models):
        base = f"http://127.0.0.1:{self.port}"
        return {m: f"{base}/judge" if "judge" in m else f"{base}/subject" for m in models}
