"""Extra extraction for the NCD 3 workbook (ncd3_workbook/), used by extract.py.

On top of the flashcards / order / A-D drills that extract.py already builds, every unit gets
    notes      the explanation boxes, tables and rule sections, as structured blocks
    free       exercise E: free writing with a model answer
and the exam-drill chapters drills/M1-M8 become lessons 23-30 with their own section types:
    bank       M1  gap text + word bank          chat    M2  chat with missing replies
    choice     M3  pick the missing sentence     match   M4  who says what (A/B/C)
    free       M5-M7 writing / speaking tasks    checklist  M8 self-check before the exam

Text markup in `notes` (and wherever rich text is shown): ⟦Danish⟧ ⟪bold⟫ ⟬key form⟭.
"""

from __future__ import annotations

import re
from pathlib import Path

import extract as ex

BOOK = "ncd3_workbook"
FIRST_DRILL_LESSON = 23
GROUPS = {"G": "Part I · 语法技能树", "T": "Part II · 分主题伴学", "M": "Part III · 题型专项"}
BREAK = "␤"
CIRCLED = "①②③④⑤⑥⑦⑧"


# ---------------------------------------------------------------- text helpers
def mark(s: str) -> str:
    """Turn bold macros into ⟪⟫ / ⟬⟭ markers (plain flatten() would drop the emphasis)."""
    out, i = [], 0
    while i < len(s):
        m = re.match(r"\\(textbf|da|dabold)\{", s[i:])
        if not m:
            out.append(s[i])
            i += 1
            continue
        arg, i = ex.read_group(s, i + m.end() - 1)
        inner = mark(arg)
        if not ex.flatten(inner, italic=False):
            continue
        out.append({"textbf": f"⟪{inner}⟫", "da": rf"\textit{{⟪{inner}⟫}}", "dabold": rf"\textit{{⟬{inner}⟭}}"}[m.group(1)])
    return "".join(out)


def rich(s: str) -> str:
    text = ex.flatten(mark(s).replace(r"\newline", BREAK).replace(r"\\", BREAK))
    text = re.sub(rf"\s*{BREAK}\s*", "\n", text).strip()
    return text.replace(ex.BLANK, "___")


def blocks_between(tex: str, env: str) -> list[tuple[str, str]]:
    """[(title, body)] of every \\begin{env}{title} ... \\end{env}."""
    out = []
    for m in re.finditer(rf"\\begin\{{{env}\}}", tex):
        title, i = ex.read_group(tex, m.end())
        out.append((title, tex[i:tex.index(rf"\end{{{env}}}", i)]))
    return out


def env_body(tex: str, env: str) -> str:
    m = re.search(rf"\\begin\{{{env}\}}(?:\[[^\]]*\])?(.*?)\\end\{{{env}\}}", tex, re.S)
    return m.group(1) if m else ""


def items_of(tex: str, env: str = "enumerate") -> list[str]:
    return [x.strip() for x in re.split(r"\\item\b", env_body(tex, env))[1:]]


# ---------------------------------------------------------------- notes
def table_block(body: str) -> dict:
    """xltabular body (after the column spec) -> {head, rows}."""
    body = body[body.index("\\toprule"):].split("\\bottomrule")[0]
    rows = []
    for row in re.split(r"\\\\(?!\w)", re.sub(r"\\(?:toprule|midrule|endfirsthead|endhead)\b", "", body)):
        cells = [rich(c) for c in re.split(r"(?<!\\)&", row)]
        if any(cells):
            rows.append(cells)
    head = [re.sub("[⟪⟫]", "", c) for c in rows[0]]
    return {"t": "table", "head": head, "rows": rows[1:]}


def paragraph_blocks(tex: str) -> list[dict]:
    """Free text: paragraphs, with ① ② ③ runs split into a list."""
    out = []
    for para in re.split(r"\n\s*\n|\\par\b", tex):
        text = rich(para)
        if not text:
            continue
        parts = [p.strip(" ；;") for p in re.split(rf"(?=[{CIRCLED}])", text)]
        if sum(p[:1] in CIRCLED for p in parts if p) >= 2:
            if parts[0] and parts[0][0] not in CIRCLED:
                out.append({"t": "p", "x": parts[0]})
            out.append({"t": "ul", "items": [p for p in parts if p and p[0] in CIRCLED]})
        else:
            out.append({"t": "p", "x": text})
    return out


