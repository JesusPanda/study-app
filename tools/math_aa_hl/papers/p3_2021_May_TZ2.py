from common import *
PDF = "/home/user/pdfsrc/2021-May-P3-TZ2.pdf"
B = "assets/pages/math-aa/2021-May-P3-TZ2"
crop(PDF, 5, (130, 330, 540, 585), B + "_p4.png")
crop(PDF, 6, (130, 150, 540, 400), B + "_p5.png")
crop(PDF, 7, (130, 150, 540, 400), B + "_p6.png")

Q1 = problem(2021, "May", "P3", "TZ2", 1, 31, "SL 5.8",
 [P("(a)", 3, r"Consider $f_1(x)=x(2-x)$. Sketch the graph of $y=f_1(x)$, stating the values of any axes intercepts and the coordinates of any local maximum or minimum points."),
  P("(b)", 6, r"Consider $f_n(x)=x^n(2-x)^n$, where $n\in\mathbb{Z}^+$, $n>1$. Use your graphic display calculator to explore the graph of $y=f_n(x)$ for the odd values $n=3$ and $n=5$ and the even values $n=2$ and $n=4$. Hence copy and complete the table: for each of $n=3,5$ and $n=2,4$ give the number of local maximum points, local minimum points and points of inflexion with zero gradient."),
  P("(c)", 5, r"Now consider $f_n(x)=x^n(a-x)^n$ where $a\in\mathbb{R}^+$ and $n\in\mathbb{Z}^+$, $n>1$. Show that $f_n'(x)=nx^{n-1}(a-2x)(a-x)^{n-1}$."),
  P("(d)", 2, r"State the three solutions to the equation $f_n'(x)=0$."),
  P("(e)", 3, r"Show that the point $\left(\dfrac a2,\ f_n\!\left(\dfrac a2\right)\right)$ on the graph of $y=f_n(x)$ is always above the horizontal axis."),
  P("(f)", 2, r"Hence, or otherwise, show that $f_n'\!\left(\dfrac a4\right)>0$, for $n\in\mathbb{Z}^+$."),
  P("(g)(i)", 3, r"By using the result from part (f) and considering the sign of $f_n'(-1)$, show that the point $(0,0)$ on the graph of $y=f_n(x)$ is a local minimum point for even values of $n$, where $n>1$ and $a\in\mathbb{R}^+$."),
  P("(g)(ii)", 2, r"Show that $(0,0)$ is a point of inflexion with zero gradient for odd values of $n$, where $n>1$ and $a\in\mathbb{R}^+$."),
  P("(h)", 5, r"Consider the graph of $y=x^n(a-x)^n-k$, where $n\in\mathbb{Z}^+$, $a\in\mathbb{R}^+$ and $k\in\mathbb{R}$. State the conditions on $n$ and $k$ such that the equation $x^n(a-x)^n=k$ has four solutions for $x$.")],
 [step("(a)", r"Sketch $y=x(2-x)$", ["A1","A1","A1"], r"An inverted parabola extending below the $x$-axis, with $x$-intercepts at $x=0$ and $x=2$ and local maximum at $(1,1)$."),
  step("(b)", r"Explore $n=3,5$ and $n=2,4$ on the GDC", ["A1","A1","A1","A1","A1","A1"], "| | Local maxima | Local minima | Inflexion points with zero gradient |\n|---|:-:|:-:|:-:|\n| $n=3$ and $n=5$ | 1 | 0 | 2 |\n| $n=2$ and $n=4$ | 1 | 2 | 0 |", r"Plot $y=x^n(2-x)^n$ for each $n$ and count the turning points and flat inflexions."),
  step("(c)", "Product rule", ["(M1)","A1","A1"], r"With $u=x^n$ and $v=(a-x)^n$: $$f_n'(x)=nx^{n-1}(a-x)^n-nx^n(a-x)^{n-1}$$"),
  step("(c)", "Factorise", ["(M1)","A1","AG"], r"$$f_n'(x)=nx^{n-1}(a-x)^{n-1}\big((a-x)-x\big)=nx^{n-1}(a-2x)(a-x)^{n-1}$$ *(Method 2: write $f_n=(ax-x^2)^n$ and use the chain rule to get $n(a-2x)(ax-x^2)^{n-1}$, which is the same.)*"),
  step("(d)", "Solve $f_n'(x)=0$", ["A2"], r"$$x=0,\qquad x=\frac a2,\qquad x=a$$"),
  step("(e)", "Evaluate $f_n\\left(\\frac a2\\right)$", ["(M1)","A1","R1","AG"], r"$$f_n\!\left(\frac a2\right)=\left(\frac a2\right)^n\left(a-\frac a2\right)^n=\left(\frac a2\right)^{2n}$$ Since $a>0$ and $2n$ is even, this is positive, so the point lies above the horizontal axis."),
  step("(f)", r"Sign of $f_n'\left(\frac a4\right)$", ["A1","R1","AG"], r"$$f_n'\!\left(\frac a4\right)=n\left(\frac a4\right)^{n-1}\left(\frac a2\right)\left(\frac{3a}4\right)^{n-1}>0$$ because $a>0$ and $n\ge1$, so every factor is positive."),
  step("(g)(i)", r"Even $n$: sign change at $0$", ["R1","A1","A1","AG"], r"$f_n'(-1)=n(-1)^{n-1}(a+2)(a+1)^{n-1}$. For even $n$, $n-1$ is odd, so $(-1)^{n-1}<0$ and $f_n'(-1)<0$. Also $f_n'(0)=0$ and $f_n'\!\left(\frac a4\right)>0$. The gradient changes from negative to positive through $x=0$, so $(0,0)$ is a **local minimum**."),
  step("(g)(ii)", r"Odd $n$: no sign change at $0$", ["R1","A1","AG"], r"For odd $n$, $n-1$ is even so $(-1)^{n-1}>0$ and $f_n'(-1)>0$. With $f_n'(0)=0$ and $f_n'\!\left(\frac a4\right)>0$ the gradient is positive on both sides, so $(0,0)$ is a **point of inflexion with zero gradient**."),
  step("(h)", r"Parity of $n$", ["(M1)","A1"], r"Four solutions require a graph with two local minima (touching the axis at $0$ and $a$) and a local maximum between them, so $n$ must be **even**."),
  step("(h)", r"Range of $k$", ["A1","A1","A1"], r"The horizontal line $y=k$ must lie above the minima and below the local maximum $f_n\!\left(\frac a2\right)=\left(\frac a2\right)^{2n}$: $$0<k<\left(\frac a2\right)^{2n}$$ (strict inequalities)")],
 r"**This question asks you to explore the behaviour and some key features of the function $f_n(x)=x^n(a-x)^n$, where $a\in\mathbb{R}^+$ and $n\in\mathbb{Z}^+$.**" "\n\n" r"In parts (a) and (b), **only** consider the case where $a=2$.",
 final=r"(d) $x=0,\ \frac a2,\ a$ &nbsp; (h) $n$ even and $0<k<\left(\frac a2\right)^{2n}$",
 ms_notes="In (b), if the table is unlabelled, assume the order of the paper's table. In (g), the third A1 can come from a labelled gradient sign diagram or a specific case such as $n=2$.",
 secondary=["SL 5.7", "SL 2.4"], pdf_page=3)

