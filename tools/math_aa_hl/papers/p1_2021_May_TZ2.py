from common import *
A = dict(year=2021, session="May", paper="P1", tz="TZ2", section="A", calculator=False)
B = dict(year=2021, session="May", paper="P1", tz="TZ2", section="B", calculator=False)
D = "assets/pages/math-aa/2021-May-P1-TZ2_p"

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 1.6", difficulty="Easy", pdf_page=4, parts=[],
 statement=r"Consider two consecutive positive integers, $n$ and $n+1$. Show that the difference of their squares is equal to the sum of the two integers.",
 steps=[step("", r"Subtract the squares", ["(M1)"], r"$(n+1)^2-n^2$"),
        step("", r"Expand", ["A1","A1"], r"$n^2+2n+1-n^2=2n+1$ *(or factorise: $(n+1-n)(n+1+n)=2n+1$)*"),
        step("", r"Compare with the sum", ["A1","AG"], r"$2n+1=n+(n+1)$, which is the sum of $n$ and $n+1$.")],
 final=r"$(n+1)^2-n^2=2n+1=n+(n+1)$", ms_notes=r"The final A1 is not awarded unless all previous working is correct.")

Q2 = problem(**A, qnum=2, marks=7, subtopic="SL 3.8", difficulty="Medium", pdf_page=5, secondary=["SL 3.6"], parts=[],
 statement=r"Solve the equation $2\cos^2x+5\sin x=4$, $0\le x\le2\pi$.",
 steps=[step("", r"Use $\cos^2x=1-\sin^2x$", ["M1","A1"], r"$2-2\sin^2x+5\sin x=4\Rightarrow2\sin^2x-5\sin x+2=0$"),
        step("", r"Factorise", ["M1","A1"], r"$(2\sin x-1)(\sin x-2)=0$"),
        step("", r"Reject $\sin x=2$", ["(A1)"], r"$\sin x=\frac12$"),
        step("", r"Solutions", ["A1","A1"], r"$$x=\frac\pi6,\ \frac{5\pi}6$$")],
 final=r"$x=\dfrac\pi6,\ \dfrac{5\pi}6$", ms_notes=r"The quadratic formula may be used instead of factorising.")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 1.9", difficulty="Easy", pdf_page=6, parts=[],
 statement=r"In the expansion of $(x+k)^7$, where $k\in\mathbb{R}$, the coefficient of the term in $x^5$ is $63$. Find the possible values of $k$.",
 steps=[step("", r"General term", ["(M1)","(A1)"], r"The $x^5$ term is $\binom72x^5k^2$."),
        step("", r"Evaluate the binomial coefficient", ["(A1)"], r"$\binom72=21$"),
        step("", r"Solve", ["A1","A1"], r"$21k^2=63\Rightarrow k^2=3\Rightarrow k=\pm\sqrt3$")],
 final=r"$k=\pm\sqrt3$", ms_notes=r"M1A1A1A1A0 for $k=\sqrt3$ only.")

Q4 = problem(**A, qnum=4, marks=9, subtopic="SL 5.4", difficulty="Medium", pdf_page=7, diagrams=[D+"7.png"], secondary=["SL 5.6", "SL 1.7"],
 statement=r"Consider the function $f$ defined by $f(x)=\ln(x^2-16)$ for $x>4$. The diagram shows part of the graph of $f$, which crosses the $x$-axis at point A, with coordinates $(a,0)$. The line $L$ is the tangent to the graph of $f$ at the point B.",
 parts=[P("(a)", 3, r"Find the exact value of $a$."), P("(b)", 6, r"Given that the gradient of $L$ is $\frac13$, find the $x$-coordinate of B.")],
 steps=[step("(a)", r"Set $f(x)=0$", ["(M1)","(A1)","A1"], r"$\ln(x^2-16)=0\Rightarrow x^2-16=1\Rightarrow x^2=17$, and $x>4$, so $a=\sqrt{17}$."),
        step("(b)", r"Differentiate", ["(M1)","A1"], r"$$f'(x)=\frac{2x}{x^2-16}$$"),
        step("(b)", r"Set the gradient to $\frac13$", ["M1","A1"], r"$\dfrac{2x}{x^2-16}=\dfrac13\Rightarrow x^2-16=6x\Rightarrow x^2-6x-16=0$"),
        step("(b)", r"Solve and reject", ["(M1)","A1"], r"$(x-8)(x+2)=0$; since $x>4$, $x=8$.")],
 final=r"(a) $\sqrt{17}$ &nbsp; (b) $x=8$", ms_notes=r"A0 for the final mark if additional solutions such as $x=-2$ are included.")