def note_blocks(tex: str) -> list[dict]:
    """Walk a stretch of LaTeX and return note blocks in document order."""
    out: list[dict] = []
    token = re.compile(r"\\(regel|eks|fejl)\{|\\begin\{(itemize|enumerate|xltabular|grammatikbox|tipbox)\}")
    i = 0
    while i < len(tex):
        m = token.search(tex, i)
        out += paragraph_blocks(tex[i:m.start()] if m else tex[i:])
        if not m:
            break
        if m.group(1):
            n = {"regel": 1, "eks": 2, "fejl": 3}[m.group(1)]
            args, j = [], m.end() - 1
            for _ in range(n):
                arg, j = ex.read_group(tex, j)
                args.append(rich(arg))
            if m.group(1) == "regel":
                out.append({"t": "h", "x": args[0]})
            elif m.group(1) == "eks":
                out.append({"t": "eks", "da": args[0], "zh": args[1]})
            else:
                out.append({"t": "fejl", "wrong": args[0], "right": args[1], "zh": args[2]})
            i = j
            continue
        env = m.group(2)
        end = tex.index(rf"\end{{{env}}}", m.end())
        body = tex[m.end():end]
        i = end + len(rf"\end{{{env}}}")
        if env in ("grammatikbox", "tipbox"):
            title, j = ex.read_group(body, 0)
            out.append({"t": "box", "x": rich(title), **({"tip": True} if env == "tipbox" else {})})
            out += note_blocks(body[j:])
        elif env == "xltabular":
            out.append(table_block(body))
        else:
            out.append({"t": "ol" if env == "enumerate" else "ul",
                        "items": [rich(x) for x in re.split(r"\\item\b", body)[1:]]})
    return out


def clean_layout(tex: str) -> str:
    return re.sub(r"\\renewcommand\{\\arraystretch\}\{[^}]*\}|\\centering|\\small\b", "", tex)


def notes_section(tex: str, title: str = "讲解") -> dict:
    return {"id": "notes", "type": "notes", "tab": "讲解", "title": title, "blocks": note_blocks(clean_layout(tex))}


def split_code(title: str) -> tuple[str, str]:
    code, _, rest = title.partition(" · ")
    return code, rest


# ---------------------------------------------------------------- units L01-L22
def extend_lesson(lesson: dict, tex: str) -> list[str]:
    """Add code/group, the notes section and free exercise E to a lesson from extract.parse_lesson."""
    tag = f"{BOOK}/L{lesson['lesson']:02d}"
    report = []
    lesson["code"], lesson["title_da"] = split_code(lesson["title_da"])
    lesson["group"] = GROUPS[lesson["code"][0]]
    start, stop = tex.index(r"\ncdsubsec{一、"), tex.index(r"\ncdsubsec{三、")
    body = re.sub(r"\\ncdsubsec\{[^\n]*\}\n", "\n", tex[start:stop])
    lesson["sections"].insert(0, notes_section(body, "规则与讲解" if lesson["code"][0] == "G" else "表达与讲解"))

    for s in lesson["sections"]:
        if s["type"] != "drill":
            continue
        for it in s["items"]:
            it["prompt"] = it["prompt"].rstrip(" →")
        if s["id"] == "E":
            s["type"] = "free"
            s["tab"] = "练习 E"
            s["speak"] = "口头" in s["title"]
            s.pop("open", None)
            s["items"] = [{"prompt": it["prompt"], "model": [it["accept"][0]],
                           **({"explain": re.sub(r"^点评[：:]\s*", "", it["explain"])} if it.get("explain") else {})}
                          for it in s["items"]]
        # every "(a / b)" choice must contain the keyed answer
        for k, it in enumerate(s["items"], 1):
            if it.get("kind") != "cloze" or it["prompt"].count(ex.BLANK) != 1:
                continue
            m = re.search(r"\{\{_\}\} ?\(⟦([^⟧]* / [^⟧]*)⟧\)", it["prompt"])
            if m and not any(a in m.group(1).split(" / ") for a in it["blanks"][0]):
                report.append(f"{tag} {s['id']}{k}: answer {it['blanks'][0]} not among the options ({m.group(1)})")
    return report


