# Valideerib content.py: lahendused läbivad testid, vigased algkoodid kukuvad läbi,
# küsimuste õiged vastused vastavad päris väljundile. Sama loogika on ka brauseris.
import io, os, re, sys, json, tempfile, traceback, builtins
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import MODULES

class Out:
    def __init__(s): s.o = []; s.p = []; s.n = 0
    def write(s, x, puhas=True):
        x = str(x); s.n += len(x)
        if s.n > 100000: raise RuntimeError("VÄLJUND_LIIGA_PIKK")
        s.o.append(x)
        if puhas: s.p.append(x)
        return len(x)
    def flush(s): pass

def run(code, inputs, files):
    d = tempfile.mkdtemp(); old = os.getcwd(); os.chdir(d)
    for n, c in (files or {}).items():
        open(n, "w", encoding="utf-8").write(c)
    v = Out(); pos = [0]
    def inp(prompt=""):
        v.write(str(prompt), False)
        if pos[0] >= len(inputs):
            v.write("\n", False); raise EOFError("SISEND_OTSAS")
        r = inputs[pos[0]]; pos[0] += 1; v.write(r + "\n", False); return r
    g = {"__name__": "__main__", "input": inp}
    so, se = sys.stdout, sys.stderr; sys.stdout = v; sys.stderr = v
    err = None
    try:
        exec(compile(code, "sinu_kood.py", "exec"), g)
    except SystemExit: pass
    except SyntaxError as e: err = (type(e).__name__, e.lineno, e.msg)
    except BaseException as e:
        ln = None
        for fr in traceback.extract_tb(e.__traceback__):
            if fr.filename == "sinu_kood.py": ln = fr.lineno
        err = (type(e).__name__, ln, str(e))
    finally:
        sys.stdout, sys.stderr = so, se
    for val in list(g.values()):
        if isinstance(val, io.IOBase):
            try: val.close()
            except Exception: pass
    out_files = {}
    for f in os.listdir("."):
        out_files[f] = open(f, encoding="utf-8").read()
    os.chdir(old)
    return "".join(v.o), "".join(v.p), err, out_files

def norm(s): return re.sub(r"\s+", " ", s.lower()).strip()
def nums(s): return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", s)]

def numsok(exp, got):
    used = [False] * len(got)
    for e in exp:
        tol = 1e-9 if float(e).is_integer() else 0.011
        ok = False
        for i, g in enumerate(got):
            if not used[i] and abs(g - e) <= tol:
                used[i] = True; ok = True; break
        if not ok: return False, e
    return True, None

def check(t, puhas, err, files_out):
    if err: return "viga " + str(err)
    p = norm(puhas)
    if "nums" in t:
        ok, e = numsok(t["nums"], nums(puhas))
        if not ok: return "puudub arv %s" % e
    if "numsNot" in t:
        got = nums(puhas)
        for e in t["numsNot"]:
            if any(abs(g - e) < 1e-9 for g in got): return "ei tohi olla arvu %s" % e
    if t.get("nonempty") and not p: return "väljund tühi"
    for h in t.get("has", []):
        if norm(h) not in p: return "puudub '%s'" % h
    for h in t.get("hasnt", []):
        if norm(h) in p: return "ei tohi olla '%s'" % h
    for h in t.get("once", []):
        if p.count(norm(h)) != 1: return "pole täpselt 1x '%s'" % h
    for fn, lst in t.get("fileHas", {}).items():
        if fn not in files_out: return "fail puudub " + fn
        for h in lst:
            if norm(h) not in norm(files_out[fn]): return "failis puudub " + h
    for fn, lst in t.get("fileHasnt", {}).items():
        for h in lst:
            if fn in files_out and norm(h) in norm(files_out[fn]): return "failis ei tohi olla " + h
    return None

FORBID = [r"\b(max|min|sum|sorted|reversed|enumerate|zip)\s*\(", r"\.(sort|index|count|pop|remove|insert|extend|reverse|copy|clear)\s*\("]
def exam_warn(code):
    c = re.sub(r"#[^\n]*", "", code)
    c = re.sub(r"\"(?:[^\"\\\n]|\\.)*\"|'(?:[^'\\\n]|\\.)*'", '""', c)
    w = []
    for f in FORBID: w += re.findall(f, c)
    if len(re.findall(r"\bopen\s*\(", c)) > 1 and "head.txt" not in code: w.append("open x2")
    return w

def run_test(ex, code, t):
    full = code + ("\n" + t["lisa"] + "\n" if t.get("lisa") else "")
    files = t.get("files", ex.get("files", {}))
    o, p, e, fo = run(full, t.get("in", []), files)
    return check(t, p, e, fo), o

problems = 0; nex = 0; nq = 0
for m in MODULES:
    for q in m["quiz"]:
        nq += 1
        if not q.get("run"): continue
        o, p, e, _ = run(q["code"], q.get("inputs", []), {})
        right = q["opts"][q["a"]]
        if right.startswith("Tekib viga"):
            good = e is not None and e[0] in right
        else:
            good = e is None and norm(p) == norm(right)
        if not good:
            problems += 1; print("QUIZ", m["id"], q["code"][:30], "->", repr(p), e, "vs", right)
        # teised valikud ei tohi olla samuti õiged
        for i, opt in enumerate(q["opts"]):
            if i != q["a"] and not opt.startswith("Tekib") and e is None and norm(p) == norm(opt):
                problems += 1; print("QUIZ dup", m["id"], opt)
    for ex in m["ex"]:
        nex += 1
        for i, t in enumerate(ex["tests"] if ex["sol"] else []):
            r, o = run_test(ex, ex["sol"], t)
            if r:
                problems += 1; print("SOL FAIL", ex["id"], i, r, "\n", o)
        if ex.get("exam") and ex["sol"]:
            w = exam_warn(ex["sol"])
            if w: problems += 1; print("SOL EXAM", ex["id"], w)
        if ex["kind"] == "paranda":
            fails = [run_test(ex, ex["start"], t)[0] for t in ex["tests"]]
            if not any(fails):
                problems += 1; print("BUGGY PASSES", ex["id"])
            else:
                print("ok", ex["id"], "->", next(f for f in fails if f)[:70])
        else:
            fails = [run_test(ex, ex["start"], t)[0] for t in ex["tests"]]
            if not all(fails):
                problems += 1; print("STARTER PASSES", ex["id"])
print("moodulid", len(MODULES), "ülesandeid", nex, "küsimusi", nq, "probleeme", problems)