Q5 = problem(**A, qnum=5, marks=4, subtopic="AHL 3.16", difficulty="Medium", pdf_page=8, secondary=["AHL 3.13"], parts=[],
 statement=r"Given any two non-zero vectors, $\boldsymbol a$ and $\boldsymbol b$, show that $|\boldsymbol a\times\boldsymbol b|^2=|\boldsymbol a|^2|\boldsymbol b|^2-(\boldsymbol a\cdot\boldsymbol b)^2$.",
 steps=[step("", r"Use $|\boldsymbol a\times\boldsymbol b|=|\boldsymbol a||\boldsymbol b|\sin\theta$", ["(M1)","A1"], r"$|\boldsymbol a\times\boldsymbol b|^2=|\boldsymbol a|^2|\boldsymbol b|^2\sin^2\theta$"),
        step("", r"Pythagorean identity", ["M1"], r"$=|\boldsymbol a|^2|\boldsymbol b|^2(1-\cos^2\theta)$"),
        step("", r"Use $\boldsymbol a\cdot\boldsymbol b=|\boldsymbol a||\boldsymbol b|\cos\theta$", ["A1","AG"], r"$=|\boldsymbol a|^2|\boldsymbol b|^2-\big(|\boldsymbol a||\boldsymbol b|\cos\theta\big)^2=|\boldsymbol a|^2|\boldsymbol b|^2-(\boldsymbol a\cdot\boldsymbol b)^2$")],
 final=r"Shown.", ms_notes=r"Cartesian-component proofs earn full marks only if fully developed.")

Q6 = problem(**A, qnum=6, marks=7, subtopic="SL 3.2", difficulty="Medium", pdf_page=9, diagrams=[D+"9.png"], parts=[],
 statement=r"The diagram shows triangle ABC, with $\mathrm{AB}=10$, $\mathrm{BC}=x$ and $\mathrm{AC}=2x$. Given that $\cos\hat{\mathrm C}=\frac34$, find the area of the triangle. Give your answer in the form $\dfrac{p\sqrt q}2$ where $p,q\in\mathbb{Z}^+$.",
 steps=[step("", r"Cosine rule", ["(M1)","A1"], r"$100=x^2+4x^2-2(x)(2x)\cdot\frac34=2x^2$"),
        step("", r"Solve", ["A1"], r"$x^2=50$, $x=5\sqrt2$"),
        step("", r"Find $\sin\hat{\mathrm C}$", ["(M1)","(A1)"], r"$\sin^2\hat{\mathrm C}=1-\frac9{16}\Rightarrow\sin\hat{\mathrm C}=\dfrac{\sqrt7}4$"),
        step("", r"Area formula", ["(M1)","A1"], r"$$A=\tfrac12(x)(2x)\sin\hat{\mathrm C}=\tfrac12\cdot2\cdot50\cdot\frac{\sqrt7}4=\frac{25\sqrt7}2$$")],
 final=r"$\dfrac{25\sqrt7}2$", ms_notes=r"The marks for $\sin\hat{\mathrm C}$ are independent of those for $x$.")