# ---------------------------------------------------------------- drill chapters M1-M8
def set_blocks(tex: str) -> list[dict]:
    """Every \\ncddrillset with its body (up to the next set / sub-section)."""
    hits = list(re.finditer(r"\\ncddrillset\{", tex))
    out = []
    for k, m in enumerate(hits):
        args, i = [], m.end() - 1
        for _ in range(4):
            arg, i = ex.read_group(tex, i)
            args.append(ex.plain(arg))
        end = hits[k + 1].start() if k + 1 < len(hits) else tex.index(r"\ncdsubsec", i)
        out.append({"kind": args[0], "name": args[1], "da": args[2], "zh": args[3], "body": tex[i:end]})
    return out


def answer_sets(tex: str) -> dict[str, str]:
    """{'Set 1': answer block}"""
    ans = env_body(tex, "answerbox")
    hits = list(re.finditer(r"\\textbf\{(Set \w+) 答案", ans))
    return {m.group(1): ans[m.start():hits[k + 1].start() if k + 1 < len(hits) else len(ans)] for k, m in enumerate(hits)}


def keyed(block: str) -> list[dict]:
    out = []
    for raw in items_of(block):
        a = ex.parse_answer(raw)
        out.append({"answer": a["segments"][0], "explain": a["explain"]})
    return out


def lettered(tex: str) -> list[dict]:
    """\\item[\\textbf{A.}] text -> [{k: 'A', da: text}]"""
    out = []
    for raw in re.split(r"\\item\[", env_body(tex, "itemize"))[1:]:
        label, _, rest = raw.partition("]")
        out.append({"k": ex.plain(label).strip(". "), "da": ex.plain(rest).replace("（Eksempel）", "")})
    return out


def paragraphs(tex: str) -> list[str]:
    return [p for p in (ex.flatten(x) for x in re.split(r"\n\s*\n", tex)) if p]


def lines(tex: str) -> list[str]:
    """\\\\-separated lines of a letter or dialogue."""
    return [t for t in (ex.plain(x) for x in re.split(r"\\\\(?:\[[^\]]*\])?", tex)) if t]


def head(s: dict, sid: str, stype: str) -> dict:
    return {"id": sid, "type": stype, "tab": s["name"], "title": s["da"], "title_zh": s["zh"]}


def bank_section(s: dict, ans: str, where: str) -> tuple[dict, list[str]]:
    text = blocks_between(s["body"], "emailbox")[0][1]
    text = re.sub(r"\\textbf\{\(0\) \\underline\{(.*?)\}\}", r"⟪\1⟫", text)
    text = re.sub(r"\\textbf\{\(\d\)\}\s*(?=\\underline)", "", text)
    words = [ex.plain(w).strip() for w in re.split(r"\\ \|\\ |\\ \|", blocks_between(s["body"], "grammatikbox")[0][1]
                                                   .replace(r"\centering\bfseries\color{NCDNavy}", ""))]
    words = [w for w in words if w]
    sec = head(s, "set" + s["name"].split()[1], "bank")
    sec |= {"instruction": "点词库里的词填进选中的空格。每个词只用一次，会剩下 6 个。",
            "text": paragraphs(text), "example": words[0].removeprefix("0: "), "words": words[1:], "items": keyed(ans)}
    rep = [f"{where}: '{it['answer']}' not in the word bank" for it in sec["items"] if it["answer"] not in sec["words"]]
    if "".join(sec["text"]).count(ex.BLANK) != len(sec["items"]) or len(sec["words"]) != 12:
        rep.append(f"{where}: gaps/answers/words do not add up")
    return sec, rep


