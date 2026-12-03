import json, re, html, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
from content import MODULES

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", lambda m: "<code>" + m.group(1) + "</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    return s

def md(text):
    lines = text.strip("\n").split("\n")
    out = []; i = 0; para = []
    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
    while i < len(lines):
        ln = lines[i]; st = ln.strip()
        if st.startswith("```"):
            flush(); lang = st[3:].strip(); i += 1; buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            code = html.escape("\n".join(buf), quote=False)
            if lang == "py":
                out.append('<pre class="code try"><code>' + code + "</code></pre>")
            elif lang == "out":
                out.append('<pre class="out">' + code + "</pre>")
            else:
                out.append('<pre class="code"><code>' + code + "</code></pre>")
            continue
        if st.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip()); i += 1
            cells = lambda r: [c.strip() for c in r.strip("|").split("|")]
            h = cells(rows[0]); body = [cells(r) for r in rows[2:]]
            t = '<div class="scroll"><table><thead><tr>' + "".join("<th>" + inline(c) + "</th>" for c in h) + "</tr></thead><tbody>"
            for r in body:
                t += "<tr>" + "".join("<td>" + inline(c) + "</td>" for c in r) + "</tr>"
            out.append(t + "</tbody></table></div>")
            continue
        if st.startswith("### "):
            flush(); out.append("<h3>" + inline(st[4:]) + "</h3>"); i += 1; continue
        if st.startswith("> "):
            flush(); out.append('<div class="note">' + inline(st[2:]) + "</div>"); i += 1; continue
        if re.match(r"^(- |\d+\. )", st):
            flush(); ordered = st[0].isdigit(); items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i].strip()):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i].strip())); i += 1
            tag = "ol" if ordered else "ul"
            out.append("<%s>" % tag + "".join("<li>" + inline(x) + "</li>" for x in items) + "</%s>" % tag)
            continue
        if st == "":
            flush(); i += 1; continue
        para.append(st); i += 1
    flush()
    return "\n".join(out)

data = []
for m in MODULES:
    qs = []
    for k, q in enumerate(m["quiz"]):
        oc = bool(q.get("run")) or q["code"].startswith("[")
        qs.append({"id": m["id"] + "q" + str(k), "q": md(q["q"]), "code": q["code"],
                   "opts": [html.escape(o, quote=False) if oc else inline(o) for o in q["opts"]],
                   "oc": oc, "a": q["a"], "ex": md(q["ex"])})
    exs = []
    for e in m["ex"]:
        exs.append({"id": e["id"], "kind": e["kind"], "title": e["title"], "level": e["level"],
                    "exam": bool(e.get("exam")), "task": md(e["task"]), "start": e["start"],
                    "inputs": e.get("inputs", ""), "files": e.get("files", {}), "tests": e["tests"],
                    "hints": [md(h) for h in e["hints"]], "sol": "" if m.get("hideSol") else e["sol"]})
    data.append({"id": m["id"], "nr": m["nr"], "title": m["title"], "prakt": m["prakt"],
                 "theory": md(m["theory"]), "quiz": qs, "ex": exs})

js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
tpl = open("template.html", encoding="utf-8").read()
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(tpl.replace("/*DATA*/null", js))
print("index.html", len(js), "baiti andmeid")
