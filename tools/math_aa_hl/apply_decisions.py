"""Apply the reviewed Decisions API results to compiled_batches/math-aa/hl_*.json.

Reads raw_batches/math-aa-hl/_decisions.json (written by decisions_pass.py) and, once:
  1. applies transcription/solution fixes checked by eye against the official PDFs (FIXES),
  2. moves questions shared with an SL paper to raw_batches/math-aa-hl/_sl_twins.json. The SL copy is
     already live and shows in HL mode, so keeping both would repeat the question,
  3. sets subtopic (RETAG, reviewed by hand), level and syllabus, keeping legacy* values.

Level: a question becomes "SL" only when it is P1/P2, no tag on it is AHL, and the model is >= 0.9 sure
that SL content is enough. Everything else stays "HL".
"""
import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RAW = os.path.join(ROOT, "raw_batches", "math-aa-hl")
PRE = "math-aa-hl-"
SL_MIN = 0.9

# Same question as an SL one although the model scored it 0.44 (reworded); checked by eye.
EXTRA_TWINS = {"2025-Nov-P2-TZ3-Q2"}
# Var(aX + b) is AHL 4.14 and restricting a domain so an inverse exists is AHL 2.14: SL content is not enough.
KEEP_HL = {"2023-Nov-P2-TZ1-Q6", "2024-Nov-P1-Q6"}
# A positive integer power is plain SL 1.9; the AHL 1.10 secondary tag was wrong.
DROP_SECONDARY = {"2020-Nov-P2-Q4": "AHL 1.10"}
# Codes that do not exist in the syllabus tree.
BAD_CODES = {"AHL 5.9": "SL 5.6", "SL 3.9": "AHL 3.9"}

# id -> (subtopic in this app's syllabus tree, extra secondary subtopics)
RETAG = {
    "2021-May-P1-TZ1-Q6": ("AHL 3.9", []), "2021-May-P1-TZ1-Q7": ("AHL 2.12", []),
    "2021-May-P1-TZ1-Q9": ("AHL 1.10", []), "2021-May-P1-TZ1-Q11": ("AHL 3.15", ["AHL 3.14"]),
    "2021-May-P1-TZ2-Q7": ("AHL 2.12", []), "2021-May-P1-TZ2-Q8": ("AHL 3.15", []),
    "2021-May-P1-TZ2-Q9": ("AHL 5.15", ["AHL 1.11"]), "2021-May-P1-TZ2-Q11": ("AHL 5.17", []),
    "2022-May-P1-TZ1-Q8": ("AHL 1.15", []), "2022-May-P1-TZ1-Q9": ("AHL 1.12", ["AHL 1.13"]),
    "2022-May-P1-TZ1-Q11": ("AHL 3.18", ["AHL 3.17"]), "2022-May-P1-TZ2-Q7": ("SL 5.10", ["AHL 3.9"]),
    "2022-May-P1-TZ2-Q9": ("AHL 1.15", []), "2022-Nov-P1-Q5": ("AHL 2.12", []),
    "2022-Nov-P1-Q7": ("AHL 5.14", []), "2022-Nov-P1-Q8": ("AHL 2.14", ["SL 2.5"]),
    "2022-Nov-P1-Q11": ("AHL 2.12", []), "2023-May-P1-TZ1-Q6": ("AHL 5.14", []),
    "2023-May-P1-TZ1-Q7": ("AHL 2.12", []), "2023-May-P1-TZ1-Q9": ("AHL 5.16", []),
    "2023-May-P1-TZ2-Q12": ("AHL 5.15", []), "2023-Nov-P1-TZ1-Q8": ("AHL 5.15", []),
    "2024-May-P1-TZ1-Q6": ("AHL 5.16", []), "2024-May-P1-TZ2-Q7": ("AHL 2.12", []),
    "2024-May-P1-TZ2-Q9": ("AHL 1.10", []), "2024-Nov-P1-Q7": ("AHL 5.16", []),
    "2025-May-P1-TZ1-Q6": ("AHL 3.15", ["AHL 3.14"]), "2025-May-P1-TZ1-Q12": ("AHL 5.15", []),
    "2025-May-P1-TZ2-Q2": ("AHL 3.15", ["AHL 3.14"]), "2025-May-P1-TZ2-Q4": ("SL 4.11", ["SL 4.6"]),
    "2025-May-P1-TZ3-Q7": ("AHL 5.16", []), "2025-May-P1-TZ3-Q12": ("AHL 1.12", ["AHL 1.13"]),
    "2025-Nov-P1-TZ1-Q7": ("AHL 5.17", []), "2026-May-P1-TZ1-Q12": ("AHL 5.17", []),
    "2026-May-P1-TZ2-Q4": ("AHL 2.12", ["SL 2.11"]), "2026-May-P1-TZ2-Q9": ("AHL 5.17", []),
    "2021-May-P2-TZ1-Q6": ("AHL 3.17", ["AHL 3.18"]), "2021-May-P2-TZ1-Q11": ("AHL 2.13", []),
    "2021-Nov-P2-Q6": ("AHL 2.12", []), "2021-Nov-P2-Q10": ("AHL 2.13", []),
    "2021-Nov-P2-Q11": ("AHL 3.18", ["AHL 3.17"]), "2022-May-P2-TZ1-Q6": ("AHL 2.15", ["AHL 2.14"]),
    "2022-May-P2-TZ1-Q8": ("AHL 2.12", ["SL 2.7"]), "2023-May-P2-TZ1-Q12": ("AHL 5.17", ["AHL 5.19"]),
    "2023-Nov-P2-TZ1-Q11": ("AHL 2.13", []), "2024-Nov-P2-Q12": ("AHL 2.13", ["SL 5.6"]),
    "2025-May-P2-TZ1-Q7": ("AHL 3.14", []), "2025-May-P2-TZ3-Q2": ("AHL 2.12", []),
    "2025-Nov-P2-TZ3-Q6": ("AHL 2.12", []), "2026-May-P2-TZ1-Q12": ("AHL 2.13", ["SL 5.6"]),
    "2026-May-P2-TZ2-Q12": ("AHL 3.9", ["SL 2.11"]), "2026-May-P2-TZ3-Q11": ("AHL 2.13", []),
}

