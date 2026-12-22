"""Build compiled_batches/batch_11_specimen_sl.json: IB specimen and example questions written for the current
Math AA course (Questionbank codes SPM, EXN, EXM). Transcribed from the Questionbank PDFs; the printouts drop some
brackets, so every answer was also checked numerically.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "compiled_batches", "batch_11_specimen_sl.json")
EXAMPLE = "IB example question written by senior examiners for the current course."
SPECIMEN = "From the IB specimen paper for the current course."
P21, P22, P23 = ("4342 SL 2.1 Equations of straight lines part%d.pdf" % i for i in (1, 2, 3))
LOGS = "4332 SL 1.7 Laws of exponents and logs.pdf"
PROOF = "4331 SL 1.6 Simple proof.pdf"
SEQ = "4327 SL 1.2 Arithmetic sequences and series.pdf"
Q = []


def q(code, sub, arch, diff, pdf, page, statement, parts, steps, final, sec=(), marks=None, img=None, note=""):
    series, paper, _, tz, num = code.split(".")
    marks = marks or sum(m for _, m, _ in parts)
    Q.append({
        "id": f"QB-{code}", "source": f"IB QB · {code}", "sourceType": "questionbank", "year": 2020,
        "session": "Specimen", "paper": f"P{paper}", "tz": tz, "qnum": int(num),
        "section": "B" if marks >= 10 else "A", "marks": marks, "calculator": paper == "2",
        "topic": int(sub.split()[1].split(".")[0]), "subtopic": sub, "archetype": arch, "difficulty": diff,
        "pdfFile": pdf, "pdfPage": page, "msFile": "", "msAvailable": True, "hasDiagram": bool(img),
        "diagramImages": [img] if img else [], "statementLatex": statement,
        "parts": [{"label": a, "marks": m, "promptLatex": t} for a, m, t in parts],
        "steps": [{"part": p, "title": t, "marks": m.split(), "contentLatex": c, "gdcTip": g[0] if g else None}
                  for p, t, m, c, *g in steps],
        "finalAnswerLatex": final, "msNotes": (note + " " + (SPECIMEN if series == "SPM" else EXAMPLE)).strip(),
        "syllabus": "2021", "level": "SL", **({"secondarySubtopics": list(sec)} if sec else {}),
    })


q("SPM.1.SL.TZ0.3", "SL 1.6", "Deductive Algebraic Proof", "Easy", PROOF, 53, "Let $n\\in\\mathbb{Z}$.",
  [("(a)", 2, r"Show that $(2n-1)^2+(2n+1)^2=8n^2+2$."),
   ("(b)", 3, "Hence, or otherwise, prove that the sum of the squares of any two consecutive odd integers is even.")],
  [("(a)", "Expand the left side", "(M1) A1 AG", r"$\text{LHS}=(4n^2-4n+1)+(4n^2+4n+1)=8n^2+2=\text{RHS}$"),
   ("(b)", "Name the integers", "R1", r"For $n\in\mathbb{Z}$, $2n-1$ and $2n+1$ represent any two consecutive odd integers."),
   ("(b)", "Factor out $2$", "A1", r"$8n^2+2=2(4n^2+1)$"),
   ("(b)", "Conclude", "R1 AG", "$2$ is a factor and $4n^2+1$ is an integer, so the sum of the squares is even.")],
  "(a) Shown; (b) Proved: the sum is $2(4n^2+1)$")

q("SPM.1.SL.TZ0.5", "SL 2.5", "Composite & Inverse Functions", "Easy", P23, 148,
  r"The functions $f$ and $g$ are defined such that $f(x)=\dfrac{x+3}4$ and $g(x)=8x+5$.",
  [("(a)", 2, r"Show that $(g\circ f)(x)=2x+11$."),
   ("(b)", 3, r"Given that $(g\circ f)^{-1}(a)=4$, find the value of $a$.")],
  [("(a)", "Form the composite", "M1 A1 AG", r"$g\left(\dfrac{x+3}4\right)=8\left(\dfrac{x+3}4\right)+5=2x+6+5=2x+11$"),
   ("(b)", "Undo the inverse", "(M1) (A1)", r"$(g\circ f)^{-1}(a)=4\Rightarrow a=(g\circ f)(4)=2\times4+11$"),
   ("(b)", "Evaluate", "A1", "$a=19$")], "(a) Shown; (b) $a=19$")

q("SPM.1.SL.TZ0.6", "SL 1.7", "Logarithm Laws & Exponential Equations", "Hard", LOGS, 123, "",
  [("(a)", 3, r"Show that $\log_9(\cos2x+2)=\log_3\sqrt{\cos2x+2}$."),
   ("(b)", 5, r"Hence or otherwise solve $\log_3(2\sin x)=\log_9(\cos2x+2)$ for $0<x<\dfrac\pi2$.")],
  [("(a)", "Change of base", "M1 A1", r"$\log_9(\cos2x+2)=\dfrac{\log_3(\cos2x+2)}{\log_39}$"),
   ("(a)", "Power law", "A1 AG", r"$=\dfrac12\log_3(\cos2x+2)=\log_3\sqrt{\cos2x+2}$"),
   ("(b)", "Equate the arguments and square", "M1 A1",
    r"$2\sin x=\sqrt{\cos2x+2}\Rightarrow4\sin^2x=\cos2x+2$"),
   ("(b)", "Use the double-angle identity", "(M1)", r"$\cos2x=1-2\sin^2x$, so $6\sin^2x=3$"),
   ("(b)", "Solve", "A1 A1", r"$\sin x=\dfrac1{\sqrt2}$ (positive for $0<x<\frac\pi2$), so $x=\dfrac\pi4$")],
  r"(a) Shown; (b) $x=\dfrac\pi4$", ["SL 3.6", "SL 3.8"])

q("SPM.2.SL.TZ0.3", "SL 1.4", "Compound Interest & Doubling Time (TVM)", "Medium",
  "4329 SL 1.4 Financial apps - compound interest and depreciation.pdf", 123,
  "On 1st January 2020, Laurie invests $\\$P$ in an account that pays a nominal annual interest rate of $5.5\\%$, "
  "compounded **quarterly**.\n\nThe amount of money in Laurie's account **at the end of each year** follows a geometric "
  "sequence with common ratio, $r$.",
  [("(a)", 3, "Find the value of $r$, giving your answer to four significant figures."),
   ("(b)", 3, "Laurie makes no further deposits to or withdrawals from the account. Find the year in which the amount of "
              "money in Laurie's account will become double the amount she invested.")],
  [("(a)", "Growth factor for one year", "(M1) (A1)", r"$r=\left(1+\dfrac{5.5}{4\times100}\right)^4$"),
   ("(a)", "Evaluate", "A1", r"$r=1.05614\ldots\approx1.056$"),
   ("(b)", "Set the amount to $2P$", "(M1) (A1)", r"$2P=P\left(1+\dfrac{5.5}{100\times4}\right)^{4n}\Rightarrow n=12.7$ years",
    r"In the TVM solver use PV $=-1$, FV $=2$, I% $=5.5$, P/Y $=$ C/Y $=4$: $N=50.7\ldots$ quarters, i.e. $12.7$ years."),
   ("(b)", "Interpret", "A1", "$12.7$ years after 1st January 2020 is during $2032$.")],
  "(a) $r=1.056$; (b) $2032$", ["SL 1.3"])

q("SPM.2.SL.TZ0.9", "SL 3.7", "Sinusoidal Functions & Periodic Modelling", "Hard", P22, 331,
  r"Consider a function $f$, such that $f(x)=5.8\sin\left(\dfrac\pi6(x+1)\right)+b$, $0\le x\le10$, $b\in\mathbb{R}$."
  "\n\nThe function $f$ has a local maximum at the point $(2,\\,21.8)$, and a local minimum at $(8,\\,10.2)$.\n\n"
  r"A second function $g$ is given by $g(x)=p\sin\left(\dfrac{2\pi}9(x-3.75)\right)+q$, $0\le x\le10$; $p,q\in\mathbb{R}$. "
  r"The function $g$ passes through the points $(3,\,2.5)$ and $(6,\,15.1)$.",
  [("(a)", 2, "Find the period of $f$."), ("(b)(i)", 2, "Find the value of $b$."),
   ("(b)(ii)", 2, "Hence, find the value of $f(6)$."), ("(c)", 5, "Find the value of $p$ and the value of $q$."),
   ("(d)", 2, "Find the value of $x$ for which the functions have the greatest difference.")],
  [("(a)", "Period", "A1 A1", r"$\dfrac\pi6=\dfrac{2\pi}{\text{period}}$, so the period is $12$"),
   ("(b)(i)", "Midline", "(M1) A1", r"$b=\dfrac{21.8+10.2}2=16$"),
   ("(b)(ii)", "Substitute $x=6$", "(M1) A1", r"$f(6)=5.8\sin\left(\dfrac\pi6(6+1)\right)+16=13.1$"),
   ("(c)", "Form two equations", "(M1) A1",
    r"$p\sin\left(\dfrac{2\pi}9(3-3.75)\right)+q=2.5$ and $p\sin\left(\dfrac{2\pi}9(6-3.75)\right)+q=15.1$"),
   ("(c)", "Solve the system", "(M1) A1 A1", r"The sines are $-\dfrac12$ and $1$, so $1.5p=12.6$. Hence $p=8.4$ and $q=6.7$."),
   ("(d)", "Maximise the difference", "(M1) A1", r"The maximum of $|f(x)-g(x)|$ on $0\le x\le10$ is at $x=1.64$.",
    r"Graph $y=|f(x)-g(x)|$ in radian mode and use the maximum function.")],
  "(a) $12$; (b)(i) $b=16$; (b)(ii) $13.1$; (c) $p=8.4$, $q=6.7$; (d) $x=1.64$", ["SL 2.10"])

q("EXM.1.SL.TZ0.1", "SL 1.6", "Deductive Algebraic Proof", "Medium", PROOF, 63, "",
  [("(a)", 2, r"Explain why any integer can be written in the form $4k$ or $4k+1$ or $4k+2$ or $4k+3$, where $k\in\mathbb{Z}$."),
   ("(b)", 6, r"Hence prove that the square of any integer can be written in the form $4t$ or $4t+1$, where $t\in\mathbb{Z}^+$.")],
  [("(a)", "Divide by $4$", "M1 R1 AG", "On division by $4$, any integer leaves a remainder of $0$, $1$, $2$ or $3$. Hence it "
    "has the form $4k$, $4k+1$, $4k+2$ or $4k+3$."),
   ("(b)", "Square $4k$", "M1 A1", "$(4k)^2=16k^2=4(4k^2)=4t$"),
   ("(b)", "Square $4k+1$", "M1 A1", "$(4k+1)^2=16k^2+8k+1=4(4k^2+2k)+1=4t+1$"),
   ("(b)", "Square $4k+2$", "A1", "$(4k+2)^2=16k^2+16k+4=4(4k^2+4k+1)=4t$"),
   ("(b)", "Square $4k+3$", "A1 AG", "$(4k+3)^2=16k^2+24k+9=4(4k^2+6k+2)+1=4t+1$. All four cases are covered.")],
  "(a) Explained; (b) Proved by the four cases",
  note=r"The IB states $t\in\mathbb{Z}^+$, although the integers $0$ and $\pm1$ give $t=0$.")

q("EXN.1.SL.TZ0.2", "SL 1.7", "Logarithm Laws & Exponential Equations", "Easy", LOGS, 2,
  r"Solve the equation $2\ln x=\ln9+4$. Give your answer in the form $x=p\mathrm e^q$ where $p,q\in\mathbb{Z}^+$.", [],
  [("", "Combine the logarithms", "(M1) (M1)", r"$\ln x^2-\ln9=4\Rightarrow\ln\dfrac{x^2}9=4$"),
   ("", "Exponentiate", "A1", r"$\dfrac{x^2}9=\mathrm e^4$"),
   ("", "Solve, with $x>0$", "A1 A1", r"$x=\sqrt{9\mathrm e^4}=3\mathrm e^2$, so $p=3$ and $q=2$")],
  r"$x=3\mathrm e^2$", marks=5)

q("EXN.1.SL.TZ0.3", "SL 4.7", "Discrete Random Variables & Expected Value", "Medium", P22, 231,
  "The following table shows the probability distribution of a discrete random variable $X$ where $x=1,2,3,4$.\n\n"
  "| $x$ | $1$ | $2$ | $3$ | $4$ |\n|---|---|---|---|---|\n| $\\mathrm P(X=x)$ | $k^2$ | $7k+2$ | $-2k$ | $3k^2$ |\n\n"
  "Find the value of $k$, justifying your answer.", [],
  [("", "Probabilities sum to $1$", "(M1) A1", "$k^2+7k+2-2k+3k^2=1\\Rightarrow4k^2+5k+1=0$"),
   ("", "Solve the quadratic", "M1 A1", r"$(k+1)(4k+1)=0\Rightarrow k=-1$ or $k=-\dfrac14$"),
   ("", "Reject the invalid value", "R1 A1", r"$k=-1$ gives $\mathrm P(X=2)=-5<0$, which is impossible, so $k=-\dfrac14$.")],
  r"$k=-\dfrac14$", ["SL 2.7"], marks=6)

q("EXN.1.SL.TZ0.4", "SL 1.2", "Arithmetic Sequences & Series", "Medium", SEQ, 106,
  "The first three terms of an arithmetic sequence are $u_1$, $5u_1-8$ and $3u_1+8$.",
  [("(a)", 2, "Show that $u_1=4$."),
   ("(b)", 4, "Prove that the sum of the first $n$ terms of this arithmetic sequence is a square number.")],
  [("(a)", "Equal differences", "(M1) A1 AG", "$(5u_1-8)-u_1=(3u_1+8)-(5u_1-8)\\Rightarrow6u_1=24\\Rightarrow u_1=4$"),
   ("(b)", "Common difference", "(A1)", "The terms are $4,12,20$, so $d=8$."),
   ("(b)", "Sum formula", "M1 A1", r"$S_n=\dfrac n2\big(2u_1+(n-1)d\big)=\dfrac n2\big(8+8(n-1)\big)$"),
   ("(b)", "Write as a square", "A1 AG", "$S_n=4n^2=(2n)^2$, which is a square number.")],
  "(a) Shown; (b) $S_n=(2n)^2$", ["SL 1.6"])

q("EXN.1.SL.TZ0.5", "SL 2.5", "Composite Functions", "Medium", P22, 236,
  r"The functions $f$ and $g$ are defined for $x\in\mathbb{R}$ by $f(x)=x-2$ and $g(x)=ax+b$, where $a,b\in\mathbb{R}$."
  "\n\n" r"Given that $(f\circ g)(2)=-3$ and $(g\circ f)(1)=5$, find the value of $a$ and the value of $b$.", [],
  [("", r"Use $(f\circ g)(2)=-3$", "(M1) A1", r"$(f\circ g)(x)=ax+b-2$, so $2a+b-2=-3\Rightarrow2a+b=-1$"),
   ("", r"Use $(g\circ f)(1)=5$", "(M1) A1", r"$(g\circ f)(x)=a(x-2)+b$, so $-a+b=5$"),
   ("", "Solve the system", "M1 A1", "Subtracting gives $3a=-6$, so $a=-2$ and $b=3$.")],
  "$a=-2$, $b=3$", marks=6)

q("EXN.1.SL.TZ0.8", "SL 2.5", "Inverse Functions & Restricted Domains", "Hard", P23, 322,
  r"The following diagram shows the graph of $y=-1-\sqrt{x+3}$ for $x\ge-3$." "\n\n"
  r"A function $f$ is defined by $f(x)=-1-\sqrt{x+3}$ for $x\ge-3$.",
  [("(a)", 3, r"Describe a sequence of transformations that transforms the graph of $y=\sqrt x$ for $x\ge0$ to the graph of "
              r"$y=-1-\sqrt{x+3}$ for $x\ge-3$."),
   ("(b)", 1, "State the range of $f$."), ("(c)", 5, "Find an expression for $f^{-1}(x)$, stating its domain."),
   ("(d)", 5, "Find the coordinates of the point(s) where the graphs of $y=f(x)$ and $y=f^{-1}(x)$ intersect.")],
  [("(a)", "Transformations in order", "A1 A1 A1", "For example: a reflection in the $x$-axis, then a horizontal translation "
    "$3$ units to the left, then a vertical translation $1$ unit down."),
   ("(b)", "Range", "A1", r"$f(x)\le-1$"),
   ("(c)", "Swap $x$ and $y$", "M1 A1", r"$x=-1-\sqrt{y+3}\Rightarrow\sqrt{y+3}=-(x+1)$"),
   ("(c)", "Square and rearrange", "A1 A1", "$y+3=(x+1)^2\\Rightarrow f^{-1}(x)=(x+1)^2-3$"),
   ("(c)", "Domain", "A1", r"The domain of $f^{-1}$ is the range of $f$: $x\le-1$."),
   ("(d)", "Intersect with $y=x$", "M1", "The point of intersection lies on $y=x$: $(x+1)^2-3=x$"),
   ("(d)", "Solve the quadratic", "M1 A1", "$x^2+x-2=0\\Rightarrow(x+2)(x-1)=0\\Rightarrow x=-2,\\ 1$"),
   ("(d)", "Reject the invalid root", "R1 A1", r"As $x\le-1$, the only solution is $x=-2$, so the point is $(-2,-2)$.")],
  r"(a) reflection in the $x$-axis, $3$ left, $1$ down; (b) $f(x)\le-1$; (c) $f^{-1}(x)=(x+1)^2-3$, $x\le-1$; (d) $(-2,-2)$",
  ["SL 2.11", "SL 2.7"], img="assets/pages/QB-EXN.1.SL.TZ0.8.png",
  note="In (a) other correct sequences are accepted, but not the word \u201cmove\u201d for a translation.")

q("EXN.2.SL.TZ0.2", "SL 3.4", "Radians, Arc Length, Sectors & Segments", "Medium", P21, 18,
  r"The following diagram shows a circle with centre $\mathrm O$ and radius $3$. Points $\mathrm A$, $\mathrm P$ and "
  r"$\mathrm B$ lie on the circumference of the circle." "\n\n"
  r"Chord $[\mathrm{AB}]$ has length $L$ and $\mathrm A\hat{\mathrm O}\mathrm B=\theta$ radians.",
  [("(a)", 2, r"Show that arc $\mathrm{APB}$ has length $6\pi-3\theta$."), ("(b)", 2, r"Show that $L=\sqrt{18-18\cos\theta}$."),
   ("(c)", 3, r"Arc $\mathrm{APB}$ is twice the length of chord $[\mathrm{AB}]$. Find the value of $\theta$.")],
  [("(a)", "Arc length formula", "(M1) A1 AG", r"The angle for arc $\mathrm{APB}$ is $2\pi-\theta$, so its length is $3(2\pi-\theta)=6\pi-3\theta$."),
   ("(b)", "Cosine rule", "(M1) A1 AG", r"$L^2=3^2+3^2-2(3)(3)\cos\theta\Rightarrow L=\sqrt{18-18\cos\theta}$"),
   ("(c)", "Set up the equation", "A1", r"$6\pi-3\theta=2\sqrt{18-18\cos\theta}$"),
   ("(c)", "Solve", "(M1) A1", r"$\theta=2.49219\ldots\approx2.49$", "Graph both sides in radian mode and find the intersection.")],
  r"(a) Shown; (b) Shown; (c) $\theta=2.49$", ["SL 3.2"], img="assets/pages/QB-EXN.2.SL.TZ0.2.png")

q("EXN.2.SL.TZ0.6", "SL 5.11", "Area Between Two Curves", "Medium", P21, 32,
  r"Consider the curves $y=x^2\sin x$ and $y=-1-\sqrt{1+4(x+2)^2}$ for $-\pi\le x\le0$.",
  [("(a)", 3, "Find the $x$-coordinates of the points of intersection of the two curves."),
   ("(b)", 4, "Find the area, $A$, of the region enclosed by the two curves.")],
  [("(a)", "Solve graphically", "(M1) A1 A1", r"$x^2\sin x=-1-\sqrt{1+4(x+2)^2}$ gives $x=-2.76258\ldots\approx-2.76$ and "
    r"$x=-1.53741\ldots\approx-1.54$", "Work in radian mode and ignore solutions outside the domain."),
   ("(b)", "Top curve minus bottom curve", "(M1) (A1)",
    r"$A=\displaystyle\int_{-2.762\ldots}^{-1.537\ldots}\left(-1-\sqrt{1+4(x+2)^2}-x^2\sin x\right)\mathrm dx$"),
   ("(b)", "Evaluate", "A2", r"$A=1.47083\ldots\approx1.47$")],
  "(a) $x=-2.76$, $x=-1.54$; (b) $A=1.47$", ["SL 2.10"])

q("EXN.2.SL.TZ0.7", "SL 1.3", "Geometric Sequences & Series", "Hard", SEQ, 143,
  "Helen and Jane both commence new jobs each starting on an annual salary of $\\$70\\,000$. At the start of each new year, "
  "Helen receives an annual salary increase of $\\$2400$.\n\nLet $\\$H_n$ represent Helen's annual salary at the start of her "
  "$n$th year of employment.\n\nAt the start of each new year, Jane receives an annual salary increase of $3\\%$ of her previous "
  "year's annual salary. Jane's annual salary, $\\$J_n$, at the start of her $n$th year of employment is given by "
  "$J_n=70\\,000(1.03)^{n-1}$.\n\nAt the start of year $N$, Jane's annual salary exceeds Helen's annual salary for the first time.",
  [("(a)", 2, r"Show that $H_n=2400n+67\,600$."),
   ("(b)", 1, "Given that $J_n$ follows a geometric sequence, state the value of the common ratio, $r$."),
   ("(c)(i)", 3, "Find the value of $N$."),
   ("(c)(ii)", 2, "For the value of $N$ found in part (c)(i), state Helen's annual salary and Jane's annual salary, correct to the nearest dollar."),
   ("(d)", 4, "Find Jane's total earnings at the start of her $10$th year of employment. Give your answer correct to the nearest dollar.")],
  [("(a)", "Arithmetic sequence", "(M1) A1 AG", r"$H_n=70\,000+2400(n-1)=2400n+67\,600$"),
   ("(b)", "Common ratio", "A1", "$r=1.03$"),
   ("(c)(i)", "Compare the two salaries", "(M1) (A1)", r"$J_n>H_n$: the equation $70\,000(1.03)^{n-1}=2400n+67\,600$ has solution $n=10.800\ldots$",
    "A table of both sequences also works: Jane is first ahead at $n=11$."),
   ("(c)(i)", "Round up", "A1", "$N=11$"),
   ("(c)(ii)", "Evaluate both", "A1 A1", r"$H_{11}=\$94\,000$ and $J_{11}=\$94\,074$"),
   ("(d)", "Number of years worked", "R1", "At the start of the $10$th year Jane has worked for $9$ years, so $S_9$ is required."),
   ("(d)", "Geometric sum", "(M1) (A1) A1", r"$S_9=\dfrac{70\,000\left(1.03^9-1\right)}{1.03-1}=711\,137.42\ldots\approx\$711\,137$")],
  r"(a) Shown; (b) $1.03$; (c)(i) $N=11$; (c)(ii) Helen $\$94\,000$, Jane $\$94\,074$; (d) $\$711\,137$", ["SL 1.2", "SL 1.4"])

q("EXN.2.SL.TZ0.9", "SL 2.9", "Exponential & Logarithmic Functions/Models", "Hard", P21, 555,
  r"The temperature $T\ ^\circ\mathrm C$ of water $t$ minutes after being poured into a cup can be modelled by "
  r"$T=T_0\mathrm e^{-kt}$ where $t\ge0$ and $T_0,k$ are positive constants." "\n\n"
  r"The water is initially boiling at $100\ ^\circ\mathrm C$. When $t=10$, the temperature of the water is $70\ ^\circ\mathrm C$.",
  [("(a)", 1, "Show that $T_0=100$."), ("(b)", 3, r"Show that $k=\dfrac1{10}\ln\dfrac{10}7$."),
   ("(c)", 2, "Find the temperature of the water when $t=15$."),
   ("(d)", 4, "Sketch the graph of $T$ versus $t$, clearly indicating any asymptotes with their equations and stating the "
              "coordinates of any points of intersection with the axes."),
   ("(e)", 4, r"Find the time taken for the water to have a temperature of $50\ ^\circ\mathrm C$. Give your answer correct to the nearest second."),
   ("(f)", 3, r"The model for the temperature of the water can also be expressed in the form $T=T_0a^{\frac t{10}}$ for $t\ge0$ "
              "and $a$ is a positive constant. Find the exact value of $a$.")],
  [("(a)", "Initial condition", "A1 AG", r"At $t=0$, $T=100$: $100=T_0\mathrm e^0\Rightarrow T_0=100$"),
   ("(b)", "Substitute $t=10$, $T=70$", "M1", r"$70=100\mathrm e^{-10k}\Rightarrow\mathrm e^{-10k}=\dfrac7{10}$"),
   ("(b)", "Take logarithms", "A1 A1 AG", r"$-10k=\ln\dfrac7{10}=-\ln\dfrac{10}7\Rightarrow k=\dfrac1{10}\ln\dfrac{10}7$"),
   ("(c)", "Substitute $t=15$", "(M1) A1", r"$T=100\mathrm e^{-15k}=58.566\ldots\approx58.6\ ^\circ\mathrm C$"),
   ("(d)", "Sketch", "A1 A1 A1 A1", r"A decreasing exponential starting at $(0,100)$, with $T\to0$ as $t\to\infty$ and horizontal "
    "asymptote $T=0$. It does not cross the $t$-axis."),
   ("(e)", "Set $T=50$", "A1", r"$100\mathrm e^{-kt}=50$ where $k=\dfrac1{10}\ln\dfrac{10}7$"),
   ("(e)", "Solve for $t$", "(M1) A1", r"$t=\dfrac{\ln2}{\frac1{10}\ln\frac{10}7}=19.433\ldots$ minutes"),
   ("(e)", "Convert to seconds", "A1", "$0.433\\ldots\\times60=26.0\\ldots$, so the time is $19$ minutes and $26$ seconds."),
   ("(f)", "Substitute $t=10$, $T=70$", "(M1) A1", r"$70=100a^{\frac{10}{10}}$"), ("(f)", "Solve", "A1", r"$a=\dfrac7{10}$")],
  r"(a) Shown; (b) Shown; (c) $58.6\ ^\circ\mathrm C$; (d) decreasing from $(0,100)$, asymptote $T=0$; (e) $19$ min $26$ s; (f) $a=\dfrac7{10}$",
  ["SL 1.7", "SL 2.3"], note="In (d) the asymptote must be given as $T=0$, not $y=0$.")

for x in Q:
    per = {}
    for s in x["steps"]:
        per[s["part"]] = per.get(s["part"], 0) + sum(int(m.strip("()")[1:]) for m in s["marks"] if m != "AG")
    want = {p["label"]: p["marks"] for p in x["parts"]} or {"": x["marks"]}
    assert per == want, (x["id"], per, want)
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(Q, f, ensure_ascii=False, indent=2)
    f.write("\n")
print(len(Q), "questions,", sum(x["marks"] for x in Q), "marks")