Q2 = problem(2021, "May", "P3", "TZ2", 2, 24, "AHL 1.14",
 [P("(a)(i)", 2, r"Show that $(\omega-1)(\omega^2+\omega+1)=\omega^3-1$."),
  P("(a)(ii)", 2, r"Hence, deduce that $\omega^2+\omega+1=0$."),
  P("(b)", 3, r"$\mathrm{P_0P_1}$ is the length of $[\mathrm{P_0P_1}]$ and $\mathrm{P_0P_2}$ is the length of $[\mathrm{P_0P_2}]$. Show that $\mathrm{P_0P_1}\times\mathrm{P_0P_2}=3$."),
  P("(c)", 2, r"Consider $n=4$, where the roots of $z^4=1$ are $1,\omega,\omega^2,\omega^3$. By factorizing $z^4-1$, or otherwise, deduce that $\omega^3+\omega^2+\omega+1=0$."),
  P("(d)", 4, r"Show that $\mathrm{P_0P_1}\times\mathrm{P_0P_2}\times\mathrm{P_0P_3}=4$."),
  P("(e)", 1, r"It can be shown that for $n=5$, $\mathrm{P_0P_1}\times\mathrm{P_0P_2}\times\mathrm{P_0P_3}\times\mathrm{P_0P_4}=5$. For the general case, suggest a value for $\mathrm{P_0P_1}\times\mathrm{P_0P_2}\times\dots\times\mathrm{P_0P_{n-1}}$."),
  P("(f)(i)", 2, r"$\mathrm{P_0P_1}$ can be expressed as $|1-\omega|$. Write down expressions for $\mathrm{P_0P_2}$ and $\mathrm{P_0P_3}$ in terms of $\omega$."),
  P("(f)(ii)", 1, r"Hence, write down an expression for $\mathrm{P_0P_{n-1}}$ in terms of $n$ and $\omega$."),
  P("(g)(i)", 3, r"Consider $z^n-1=(z-1)(z^{n-1}+z^{n-2}+\dots+z+1)$ where $z\in\mathbb{C}$. Express $z^{n-1}+z^{n-2}+\dots+z+1$ as a product of linear factors over the set $\mathbb{C}$."),
  P("(g)(ii)", 4, r"Hence, using the part (g)(i) and part (f) results, or otherwise, prove your suggested result to part (e).")],
 [step("(a)(i)", "Expand", ["(M1)","A1","AG"], r"$$(\omega-1)(\omega^2+\omega+1)=\omega^3+\omega^2+\omega-\omega^2-\omega-1=\omega^3-1$$"),
  step("(a)(ii)", "Use $\\omega^3=1$", ["R1","R1","AG"], r"Since $\omega$ is a root of $z^3=1$, $\omega^3-1=0$. Also $\omega\ne1$, so $\omega-1\ne0$ and therefore $$\omega^2+\omega+1=0$$"),
  step("(b)", "Find the two lengths", ["(M1)","A1","A1"], r"Using $\omega=e^{2\pi i/3}$: $\mathrm{P_0P_1}=|1-\omega|=\sqrt3$ and $\mathrm{P_0P_2}=|1-\omega^2|=\sqrt3$ (e.g. from the isosceles triangle $\mathrm{OP_0P_1}$ with $\mathrm{P_0P_1}=2\sin\frac\pi3$)."),
  step("(b)", "Multiply", ["AG"], r"$$\mathrm{P_0P_1}\times\mathrm{P_0P_2}=\sqrt3\times\sqrt3=3$$ *(Alternative: $|1-\omega||1-\omega^2|=|1-(\omega+\omega^2)+\omega^3|=|1-(-1)+1|=3$, using part (a).)*"),
  step("(c)", "Factorise $z^4-1$", ["A1","R1","AG"], r"$z^4-1=(z-1)(z^3+z^2+z+1)$. Since $\omega^4-1=0$ and $\omega\ne1$: $$\omega^3+\omega^2+\omega+1=0$$"),
  step("(d)", r"Find $\mathrm{P_0P_2}$ and the other two lengths", ["A1","(M1)","A1","A1"], r"$\omega=i$, so $\mathrm{P_0P_2}=|1-(-1)|=2$, $\mathrm{P_0P_1}=|1-i|=\sqrt2$ and $\mathrm{P_0P_3}=|1+i|=\sqrt2$."),
  step("(d)", "Multiply", ["AG"], r"$$\mathrm{P_0P_1}\times\mathrm{P_0P_2}\times\mathrm{P_0P_3}=\sqrt2\times2\times\sqrt2=4$$"),
  step("(e)", "Pattern", ["A1"], r"$$\mathrm{P_0P_1}\times\mathrm{P_0P_2}\times\dots\times\mathrm{P_0P_{n-1}}=n$$"),
  step("(f)(i)", "Distances to $\\mathrm{P_2}$ and $\\mathrm{P_3}$", ["A1","A1"], r"$$\mathrm{P_0P_2}=|1-\omega^2|,\qquad\mathrm{P_0P_3}=|1-\omega^3|$$"),
  step("(f)(ii)", "General term", ["A1"], r"$$\mathrm{P_0P_{n-1}}=|1-\omega^{n-1}|$$"),
  step("(g)(i)", "Factorise using the roots", ["(M1)","(A1)","A1"], r"The roots of $z^{n-1}+\dots+z+1=0$ are $\omega,\omega^2,\dots,\omega^{n-1}$ (all $n$th roots of unity except $1$), so $$z^{n-1}+z^{n-2}+\dots+z+1=(z-\omega)(z-\omega^2)\cdots(z-\omega^{n-1})$$"),
  step("(g)(ii)", "Substitute $z=1$", ["M1","(A1)"], r"$$(1-\omega)(1-\omega^2)\cdots(1-\omega^{n-1})=1^{n-1}+1^{n-2}+\dots+1+1=n$$"),
  step("(g)(ii)", "Take the modulus", ["M1","A1","AG"], r"$$|1-\omega|\,|1-\omega^2|\cdots|1-\omega^{n-1}|=n\ \Rightarrow\ \mathrm{P_0P_1}\times\mathrm{P_0P_2}\times\dots\times\mathrm{P_0P_{n-1}}=n$$")],
 r"**This question asks you to investigate and prove a geometric property involving the roots of the equation $z^n=1$ where $z\in\mathbb{C}$ for integers $n$, where $n\ge2$.**" "\n\n" r"The roots of $z^n=1$ are $1,\omega,\omega^2,\dots,\omega^{n-1}$, where $\omega=e^{\frac{2\pi i}{n}}$. Each root can be represented by a point $\mathrm{P_0,P_1,P_2,\dots,P_{n-1}}$ respectively on an Argand diagram. They lie on a circle of radius $1$ with centre $\mathrm O(0,0)$." "\n\n" r"For $n=3$ the points $\mathrm{P_0,P_1,P_2}$ are shown, with line segments $[\mathrm{P_0P_1}]$ and $[\mathrm{P_0P_2}]$. For $n=4$ the points $\mathrm{P_0,P_1,P_2,P_3}$ are shown with line segments $[\mathrm{P_0P_1}],[\mathrm{P_0P_2}],[\mathrm{P_0P_3}]$.",
 final=r"(e) the product equals $n$ &nbsp; (g)(i) $(z-\omega)(z-\omega^2)\cdots(z-\omega^{n-1})$ &nbsp; (g)(ii) proves $\prod\mathrm{P_0P_k}=n$",
 ms_notes="Award at most A1M1A1A0 in (d) if the lengths are not labelled; full marks if shown on a clearly labelled diagram.",
 secondary=["AHL 1.13", "AHL 1.12"], diagrams=[B + "_p4.png", B + "_p5.png", B + "_p6.png"], pdf_page=5)

PROBLEMS = [Q1, Q2]