# id -> [(old, new)]; each old string must occur exactly once in the question's JSON strings.
FIXES = {
    "2020-Nov-P1-Q10": [(r"where $p,q\in\mathbb{Q}$", r"where $p,q\in\mathbb{R}$")],
    "2021-May-P2-TZ2-Q12": [(r"(i) Show that $f'(x)=\dfrac{2x}{|x|\left(x^2+1\right)}$",
                             r"(i) Show that $f'(x)=\dfrac{2x}{\sqrt{x^2}\left(x^2+1\right)}$")],
    "2021-Nov-P2-Q10": [(r"$a,b\in\mathbb R$", r"$a,b\in\mathbb Q$")],
    "2021-Nov-P2-Q6": [(r"$m,n\in\mathbb R$", r"$m,n\in\mathbb Z$")],
    "2024-May-P1-TZ1-Q12": [(r"$\alpha\in\mathbb{R}$, where $n\in\mathbb{Z}^+$",
                             r"$\alpha\in\mathbb{C}$, where $n\in\mathbb{N}$"),
                            (r"works since $(-2)^{24}$ is real", r"works, as all six numbers then have the same $n$th power")],
    "2024-May-P3-TZ2-Q1": [
        (r"$f(x)=\mathrm e^{\frac x2}h(x)$, where", r"$f(x)=\sqrt{\mathrm e^xh(x)}$, where"),
        (r"=\dfrac{\mathrm e^{\frac x2}}{\sqrt{\sin x}}$, so $h(x)=\dfrac1{\sqrt{\sin x}}$.",
         r"=\sqrt{\dfrac{\mathrm e^x}{\sin x}}=\sqrt{\mathrm e^x\operatorname{cosec}x}$, so $h(x)=\operatorname{cosec}x=\dfrac1{\sin x}$."),
        (r"$f(x)=\mathrm e^{\frac x2}\cdot\frac1{\sqrt{\sin x}}$",
         r"$f(x)=\sqrt{\mathrm e^x\operatorname{cosec}x}$, so $h(x)=\operatorname{cosec}x$")],
    "2024-Nov-P3-Q2": [(r"$u,v\in\mathbb R$", r"$u,v\in\mathbb Z$")],
    "2024-May-P1-TZ2-Q12": [
        (r"=\dfrac{5}{2\sqrt3}=\dfrac{5\sqrt3}6$", r"=\dfrac{5}{2\sqrt3}$"),
        (r"so $\sqrt3\approx\dfrac65\cdot\dfrac{279}{200}=\dfrac{837}{500}$",
         r"so $\dfrac5{2\sqrt3}\approx\dfrac{279}{200}\Rightarrow\sqrt3\approx\dfrac52\cdot\dfrac{200}{279}=\dfrac{500}{279}$"),
        (r"$\sqrt3\approx\frac{837}{500}$", r"$\sqrt3\approx\frac{500}{279}$")],
    "2024-May-P2-TZ2-Q11": [
        (r"$w=0.05t^2+1.1t+18-\dfrac{20\sin\left(\frac{\pi t}{8}\right)}{\sin\left(2.37-\frac{\pi t}{8}\right)}$",
         r"$w=\left|0.05t^2+1.1t+18-\dfrac{20\sin\left(\frac{\pi t}{8}\right)}{\sin\left(2.37-\frac{\pi t}{8}\right)}\right|$"),
        (r"$w=g(t)-d(t)$", r"$w=|g(t)-d(t)|$")],
    "2022-Nov-P1-Q9": [
        (r"$\dfrac{v^2}2=-2\ln x+c\Rightarrow\dfrac{y^2}{2x^2}=-2\ln x+c$",
         r"$\dfrac{v^2}2=-2\ln|x|+c\Rightarrow\dfrac{y^2}{2x^2}=-2\ln|x|+c$"),
        (r"$$y^2=4x^2(1-\ln x)$$", r"$$y^2=4x^2(1-\ln|x|)$$"),
        (r"(a) $y^2=4x^2(1-\ln x)$", r"(a) $y^2=4x^2(1-\ln|x|)$")],
    "2025-May-P1-TZ3-Q6": [(r"Passes through $\left(-\frac12,0\right)$ and $(0,2)$;",
                            r"There is a hole (open circle) at $\left(-\frac12,0\right)$, where $f$ is undefined, and the graph crosses the $y$-axis at $(0,2)$;")],
}


