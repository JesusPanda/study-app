from common import *
B = dict(year=2025, session="May", paper="P3", tz="TZ3", section="B", calculator=True)
D = "assets/pages/math-aa/2025-May-P3-TZ3_p"

Q1 = problem(**B, qnum=1, marks=27, subtopic="AHL 1.15", difficulty="Hard", pdf_page=3, secondary=["SL 2.5", "SL 1.8", "SL 1.3"],
 statement=r"**This question asks you to explore self-composite linear functions, of the form $f(x)=mx+c$, for varying values of $m$.**" "\n\n"
 r"A function composed with itself is called a self-composite function. For a function $f$, the function composition with itself is given by $(f\circ f)(x)=f(f(x))$. Let $f^n$ denote the $n$th composition of $f$ with itself, where $f^n(x)=(\underbrace{f\circ f\circ\cdots\circ f}_{n\text{ times}})(x)$. Hence, for example, $f^2(x)=(f\circ f)(x)$ and $f^3(x)=(f\circ f\circ f)(x)=f(f(f(x)))$." "\n\n"
 r"Consider the linear function $f(x)=mx+c$, where $x\in\mathbb R$ and $m,c\in\mathbb R$." "\n\n"
 r"In part (d), consider $f^n(x)=m^nx+c\left(\dfrac{1-m^n}{1-m}\right)$ where $-1<m<1$. In part (e), consider the same expression where $m=-1$.",
 parts=[P("(a)(i)", 3, r"Show that $f^2(x)=m^2x+c(1+m)$."),
        P("(a)(ii)", 2, r"Show that $f^3(x)=m^3x+c\left(1+m+m^2\right)$."),
        P("(b)(i)", 1, r"Write down an expression for $f^4(x)$."),
        P("(b)(ii)", 2, r"Suggest a similar expression for $f^n(x)$, $n\in\mathbb Z^+$."),
        P("(b)(iii)", 3, r"By using your expression from part (b)(ii), or otherwise, find an expression in terms of $n$ for $f^n(x)$ when $m=1$."),
        P("(c)", 8, r"For $m\ne1$, use mathematical induction to prove that $f^n(x)=m^nx+c\left(\dfrac{1-m^n}{1-m}\right)$ for $n\in\mathbb Z^+$."),
        P("(d)", 4, r"As $n\to\infty$, the family of graphs $y=f^n(x)$ approaches the graph of a straight line, $L$. Determine the equation of $L$, giving your answer in terms of $c$ and $m$."),
        P("(e)(i)", 2, r"For $m=-1$, show that $f^n(x)=-x+c$ when $n$ is odd."),
        P("(e)(ii)", 2, r"Find an expression for $f^n(x)$ when $n$ is even.")],
 steps=[
  step("(a)(i)", r"Compose", ["(M1)", "A1", "A1"], r"$f^2(x)=f(mx+c)=m(mx+c)+c=m^2x+cm+c=m^2x+c(1+m)$"),
  step("(a)(ii)", r"Compose again", ["(M1)", "A1"], r"$f^3(x)=f\left(f^2(x)\right)=m\left(m^2x+c(1+m)\right)+c=m^3x+c\left(1+m+m^2\right)$"),
  step("(b)(i)", r"Pattern", ["A1"], r"$f^4(x)=m^4x+c\left(1+m+m^2+m^3\right)$"),
  step("(b)(ii)", r"General term", ["A1", "A1"], r"$f^n(x)=m^nx+c\left(1+m+m^2+\cdots+m^{n-1}\right)$"),
  step("(b)(iii)", r"Set $m=1$", ["(M1)", "(A1)", "A1"], r"$f^n(x)=x+c(1+1+\cdots+1)=x+nc$"),
  step("(c)", r"Base case", ["A1", "R1"], r"$n=1$: $m^1x+c\left(\dfrac{1-m}{1-m}\right)=mx+c=f(x)$, so true for $n=1$."),
  step("(c)", r"Assume for $n=k$", ["M1"], r"Assume $f^k(x)=m^kx+c\left(\dfrac{1-m^k}{1-m}\right)$."),
  step("(c)", r"Inductive step", ["M1", "A1", "M1", "A1"], r"$f^{k+1}(x)=f\left(f^k(x)\right)=m^{k+1}x+cm\left(\dfrac{1-m^k}{1-m}\right)+c$" "\n\n" r"$=m^{k+1}x+c\left(\dfrac{m-m^{k+1}+1-m}{1-m}\right)=m^{k+1}x+c\left(\dfrac{1-m^{k+1}}{1-m}\right)$"),
  step("(c)", r"Conclusion", ["R1"], r"Since it is true for $n=1$, and true for $n=k+1$ whenever it is true for $n=k$, it is true for all $n\in\mathbb Z^+$ by mathematical induction."),
  step("(d)", r"Limit", ["M1", "A1", "A1", "A1"], r"For $-1<m<1$, $m^n\to0$ as $n\to\infty$, so $m^nx\to0$ and $c\left(\dfrac{1-m^n}{1-m}\right)\to\dfrac c{1-m}$." "\n\n" r"$L$: $y=\dfrac c{1-m}$"),
  step("(e)(i)", r"Odd $n$", ["M1", "A1"], r"$f^n(x)=(-1)^nx+c\left(\dfrac{1-(-1)^n}{2}\right)$. For odd $n$, $(-1)^n=-1$, so $f^n(x)=-x+c\cdot\dfrac22=-x+c$."),
  step("(e)(ii)", r"Even $n$", ["(M1)", "A1"], r"For even $n$, $(-1)^n=1$, so $f^n(x)=x+0=x$."),
 ],
 final=r"(b) $f^n(x)=m^nx+c(1+m+\cdots+m^{n-1})$; $x+nc$ when $m=1$; (d) $y=\frac c{1-m}$; (e) $f^n(x)=x$ for even $n$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=28, subtopic="SL 5.8", difficulty="Hard", pdf_page=5, secondary=["SL 5.7", "SL 2.7", "SL 1.1"], diagrams=[D + "5.png"],
 statement=r"**This question asks you to consider open-topped boxes formed by cutting square corners from an $a\times b$ sheet of cardboard and folding the sides. In particular, you are asked to investigate conditions for which the maximum volume of a box is an integer.**" "\n\n"
 r"A rectangular sheet of cardboard measures $a$ cm by $b$ cm where $a<b$. A square of side length $x$ cm is cut from each corner and the resulting sheet of cardboard is then folded to form an open-topped box with a rectangular base, as shown in the diagrams." "\n\n"
 r"The volume, $V\text{ cm}^3$, of a box is given by $V=x(a-2x)(b-2x)$ where $0\le x\le\dfrac a2$." "\n\n"
 r"In parts (d) and (e), the following three results are given: $x=\dfrac{(a+b)+\sqrt{a^2-ab+b^2}}6$ lies outside the interval $0\le x\le\dfrac a2$; $x=\dfrac{(a+b)-\sqrt{a^2-ab+b^2}}6$ lies inside the interval $0\le x\le\dfrac a2$; and $\sqrt{a^2-ab+b^2}>0$. Let $x_m=\dfrac{(a+b)-\sqrt{a^2-ab+b^2}}6$." "\n\n"
 r"In parts (f) to (h), consider a method for generating sets of positive integer values for $x_m$ and hence $V_m$. Consider the case where $a=2st-s^2$, $b=t^2-s^2$, and $s,t\in\mathbb Z^+$. It is given that $\sqrt{a^2-ab+b^2}=s^2-st+t^2$ (you are not required to show this result).",
 parts=[P("(a)(i)", 1, r"Write down the value of $V$ when $x=0$."),
        P("(a)(ii)", 1, r"Write down the value of $V$ when $x=\dfrac a2$."),
        P("(b)", 2, r"Show that $V=4x^3-2(a+b)x^2+abx$."),
        P("(c)", 6, r"Show that the only solutions of $\dfrac{\mathrm dV}{\mathrm dx}=0$ are $x=\dfrac{(a+b)\pm\sqrt{a^2-ab+b^2}}6$."),
        P("(d)", 5, r"Use $\dfrac{\mathrm d^2V}{\mathrm dx^2}$ to show that there is a local maximum of $V$ at $x=x_m$."),
        P("(e)", 1, r"Use your answers to parts (a) and (d) to explain why $x_m$ will give the maximum volume, $V_m$, of the box."),
        P("(f)", 2, r"Given that $a<b$, show that $t>2s$."),
        P("(g)", 3, r"By substituting for each of $a$, $b$ and $\sqrt{a^2-ab+b^2}$ in terms of $s$ and $t$, show that $x_m=\dfrac{s(t-s)}2$."),
        P("(h)(i)", 2, r"Given that $a,b\in\mathbb Z^+$, use $V_m=x_m(a-2x_m)(b-2x_m)$ to explain why $s$ being even implies that $V_m$ is an integer."),
        P("(h)(ii)", 1, r"State another condition on $s$ and a corresponding condition on $t$ that implies that both $x_m$ and $V_m$ are integers."),
        P("(h)(iii)", 4, r"Hence, or otherwise, find an integer value of $x_m$ and the corresponding integer value of $V_m$.")],
 steps=[
  step("(a)(i)", r"No height", ["A1"], r"$V=0$"),
  step("(a)(ii)", r"No width", ["A1"], r"$V=0$"),
  step("(b)", r"Expand", ["(M1)", "A1"], r"$V=x\left(4x^2-2ax-2bx+ab\right)=4x^3-2(a+b)x^2+abx$"),
  step("(c)", r"Differentiate", ["(M1)", "A1"], r"$\dfrac{\mathrm dV}{\mathrm dx}=12x^2-4(a+b)x+ab$"),
  step("(c)", r"Quadratic formula", ["(M1)", "(A1)", "(M1)", "A1"], r"$x=\dfrac{4(a+b)\pm\sqrt{16(a+b)^2-48ab}}{24}=\dfrac{4(a+b)\pm4\sqrt{a^2+2ab+b^2-3ab}}{24}=\dfrac{(a+b)\pm\sqrt{a^2-ab+b^2}}6$. Being a quadratic, $\dfrac{\mathrm dV}{\mathrm dx}=0$ has no other solutions."),
  step("(d)", r"Second derivative", ["(M1)", "A1", "R1"], r"$\dfrac{\mathrm d^2V}{\mathrm dx^2}=24x-4(a+b)$; a local maximum needs $\dfrac{\mathrm d^2V}{\mathrm dx^2}<0$."),
  step("(d)", r"Evaluate at $x_m$", ["M1", "A1"], r"$24\cdot\dfrac{(a+b)-\sqrt{a^2-ab+b^2}}6-4(a+b)=-4\sqrt{a^2-ab+b^2}<0$, so $x_m$ gives a local maximum."),
  step("(e)", r"Compare with endpoints", ["R1"], r"The maximum on $0\le x\le\frac a2$ occurs at an endpoint or at a turning point inside the interval. $V=0$ at both endpoints and $V(x_m)>0$, so the local maximum at $x_m$ is the global maximum."),
  step("(f)", r"Inequality", ["M1", "A1"], r"$2st-s^2<t^2-s^2\Rightarrow t^2>2st\Rightarrow t>2s$ (dividing by $t>0$)."),
  step("(g)", r"Substitute", ["M1", "A1", "A1"], r"$x_m=\dfrac{\left(2st-s^2\right)+\left(t^2-s^2\right)-\left(s^2-st+t^2\right)}6=\dfrac{3st-3s^2}6=\dfrac{s(t-s)}2$"),
  step("(h)(i)", r"Integer products", ["R1", "R1"], r"If $s$ is even then $x_m=\dfrac s2(t-s)$ is an integer, so $V_m=x_m(a-2x_m)(b-2x_m)$ is a product of integers (as $a,b\in\mathbb Z^+$), hence an integer."),
  step("(h)(ii)", r"Odd case", ["A1"], r"$s$ odd and $t$ odd: then $t-s$ is even, so $x_m$ and $V_m$ are integers."),
  step("(h)(iii)", r"Example", ["M1", "A1", "A1", "A1"], r"Take $s=1$, $t=3$ (both odd, $t>2s$): $a=5$, $b=8$, $x_m=\dfrac{1\cdot2}2=1$, $V_m=1\times3\times6=18$." "\n\n" r"(Other answers: $s=2,t=5$ gives $a=16$, $b=21$, $x_m=3$, $V_m=450$.)"),
 ],
 final=r"(a) $0$, $0$; (h) e.g. $s=1,t=3$: $x_m=1$, $V_m=18$", ms_notes=r"In (h)(iii), any valid $s,t$ with $t>2s$ and $s$ even or both odd is accepted.")

PROBLEMS = [Q1, Q2]