Q7 = problem(**A, qnum=7, marks=5, subtopic="SL 2.7", difficulty="Hard", pdf_page=10, secondary=["AHL 2.12"], parts=[],
 statement=r"The cubic equation $x^3-kx^2+3k=0$ where $k>0$ has roots $\alpha$, $\beta$ and $\alpha+\beta$. Given that $\alpha\beta=-\dfrac{k^2}4$, find the value of $k$.",
 steps=[step("", r"Sum of roots", ["(A1)"], r"$\alpha+\beta+(\alpha+\beta)=k\Rightarrow\alpha+\beta=\frac k2$"),
        step("", r"Product of roots", ["(A1)"], r"$\alpha\beta(\alpha+\beta)=-3k$"),
        step("", r"Substitute", ["M1"], r"$-\dfrac{k^2}4\cdot\dfrac k2=-3k\Rightarrow-\dfrac{k^3}8=-3k$"),
        step("", r"Solve with $k>0$", ["(M1)","A1"], r"$k^2=24\Rightarrow k=2\sqrt6$")],
 final=r"$k=2\sqrt6$", ms_notes=r"A0 for $k=\pm2\sqrt6$.")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 3.14", difficulty="Hard", pdf_page=11, secondary=["AHL 3.10"],
 statement=r"The lines $l_1$ and $l_2$ have vector equations, where $\lambda,\mu\in\mathbb{R}$: $$l_1:\boldsymbol r_1=\begin{pmatrix}3\\2\\-1\end{pmatrix}+\lambda\begin{pmatrix}2\\-2\\2\end{pmatrix},\qquad l_2:\boldsymbol r_2=\begin{pmatrix}2\\0\\4\end{pmatrix}+\mu\begin{pmatrix}1\\-1\\1\end{pmatrix}$$",
 parts=[P("(a)", 3, r"Show that $l_1$ and $l_2$ do not intersect."), P("(b)", 5, r"Find the minimum distance between $l_1$ and $l_2$.")],
 steps=[step("(a)", r"Equate components", ["M1"], r"$3+2\lambda=2+\mu$ (1), $2-2\lambda=-\mu$ (2), $-1+2\lambda=4+\mu$ (3)"),
        step("(a)", r"Solve two equations", ["M1","R1","AG"], r"(1)$+$(2): $5=2$, a contradiction, so there is no solution and the lines do not intersect."),
        step("(b)", r"Lines are parallel; take $\mathrm A(3,2,-1)$ on $l_1$, $\mathrm B(2,0,4)$ on $l_2$", ["(M1)"], r"$\overrightarrow{\mathrm{AB}}=\begin{pmatrix}-1\\-2\\5\end{pmatrix}$, direction $\boldsymbol v=\begin{pmatrix}1\\-1\\1\end{pmatrix}$"),
        step("(b)", r"Distance $=\dfrac{|\boldsymbol v\times\overrightarrow{\mathrm{AB}}|}{|\boldsymbol v|}$", ["M1","(A1)","A1"], r"$\boldsymbol v\times\overrightarrow{\mathrm{AB}}=\begin{pmatrix}-3\\-6\\-3\end{pmatrix}$, with magnitude $\sqrt{54}$"),
        step("(b)", r"Result", ["A1"], r"$$d=\frac{\sqrt{54}}{\sqrt3}=\sqrt{18}=3\sqrt2$$")],
 final=r"(b) $3\sqrt2$", ms_notes=r"Alternative: minimise $|\overrightarrow{\mathrm{AB}}|^2=3\mu^2+12\mu+30$ at $\mu=-2$, or set $\overrightarrow{\mathrm{AB}}\cdot\boldsymbol v=0$.")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 5.16", difficulty="Hard", pdf_page=12, secondary=["AHL 2.14"], parts=[],
 statement=r"By using the substitution $u=\sin x$, find $\displaystyle\int\frac{\sin x\cos x}{\sin^2x-\sin x-2}\,dx$.",
 steps=[step("", r"Substitute", ["A1","A1"], r"$du=\cos x\,dx$, giving $\displaystyle\int\frac u{u^2-u-2}\,du$"),
        step("", r"Partial fractions", ["M1","(M1)","A1"], r"$\dfrac u{(u+1)(u-2)}=\dfrac A{u+1}+\dfrac B{u-2}$ with $u=A(u-2)+B(u+1)$, so $A=\frac13$, $B=\frac23$."),
        step("", r"Integrate", ["A1"], r"$\tfrac13\ln|u+1|+\tfrac23\ln|u-2|$"),
        step("", r"Back-substitute", ["A1"], r"$$\frac13\ln|\sin x+1|+\frac23\ln|\sin x-2|+C$$")],
 final=r"$\dfrac13\ln|\sin x+1|+\dfrac23\ln|\sin x-2|+C$", ms_notes=r"Condone missing $+C$ or moduli in the intermediate step, but not in the final answer.")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 5.11", difficulty="Medium", pdf_page=13, diagrams=[D+"13.png", D+"14.png"], secondary=["SL 3.1"],
 statement=r"Consider the function $f$ defined by $f(x)=6+6\cos x$, for $0\le x\le4\pi$. The graph of $f$ touches the $x$-axis at points A and B. The shaded region is enclosed by the graph of $y=f(x)$ and the $x$-axis, between A and B.",
 parts=[P("(a)", 3, r"Find the $x$-coordinates of A and B."), P("(b)", 5, r"Show that the area of the shaded region is $12\pi$."),
        P("(c)", 3, r"A right cone has a total surface area of $12\pi$, equal to the shaded area. The cone has base radius $2$, height $h$ and slant height $l$. Find the value of $l$."),
        P("(d)", 4, r"Hence, find the volume of the cone.")],
 steps=[step("(a)", r"Solve $f(x)=0$", ["(M1)","A1","A1"], r"$\cos x=-1\Rightarrow x=\pi,\ 3\pi$"),
        step("(b)", r"Integrate", ["(M1)","A1","A1"], r"$$\int_\pi^{3\pi}(6+6\cos x)\,dx=\Big[6x+6\sin x\Big]_\pi^{3\pi}$$"),
        step("(b)", r"Substitute limits", ["(M1)","A1","AG"], r"$(18\pi+0)-(6\pi+0)=12\pi$"),
        step("(c)", r"Total surface area $\pi r^2+\pi rl$", ["(M1)","(A1)","A1"], r"$4\pi+2\pi l=12\pi\Rightarrow l=4$"),
        step("(d)", r"Height", ["(M1)","(A1)"], r"$h=\sqrt{4^2-2^2}=\sqrt{12}=2\sqrt3$"),
        step("(d)", r"Volume", ["M1","A1"], r"$$V=\tfrac13\pi(2)^2(2\sqrt3)=\frac{8\sqrt3\pi}3$$")],
 final=r"(a) $\pi$, $3\pi$ &nbsp; (c) $l=4$ &nbsp; (d) $\dfrac{8\sqrt3\pi}3$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="AHL 5.18", difficulty="Hard", pdf_page=15, secondary=["SL 5.9"],
 statement=r"The acceleration, $a\ \text{m s}^{-2}$, of a particle moving in a horizontal line at time $t$ seconds, $t\ge0$, is given by $a=-(1+v)$ where $v\ \text{m s}^{-1}$ is the particle's velocity and $v>-1$. At $t=0$, the particle is at a fixed origin O and has initial velocity $v_0\ \text{m s}^{-1}$.",
 parts=[P("(a)", 6, r"By solving an appropriate differential equation, show that the particle's velocity at time $t$ is given by $v(t)=(1+v_0)e^{-t}-1$."),
        P("(b)", 7, r"Initially at O, the particle moves in the positive direction until it reaches its maximum displacement from O, then returns to O. Let $s$ metres be the displacement from O and $s_{\max}$ its maximum. (i) Show that the time $T$ taken to reach $s_{\max}$ satisfies $e^T=1+v_0$. (ii) By solving an appropriate differential equation and using (b)(i), find an expression for $s_{\max}$ in terms of $v_0$."),
        P("(c)", 2, r"Let $v(T-k)=(1+v_0)e^{-(T-k)}-1$ be the particle's velocity $k$ seconds before it reaches $s_{\max}$. By using (b)(i), show that $v(T-k)=e^k-1$."),
        P("(d)", 2, r"Similarly, let $v(T+k)$ be the velocity $k$ seconds after it reaches $s_{\max}$. Deduce a similar expression for $v(T+k)$ in terms of $k$."),
        P("(e)", 3, r"Hence, show that $v(T-k)+v(T+k)\ge0$.")],
 steps=[step("(a)", r"Separate variables", ["(A1)","M1"], r"$\dfrac{dv}{dt}=-(1+v)\Rightarrow\displaystyle\int1\,dt=-\int\frac1{1+v}\,dv$"),
        step("(a)", r"Integrate", ["A1"], r"$t=-\ln(1+v)+C$"),
        step("(a)", r"Initial condition", ["M1","A1"], r"$C=\ln(1+v_0)$, so $t=\ln\dfrac{1+v_0}{1+v}\Rightarrow e^t=\dfrac{1+v_0}{1+v}$"),
        step("(a)", r"Rearrange", ["A1","AG"], r"$1+v=(1+v_0)e^{-t}\Rightarrow v(t)=(1+v_0)e^{-t}-1$"),
        step("(b)(i)", r"At $s_{\max}$, $v=0$", ["M1","A1","AG"], r"$(1+v_0)e^{-T}-1=0\Rightarrow e^{-T}=\dfrac1{1+v_0}\Rightarrow e^T=1+v_0$"),
        step("(b)(ii)", r"Integrate velocity", ["(M1)","A1"], r"$s=\displaystyle\int\big((1+v_0)e^{-t}-1\big)dt=-(1+v_0)e^{-t}-t+D$"),
        step("(b)(ii)", r"$s(0)=0$", ["A1"], r"$D=1+v_0$"),
        step("(b)(ii)", r"Substitute $t=T$, $e^{-T}=\frac1{1+v_0}$, $T=\ln(1+v_0)$", ["M1","A1"], r"$$s_{\max}=-1-\ln(1+v_0)+1+v_0=v_0-\ln(1+v_0)$$"),
        step("(c)", r"Use $e^{-T}=\frac1{1+v_0}$", ["M1","A1","AG"], r"$v(T-k)=(1+v_0)e^{-T}e^k-1=e^k-1$"),
        step("(d)", r"Same method", ["(A1)","A1"], r"$v(T+k)=(1+v_0)e^{-T}e^{-k}-1=e^{-k}-1$"),
        step("(e)", r"Add", ["A1"], r"$v(T-k)+v(T+k)=e^k+e^{-k}-2$"),
        step("(e)", r"Write as a square", ["M1","A1","AG"], r"$$=\left(e^{\frac k2}-e^{-\frac k2}\right)^2\ge0$$")],
 final=r"(b)(ii) $s_{\max}=v_0-\ln(1+v_0)$ &nbsp; (d) $v(T+k)=e^{-k}-1$", ms_notes=r"In (e), alternatively show $e^k+e^{-k}$ has minimum value $2$ at $k=0$.")