def chat_section(s: dict, ans: str, where: str) -> tuple[dict, list[str]]:
    options = lettered(blocks_between(s["body"], "grammatikbox")[0][1])
    example = next(o for o in options if o["k"] == "Z")["da"]
    turns, gap = [], 0
    for raw in re.split(r"\\item\[", env_body(blocks_between(s["body"], "emailbox")[0][1], "itemize"))[1:]:
        label, _, rest = raw.partition("]")
        who = re.sub(r"^\(\d\)\s*", "", ex.plain(label)).strip(": ")
        if "\\underline" in rest:
            turns.append({"who": who, "gap": gap})
            gap += 1
        elif "例句" in rest:
            turns.append({"who": who, "da": example, "example": True})
        else:
            turns.append({"who": who, "da": ex.plain(rest)})
    sec = head(s, "set" + s["name"].split()[1], "chat")
    sec |= {"instruction": "为每个空格选一条合适的回复，6 条里会剩下 3 条。",
            "turns": turns, "options": [o for o in options if o["k"] != "Z"], "items": keyed(ans)}
    keys = {o["k"] for o in sec["options"]}
    rep = [] if gap == len(sec["items"]) and all(it["answer"] in keys for it in sec["items"]) else [f"{where}: chat gaps vs answers"]
    return sec, rep


def choice_section(s: dict, ans: str, where: str) -> tuple[dict, list[str]]:
    items = []
    for (_, body), key in zip(blocks_between(s["body"], "emailbox"), keyed(ans)):
        text = re.sub(r"\\textbf\{\d\.\}", "", body[:body.index(r"\begin{itemize}")])
        items.append({"prompt": ex.flatten(text), "options": lettered(body), **key})
    sec = head(s, "set" + s["name"].split()[1], "choice") | {"instruction": "选出最适合放进空格的句子。", "items": items}
    ok = len(items) == 5 and all(it["prompt"].count(ex.BLANK) == 1 and len(it["options"]) == 4
                                 and it["answer"] in "ABCD" for it in items)
    return sec, [] if ok else [f"{where}: malformed multiple-choice set"]


def match_section(s: dict, ans: str, where: str) -> tuple[dict, list[str]]:
    people = []
    for title, body in blocks_between(s["body"], "emailbox"):
        k, _, name = ex.plain(title).partition(". ")
        people.append({"k": k, "name": name, "paras": paragraphs(body)})
    q = blocks_between(s["body"], "grammatikbox")[0][1]
    prompts = [ex.plain(re.sub(r"\\hfill.*", "", x, flags=re.S)) for x in items_of(q)]
    sec = head(s, "set" + s["name"].split()[1], "match")
    sec |= {"instruction": "每个问题选一个人。同一个人可以是多道题的答案。", "people": people,
            "example": ex.plain(re.sub(r"\\textbf\{0\. \(Eksempel\)\}", "", q[:q.index(r"\begin{enumerate}")])),
            "items": [{"prompt": p, **key} for p, key in zip(prompts, keyed(ans))]}
    ok = len(people) == 3 and len(sec["items"]) == 7 and all(it["answer"] in "ABC" for it in sec["items"])
    return sec, [] if ok else [f"{where}: malformed matching set"]


def warmup_items(s: dict, ans: str, where: str) -> tuple[list[dict], list[str]]:
    raw = re.search(r"热身.*?(\\begin\{enumerate\}.*?\\end\{enumerate\})", s["body"], re.S).group(1)
    out, rep = [], []
    for p, a in zip(items_of(raw), items_of(ans)):
        parsed = ex.parse_answer(a)
        item = {"prompt": ex.flatten(p), "kind": "cloze", "blanks": parsed["groups"], "explain": parsed["explain"],
                "set": f"{s['name']} {s['zh']}"}
        if item["prompt"].count(ex.BLANK) != len(item["blanks"]):
            rep.append(f"{where}: warm-up blanks vs answers")
        out.append(item)
    return out, rep


def model_text(ans: str, label: str) -> list[str]:
    i = ans.index(r"\textit{", ans.index(label))
    return lines(ex.read_group(ans, i + len(r"\textit"))[0])


def comment(ans: str) -> str:
    m = re.search(r"\{\\small （(.*)）\}", ans, re.S)
    return re.sub(r"^点评[：:]\s*", "", ex.flatten(m.group(1))) if m else ""