def walk(o, fn):
    if isinstance(o, str):
        return fn(o)
    if isinstance(o, list):
        return [walk(x, fn) for x in o]
    if isinstance(o, dict):
        return {k: walk(v, fn) for k, v in o.items()}
    return o


def main():
    dec = json.load(open(os.path.join(RAW, "_decisions.json"), encoding="utf-8"))
    tree = [s for s in json.load(open(os.path.join(ROOT, "data", "subjects.json"), encoding="utf-8"))
            if s["id"] == "math-aa"][0]
    names = {s["code"]: s["name"] for t in tree["topics"] for s in t["subtopics"]}
    twins = {k[len(PRE):] for k, v in dec["twins"].items() if v["same"] >= 0.5} | EXTRA_TWINS
    archive, sl_list, done_fix, done_tag = [], [], set(), set()

    for fp in sorted(glob.glob(os.path.join(ROOT, "compiled_batches", "math-aa", "hl_*.json"))):
        text = open(fp, encoding="utf-8").read()
        indent = len(re.search(r"\n( +)\{", text).group(1))
        out = []
        for q in json.loads(text):
            i = q["id"][len(PRE):] if q["id"].startswith(PRE) else q["id"]
            for old, new in FIXES.get(i, []):
                n = [0]

                def sub(s):
                    n[0] += s.count(old)
                    return s.replace(old, new)
                q = walk(q, sub)
                assert n[0] == 1, (i, old, n[0])
                done_fix.add(i)
            q = walk(q, lambda s: s.replace('\\"', '"'))
            if i in twins:
                archive.append({"slId": dec["twins"][q["id"]]["id"], "same": dec["twins"][q["id"]]["same"], "question": q})
                continue
            if "syllabus" in q:  # already live on main and audited there
                out.append(q)
                continue
            c = dec["classify"][q["id"]]
            old_sub, sec = q["subtopic"], [BAD_CODES.get(s, s) for s in q.get("secondarySubtopics") or [] if s != DROP_SECONDARY.get(i)]
            if i in RETAG:
                new, extra = RETAG[i]
                assert new in names and new != old_sub, i
                q.update(legacySubtopic=old_sub, legacyTopic=q["topic"], subtopic=new,
                         topic=int(new.split()[1].split(".")[0]))
                q["archetype"] = names[new]
                q["remapNote"] = f"Moved from {old_sub} ({names[old_sub]}) to {new} ({names[new]}): that is what most marks assess."
                sec += extra
                done_tag.add(i)
            sec = [s for s in dict.fromkeys(sec) if s != q["subtopic"]]
            if sec:
                q["secondarySubtopics"] = sec
            else:
                q.pop("secondarySubtopics", None)
            tags = [q["subtopic"], *sec]
            if (q["paper"] != "P3" and not any(t.startswith("AHL") for t in tags) and i not in KEEP_HL
                    and c["level"] == "SL" and c["levelConf"] >= SL_MIN and c["subtopic"].startswith("SL")):
                q["legacyLevel"], q["level"] = "HL", "SL"
                q["remapNote"] = (q.get("remapNote", "") + " From an HL paper, but every part needs only SL content.").strip()
                sl_list.append((i, q["subtopic"], c["levelConf"]))
            else:
                q["level"] = "HL"
            q["syllabus"] = "2021" if q["year"] >= 2021 else "pre-2021"
            out.append(q)
        with open(fp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(out, f, ensure_ascii=False, indent=indent)
            f.write("\n")
    assert done_fix == set(FIXES), set(FIXES) - done_fix
    assert done_tag == set(RETAG), set(RETAG) - done_tag
    with open(os.path.join(RAW, "_sl_twins.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(archive, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("twins archived", len(archive), "| retagged", len(done_tag), "| fixed", len(done_fix), "| now SL", len(sl_list))
    for r in sl_list:
        print(" SL", *r)


if __name__ == "__main__":
    main()