Q12 = problem(**B, qnum=12, marks=19, subtopic="AHL 1.15", difficulty="Hard", pdf_page=16, diagrams=[D+"16.png"], secondary=["AHL 3.9", "SL 2.11"],
 statement=r"The diagram shows the graph of $y=\arctan(2x+1)+\dfrac\pi4$ for $x\in\mathbb{R}$, with asymptotes at $y=-\dfrac\pi4$ and $y=\dfrac{3\pi}4$.",
 parts=[P("(a)", 3, r"Describe a sequence of transformations that transforms the graph of $y=\arctan x$ to the graph of $y=\arctan(2x+1)+\dfrac\pi4$ for $x\in\mathbb{R}$."),
        P("(b)", 4, r"Show that $\arctan p+\arctan q\equiv\arctan\left(\dfrac{p+q}{1-pq}\right)$ where $p,q>0$ and $pq<1$."),
        P("(c)", 3, r"Verify that $\arctan(2x+1)=\arctan\left(\dfrac x{x+1}\right)+\dfrac\pi4$ for $x\in\mathbb{R}$, $x>0$."),
        P("(d)", 9, r"Using mathematical induction and the result from part (b), prove that $\displaystyle\sum_{r=1}^n\arctan\left(\frac1{2r^2}\right)=\arctan\left(\frac n{n+1}\right)$ for $n\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Horizontal transformations", ["A2"], r"Horizontal stretch with scale factor $\frac12$, followed by a horizontal translation $\frac12$ unit to the left *(or: translate $1$ unit left, then stretch horizontally by factor $\frac12$)*."),
        step("(a)", r"Vertical translation", ["A1"], r"Vertical translation up by $\frac\pi4$, i.e. translation through $\begin{pmatrix}0\\\frac\pi4\end{pmatrix}$."),
        step("(b)", r"Let $\alpha=\arctan p$, $\beta=\arctan q$", ["M1","(A1)"], r"$p=\tan\alpha$, $q=\tan\beta$"),
        step("(b)", r"Compound angle formula", ["A1","A1","AG"], r"$\tan(\alpha+\beta)=\dfrac{p+q}{1-pq}\Rightarrow\alpha+\beta=\arctan\left(\dfrac{p+q}{1-pq}\right)$ (valid since $p,q>0$, $pq<1$ keep $\alpha+\beta$ in $\left(0,\frac\pi2\right)$)."),
        step("(c)", r"Write $\frac\pi4=\arctan1$ and apply (b)", ["A1","A1"], r"$\arctan\dfrac x{x+1}+\arctan1=\arctan\left(\dfrac{\frac x{x+1}+1}{1-\frac x{x+1}}\right)$"),
        step("(c)", r"Simplify", ["A1","AG"], r"$=\arctan\left(\dfrac{\frac{2x+1}{x+1}}{\frac1{x+1}}\right)=\arctan(2x+1)$"),
        step("(d)", r"Base case $n=1$", ["R1"], r"LHS $=\arctan\frac12=$ RHS, so $P(1)$ is true."),
        step("(d)", r"Assume $P(k)$", ["M1"], r"Assume $\displaystyle\sum_{r=1}^k\arctan\frac1{2r^2}=\arctan\frac k{k+1}$ for some $k\in\mathbb{Z}^+$."),
        step("(d)", r"Consider $P(k+1)$", ["(M1)","A1"], r"$\displaystyle\sum_{r=1}^{k+1}\arctan\frac1{2r^2}=\arctan\frac k{k+1}+\arctan\frac1{2(k+1)^2}$"),
        step("(d)", r"Apply (b)", ["M1"], r"$=\arctan\left(\dfrac{\frac k{k+1}+\frac1{2(k+1)^2}}{1-\frac k{k+1}\cdot\frac1{2(k+1)^2}}\right)$"),
        step("(d)", r"Simplify", ["A1","A1","A1"], r"Multiplying through by $2(k+1)^3$: $=\arctan\left(\dfrac{(k+1)(2k^2+2k+1)}{2k^3+6k^2+5k+2}\right)=\arctan\left(\dfrac{(k+1)(2k^2+2k+1)}{(k+2)(2k^2+2k+1)}\right)=\arctan\dfrac{k+1}{k+2}$"),
        step("(d)", r"Conclude", ["R1"], r"$P(1)$ is true, and $P(k)$ true implies $P(k+1)$ true, so $P(n)$ is true for all $n\in\mathbb{Z}^+$ by induction.")],
 final=r"(d) proven by induction", ms_notes=r"In (d), the final R1 needs at least four previous marks and must mention the truth of $P(k)$.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
