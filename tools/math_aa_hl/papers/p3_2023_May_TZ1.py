from common import *
B = dict(year=2023, session="May", paper="P3", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2023-May-P3-TZ1_p"

Q1 = problem(**B, qnum=1, marks=25, subtopic="AHL 1.15", difficulty="Hard", pdf_page=4, secondary=["AHL 5.15", "AHL 5.13", "SL 5.8"],
 statement=r"**In this question, you will be investigating the family of functions of the form $f(x)=x^n\mathrm e^{-x}$.**" "\n\n"
 r"Consider the family of functions $f_n(x)=x^n\mathrm e^{-x}$, where $x\ge0$ and $n\in\mathbb Z^+$. When $n=1$, the function is $f_1(x)=x\mathrm e^{-x}$, where $x\ge0$." "\n\n"
 r"You may assume that the total area, $A_n$, of the region between the graph $y=f_n(x)$ and the $x$-axis can be written as $A_n=\displaystyle\int_0^\infty f_n(x)\,\mathrm dx$ and is given by $\displaystyle\lim_{b\to\infty}\int_0^b f_n(x)\,\mathrm dx$." "\n\n"
 r"You are given that $A_2=2$ and $A_3=6$.",
 parts=[P("(a)", 4, r"Sketch the graph of $y=f_1(x)$, stating the coordinates of the local maximum point."),
        P("(b)", 6, r"Show that the area of the region bounded by the graph $y=f_1(x)$, the $x$-axis and the line $x=b$, where $b>0$, is given by $\dfrac{\mathrm e^b-b-1}{\mathrm e^b}$."),
        P("(c)(i)", 2, r"Use l'Hôpital's rule to find $\displaystyle\lim_{b\to\infty}\frac{\mathrm e^b-b-1}{\mathrm e^b}$. You may assume that the condition for applying l'Hôpital's rule has been met."),
        P("(c)(ii)", 1, r"Hence write down the value of $A_1$."),
        P("(d)(i)", 2, r"Use your graphic display calculator, and an appropriate value for the upper limit, to determine the value of $A_4$."),
        P("(d)(ii)", 1, r"Determine the value of $A_5$."),
        P("(e)", 1, r"Suggest an expression for $A_n$ in terms of $n$, where $n\in\mathbb Z^+$."),
        P("(f)", 8, r"Use mathematical induction to prove your conjecture from part (e). You may assume that, for any value of $m$, $\displaystyle\lim_{x\to\infty}x^m\mathrm e^{-x}=0$.")],
 steps=[
  step("(a)", r"Sketch", ["A1", "A1", "A1", "A1"], r"The graph starts at the origin, rises to a single local maximum at $\left(1,\dfrac1{\mathrm e}\right)\approx(1,0.368)$, then decreases towards the $x$-axis asymptotically, for $x\ge0$ only.", gdc=r"Graph $y=x\mathrm e^{-x}$ on $x\ge0$ and use the maximum tool."),
  step("(b)", r"Set up the integral", ["(A1)"], r"Area $=\displaystyle\int_0^bx\mathrm e^{-x}\,\mathrm dx$"),
  step("(b)", r"Integration by parts", ["A1", "A1", "A1"], r"$=\left[-x\mathrm e^{-x}\right]_0^b+\displaystyle\int_0^b\mathrm e^{-x}\,\mathrm dx=\left[-x\mathrm e^{-x}\right]_0^b-\left[\mathrm e^{-x}\right]_0^b$"),
  step("(b)", r"Substitute limits", ["M1", "A1"], r"$=-b\mathrm e^{-b}-\mathrm e^{-b}+1=\dfrac{\mathrm e^b-b-1}{\mathrm e^b}$"),
  step("(c)(i)", r"Apply l'Hôpital twice", ["A1", "A1"], r"$\displaystyle\lim_{b\to\infty}\frac{\mathrm e^b-b-1}{\mathrm e^b}=\lim_{b\to\infty}\frac{\mathrm e^b-1}{\mathrm e^b}=\lim_{b\to\infty}\frac{\mathrm e^b}{\mathrm e^b}=1$"),
  step("(c)(ii)", r"Total area", ["A1"], r"$A_1=1$"),
  step("(d)(i)", r"Numerical integral", ["(M1)", "A1"], r"$A_4=\displaystyle\int_0^{100}x^4\mathrm e^{-x}\,\mathrm dx=24$", gdc=r"Use a large upper limit such as $100$; the tail is negligible."),
  step("(d)(ii)", r"Numerical integral", ["A1"], r"$A_5=120$"),
  step("(e)", r"Conjecture", ["A1"], r"$1,2,6,24,120$: $A_n=n!$"),
  step("(f)", r"Base case", ["M1", "A1"], r"$n=1$: $A_1=1$ and $1!=1$, so the statement is true for $n=1$."),
  step("(f)", r"Inductive hypothesis", ["M1"], r"Assume true for $n=k$: $A_k=\displaystyle\int_0^\infty x^k\mathrm e^{-x}\,\mathrm dx=k!$"),
  step("(f)", r"Inductive step by parts", ["M1", "A1", "A1", "A1"], r"$A_{k+1}=\displaystyle\int_0^\infty x^{k+1}\mathrm e^{-x}\,\mathrm dx=\left[-x^{k+1}\mathrm e^{-x}\right]_0^\infty+(k+1)\int_0^\infty x^k\mathrm e^{-x}\,\mathrm dx$" "\n\n" r"$=0+(k+1)k!=(k+1)!$, using $\lim_{x\to\infty}x^{k+1}\mathrm e^{-x}=0$."),
  step("(f)", r"Conclusion", ["R1"], r"If true for $n=k$ then true for $n=k+1$. Since true for $n=1$, it is true for all $n\in\mathbb Z^+$ by mathematical induction."),
 ],
 final=r"(a) max $\left(1,\frac1{\mathrm e}\right)$; (c) $1$; $A_1=1$; (d) $A_4=24$, $A_5=120$; (e) $A_n=n!$", ms_notes=r"In (f), the final R1 is awarded only if at least four of the previous marks are gained.")

Q2 = problem(**B, qnum=2, marks=30, subtopic="SL 5.8", difficulty="Hard", pdf_page=5, secondary=["AHL 5.14", "AHL 1.15", "SL 2.9"], diagrams=[D + "6.png"],
 statement=r"**In this question, you will investigate the maximum product of positive real numbers with a given sum.**" "\n\n"
 r"Consider the two numbers $x_1,x_2\in\mathbb R^+$, such that $x_1+x_2=12$." "\n\n"
 r"Consider $M_n(S)$ to be the maximum product of $n$ positive real numbers with a sum of $S$, where $n\in\mathbb Z^+$ and $S\in\mathbb R^+$. For $n=2$, the maximum product can be expressed as $M_2(S)=\left(\dfrac S2\right)^2$." "\n\n"
 r"Consider $n$ positive real numbers, $x_1,x_2,\ldots,x_n$. The geometric mean is defined as $(x_1\times x_2\times\cdots\times x_n)^{\frac1n}$. It is given that the geometric mean is always less than or equal to the arithmetic mean, so $(x_1\times x_2\times\cdots\times x_n)^{\frac1n}\le\dfrac{x_1+x_2+\cdots+x_n}{n}$." "\n\n"
 r"For $n\in\mathbb Z^+$, let $P(S)$ denote the maximum value of $M_n(S)$ across all possible values of $n$." "\n\n"
 r"Consider the function $g$, defined by $\ln(g(x))=x\ln\left(\dfrac Sx\right)$, where $x\in\mathbb R^+$. A sketch of the graph of $y=g(x)$ is shown in the diagram. Point A is the maximum point on this graph.",
 parts=[P("(a)", 2, r"Find the product of $x_1$ and $x_2$ as a function, $f$, of $x_1$ only."),
        P("(b)(i)", 1, r"Find the value of $x_1$ for which the function is maximum."),
        P("(b)(ii)", 1, r"Hence show that the maximum product of $x_1$ and $x_2$ is $36$."),
        P("(c)", 1, r"Verify that $M_2(S)=\left(\dfrac S2\right)^2$ is true for $S=12$."),
        P("(d)(i)", 2, r"Show that the geometric mean and arithmetic mean are equal when $x_1=x_2=\cdots=x_n$."),
        P("(d)(ii)", 4, r"Use this result to prove that $M_n(S)=\left(\dfrac Sn\right)^n$."),
        P("(e)(i)", 1, r"Hence determine the value of $M_3(12)$."),
        P("(e)(ii)", 1, r"Determine the value of $M_4(12)$."),
        P("(e)(iii)", 1, r"Determine the value of $M_5(12)$."),
        P("(f)", 2, r"Write down the value of $P(12)$ and the value of $n$ at which it occurs."),
        P("(g)", 3, r"Determine the value of $P(20)$ and the value of $n$ at which it occurs."),
        P("(h)", 6, r"Find, in terms of $S$, the $x$-coordinate of point A."),
        P("(i)", 2, r"Verify that $g(x)=M_x(S)$, when $x\in\mathbb Z^+$."),
        P("(j)", 3, r"Use your answer to part (h) to find the largest possible product of positive numbers whose sum is $100$. Give your answer in the form $a\times10^k$, where $1\le a<10$ and $k\in\mathbb Z^+$.")],
 steps=[
  step("(a)", r"Eliminate $x_2$", ["(M1)", "A1"], r"$x_2=12-x_1\Rightarrow f(x_1)=x_1(12-x_1)$"),
  step("(b)(i)", r"Vertex", ["A1"], r"$f'(x_1)=12-2x_1=0\Rightarrow x_1=6$"),
  step("(b)(ii)", r"Maximum product", ["M1"], r"$f(6)=6\times6=36$"),
  step("(c)", r"Check the formula", ["A1"], r"$M_2(12)=\left(\dfrac{12}2\right)^2=36$, which is the maximum product found in (b)(ii)."),
  step("(d)(i)", r"All values equal", ["(M1)", "A1"], r"Let every $x_i=x$. Then $(x^n)^{\frac1n}=x$ and $\dfrac{nx}{n}=x$, so the two means are equal."),
  step("(d)(ii)", r"Apply the AM–GM inequality", ["(A1)", "M1", "M1", "R1"], r"With $x_1+\cdots+x_n=S$: $(x_1\cdots x_n)^{\frac1n}\le\dfrac Sn\Rightarrow x_1\cdots x_n\le\left(\dfrac Sn\right)^n$ (both sides positive)." "\n\n" r"Equality holds when all $x_i$ are equal (to $\frac Sn$), so the maximum product is attained: $M_n(S)=\left(\dfrac Sn\right)^n$."),
  step("(e)(i)", r"$n=3$", ["A1"], r"$M_3(12)=4^3=64$"),
  step("(e)(ii)", r"$n=4$", ["A1"], r"$M_4(12)=3^4=81$"),
  step("(e)(iii)", r"$n=5$", ["A1"], r"$M_5(12)=2.4^5=79.6262\ldots\approx79.6$"),
  step("(f)", r"Compare values", ["A1", "A1"], r"The values rise to $81$ at $n=4$ then fall, so $P(12)=81$ when $n=4$."),
  step("(g)", r"Table of $\left(\frac{20}n\right)^n$", ["(M1)", "A1", "A1"], r"$n=6$: $1372.4$; $n=7$: $1554.26$; $n=8$: $1525.9$. Maximum at $n=7$: $P(20)=\left(\dfrac{20}7\right)^7=1554.26\ldots\approx1550$.", gdc=r"Tabulate $y=(20/x)^x$ for integer $x$."),
  step("(h)", r"Differentiate implicitly", ["M1", "A1"], r"$\ln g(x)=x(\ln S-\ln x)\Rightarrow\dfrac{g'(x)}{g(x)}=\ln S-\ln x-x\cdot\dfrac1x=\ln\dfrac Sx-1$"),
  step("(h)", r"Stationary point", ["M1", "A1", "M1", "A1"], r"$g'(x)=g(x)\left(\ln\dfrac Sx-1\right)$ and $g(x)\ne0$, so $g'(x)=0\Rightarrow\ln\dfrac Sx=1\Rightarrow x=\dfrac S{\mathrm e}\;(\approx0.368S)$."),
  step("(i)", r"Exponentiate", ["M1", "A1"], r"$\ln g(x)=\ln\left(\dfrac Sx\right)^x\Rightarrow g(x)=\left(\dfrac Sx\right)^x=M_x(S)$ for $x\in\mathbb Z^+$."),
  step("(j)", r"Nearest integers to $\frac{100}{\mathrm e}$", ["M1", "R1", "A1"], r"$\dfrac{100}{\mathrm e}=36.8$. Compare $\left(\dfrac{100}{36}\right)^{36}=9.3996\ldots\times10^{15}$ and $\left(\dfrac{100}{37}\right)^{37}=9.47406\ldots\times10^{15}$." "\n\n" r"Largest product $\approx9.47\times10^{15}$."),
 ],
 final=r"(a) $x_1(12-x_1)$; (e) $64$, $81$, $79.6$; (f) $P(12)=81$, $n=4$; (g) $P(20)=1550$, $n=7$; (h) $x=\frac S{\mathrm e}$; (j) $9.47\times10^{15}$", ms_notes=r"In (f), $P(12)=82.6$ at $n=4.41$ earns A0A0: $n$ must be an integer.")

PROBLEMS = [Q1, Q2]