def writing_section(s: dict, ans: str, min_words: int) -> dict:
    title, body = blocks_between(s["body"], "emailbox")[0]
    task: list[dict] = []
    if "\\begin{itemize}" in body:
        pre, post = body.split(r"\begin{itemize}", 1)
        task = [{"t": "p", "x": x} for x in (rich(p) for p in re.split(r"\\\\", pre)) if x]
        task.append({"t": "ul", "items": [rich(x) for x in re.split(r"\\item\b", post.split(r"\end{itemize}")[0])[1:]]})
    else:
        task = [{"t": "p", "x": x} for x in lines(body)]
    model = model_text(ans, "B1 参考")
    sec = head(s, "set" + s["name"].split()[1], "free")
    return sec | {"instruction": "先自己写，再看范文。草稿会保存在本机浏览器里。", "min": min_words, "max": 135,
                  "items": [{"task": task, "model": model, "explain": comment(ans)}]}


def oral_section(s: dict, ans: str) -> dict:
    pics = [rich(x) for x in items_of(blocks_between(s["body"], "grammatikbox")[0][1], "itemize")]
    questions = [ex.plain(x) for x in items_of(blocks_between(s["body"], "emailbox")[0][1])]
    points = [p.strip(" ；;。") for p in re.split(r"\d\.\s*", comment(ans).removeprefix("Del 2 要点："))[1:]]
    sec = head(s, "set" + s["name"].split()[1], "free")
    items = [{"label": "Del 1 看图对话", "task": [{"t": "p", "x": "四张图都要谈到，说出你的看法和理由，并向搭档提问。"},
                                              {"t": "ul", "items": pics}], "model": model_text(ans, "Del 1")}]
    items += [{"label": f"Del 2 第 {k} 问", "prompt": f"⟦{q}⟧", "explain": p}
              for k, (q, p) in enumerate(zip(questions, points), 1)]
    return sec | {"instruction": "先开口说一遍（可以录音），也可以写下关键词，再看示范。", "speak": True, "items": items}


def parse_drill(path: Path) -> tuple[dict, list[str]]:
    tex = ex.strip_comments(path.read_text(encoding="utf-8"))
    code, title_da, title_zh, spec, strategy = ex.macro_args(tex, "ncddrillchapter", 5)
    lesson = {"book": BOOK, "lesson": FIRST_DRILL_LESSON - 1 + int(code[1:]), "code": code, "group": GROUPS["M"],
              "title_da": ex.plain(title_da), "title_zh": ex.plain(title_zh), "spec": ex.plain(spec), "sections": []}
    report: list[str] = []
    intro = tex[tex.index("\n\\begin{") if code != "M8" else 0:]
    if code == "M8":
        box = blocks_between(tex, "grammatikbox")[0]
        rows = table_block(box[1])["rows"]
        lesson["sections"].append({"id": "check", "type": "checklist", "tab": "考前自检", "title": rich(box[0]),
                                   "instruction": "达到门槛就打勾。勾选会保存在本机浏览器里。",
                                   "items": [{"name": r[0], "where": r[1], "goal": r[2].lstrip("☐ ")} for r in rows]})
        loop = tex[tex.index(r"\ncdsubsec{三、"):]
        sec = notes_section(re.sub(r"\\ncdsubsec\{[^\n]*\}\n", "\n", loop), "进入全真模考：四步闭环")
        lesson["sections"].append(sec | {"tab": "模考安排"})
        return lesson, report

    first = intro.index(r"\ncddrillset")
    notes = re.sub(r"\\ncdsubsec\{[^\n]*\}\n", "\n", intro[:first])
    sec = notes_section(notes, "解题方法")
    sec["blocks"].insert(0, {"t": "p", "x": rich(strategy)})
    lesson["sections"].append(sec)
    answers = answer_sets(tex)
    warm: list[dict] = []
    tasks: list[dict] = []
    for s in set_blocks(tex):
        where, ans = f"{BOOK}/{code} {s['name']}", answers[s["name"]]
        builder = {"M1": bank_section, "M2": chat_section, "M3": choice_section, "M4": match_section}.get(code)
        if builder:
            section, rep = builder(s, ans, where)
        else:
            items, rep = warmup_items(s, ans, where)
            warm += items
            section = oral_section(s, ans) if code == "M7" else writing_section(s, ans, 105 if code == "M5" else 90)
        tasks.append(section)
        report += rep
    if warm:
        lesson["sections"].append({"id": "warmup", "type": "drill", "tab": "热身", "title": "句型热身", "items": warm})
    lesson["sections"] += tasks
    return lesson, report
