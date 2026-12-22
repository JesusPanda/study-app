from common import *
A = dict(year=2023, session="Nov", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2023, session="Nov", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2023-Nov-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 2.5", difficulty="Easy", pdf_page=4,
 statement=r"Consider the functions $f(x)=x-3$ and $g(x)=x^2+k^2$, where $k$ is a real constant.",
 parts=[P("(a)", 2, r"Write down an expression for $(g\circ f)(x)$."), P("(b)", 3, r"Given that $(g\circ f)(2)=10$, find the possible values of $k$.")],
 steps=[step("(a)", r"Compose", ["(M1)","A1"], r"$(g\circ f)(x)=(x-3)^2+k^2$"),
        step("(b)", r"Substitute $x=2$", ["(M1)","(A1)","A1"], r"$1+k^2=10\Rightarrow k^2=9\Rightarrow k=\pm3$")],
 final=r"(a) $(x-3)^2+k^2$ &nbsp; (b) $k=\pm3$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=4, subtopic="SL 4.6", difficulty="Easy", pdf_page=5,
 statement=r"Events $A$ and $B$ are such that $\mathrm P(A)=0.65$, $\mathrm P(B)=0.75$ and $\mathrm P(A\cap B)=0.6$.",
 parts=[P("(a)", 2, r"Find $\mathrm P(A\cup B)$."), P("(b)", 2, r"Hence, or otherwise, find $\mathrm P(A'\cap B')$.")],
 steps=[step("(a)", r"Addition rule", ["(A1)","A1"], r"$0.65+0.75-0.6=0.8$"),
        step("(b)", r"$A'\cap B'=(A\cup B)'$", ["(M1)","A1"], r"$1-0.8=0.2$")],
 final=r"(a) $0.8$ &nbsp; (b) $0.2$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 1.2", difficulty="Medium", pdf_page=6,
 statement=r"The sum of the first $n$ terms of an arithmetic sequence is given by $S_n=pn^2-qn$, where $p$ and $q$ are positive constants. It is given that $S_4=40$ and $S_5=65$.",
 parts=[P("(a)", 5, r"Find the value of $p$ and the value of $q$."), P("(b)", 2, r"Find the value of $u_5$.")],
 steps=[step("(a)", r"Form equations", ["(M1)","(A1)"], r"$16p-4q=40\Rightarrow4p-q=10$; $25p-5q=65\Rightarrow5p-q=13$"),
        step("(a)", r"Solve", ["(M1)","A1","A1"], r"Subtracting: $p=3$, then $q=2$"),
        step("(b)", r"$u_5=S_5-S_4$", ["(M1)","A1"], r"$65-40=25$")],
 final=r"(a) $p=3$, $q=2$ &nbsp; (b) $25$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 3.2", difficulty="Medium", pdf_page=7, diagrams=[D+"7.png"], parts=[],
 statement=r"In triangle ABC, $\mathrm{AB}=\sqrt6$ cm, $\mathrm{AC}=10$ cm and $\cos\mathrm B\hat{\mathrm A}\mathrm C=\frac15$. Find the area of triangle ABC.",
 steps=[step("", r"Find $\sin\mathrm B\hat{\mathrm A}\mathrm C$", ["(M1)","(A1)","A1"], r"$\sin^2\hat{\mathrm A}=1-\frac1{25}=\frac{24}{25}\Rightarrow\sin\hat{\mathrm A}=\dfrac{\sqrt{24}}5$"),
        step("", r"Area formula", ["(M1)","(A1)","A1"], r"$\frac12\times\sqrt6\times10\times\dfrac{\sqrt{24}}5=\sqrt{144}=12\ \text{cm}^2$")],
 final=r"$12\ \text{cm}^2$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 1.9", difficulty="Medium", pdf_page=8, secondary=["SL 2.7"], parts=[],
 statement=r"The binomial expansion of $(1+kx)^n$ is given by $1+12x+28k^2x^2+\dots+k^nx^n$ where $n\in\mathbb{Z}^+$ and $k\in\mathbb{Q}$. Find the value of $n$ and the value of $k$.",
 steps=[step("", r"Compare coefficients", ["(M1)","(A1)","(A1)"], r"$nk=12$ and $\binom n2=\dfrac{n(n-1)}2=28$"),
        step("", r"Solve the quadratic", ["(M1)","A1"], r"$n^2-n-56=0\Rightarrow(n-8)(n+7)=0\Rightarrow n=8$"),
        step("", r"Find $k$", ["A1"], r"$k=\dfrac{12}8=\dfrac32$")],
 final=r"$n=8$, $k=\frac32$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="AHL 1.15", difficulty="Medium", pdf_page=9, parts=[],
 statement=r"Prove by mathematical induction that $5^{2n}-2^{3n}$ is divisible by $17$ for all $n\in\mathbb{Z}^+$.",
 steps=[step("", r"Base case", ["A1"], r"$n=1$: $25-8=17$, divisible by $17$."),
        step("", r"Assume true for $n=k$", ["M1"], r"$5^{2k}-2^{3k}=17s$ for some $s\in\mathbb{Z}$"),
        step("", r"Consider $n=k+1$", ["M1","A1"], r"$5^{2(k+1)}-2^{3(k+1)}=25\cdot5^{2k}-8\cdot2^{3k}$"),
        step("", r"Rearrange", ["A1","A1"], r"$=17\cdot5^{2k}+8\left(5^{2k}-2^{3k}\right)=17\cdot5^{2k}+8(17s)=17\left(5^{2k}+8s\right)$, which is divisible by $17$."),
        step("", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb{Z}^+$ by induction.")],
 final=r"Proof by induction.", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 1.12", difficulty="Medium", pdf_page=10, parts=[],
 statement=r"It is given that $z=5+qi$ satisfies the equation $z^2+iz=-p+25i$, where $p,q\in\mathbb{R}$. Find the value of $p$ and the value of $q$.",
 steps=[step("", r"Substitute", ["(M1)","A1"], r"$(5+qi)^2+i(5+qi)=25-q^2+10qi+5i-q$"),
        step("", r"Equate real and imaginary parts", ["(M1)"], r"Imaginary: $10q+5=25$. Real: $25-q^2-q=-p$."),
        step("", r"Solve", ["A1","A1"], r"$q=2$, $p=-(25-4-2)=-19$")],
 final=r"$p=-19$, $q=2$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=9, subtopic="AHL 5.16", difficulty="Hard", pdf_page=11, secondary=["SL 1.7"],
 parts=[P("(a)", 6, r"Find $\displaystyle\int x(\ln x)^2\,dx$."), P("(b)", 3, r"Hence, show that $\displaystyle\int_1^4x(\ln x)^2\,dx=32(\ln2)^2-16\ln2+\frac{15}4$.")],
 statement="",
 steps=[step("(a)", r"Parts with $u=(\ln x)^2$, $dv=x\,dx$", ["(M1)","(M1)","A1"], r"$\displaystyle\int x(\ln x)^2dx=\frac{x^2(\ln x)^2}2-\int x\ln x\,dx$"),
        step("(a)", r"Parts again with $u=\ln x$", ["(M1)","A1"], r"$\displaystyle\int x\ln x\,dx=\frac{x^2\ln x}2-\int\frac x2\,dx=\frac{x^2\ln x}2-\frac{x^2}4$"),
        step("(a)", r"Combine", ["A1"], r"$$\frac{x^2(\ln x)^2}2-\frac{x^2\ln x}2+\frac{x^2}4+c$$"),
        step("(b)", r"Substitute limits", ["(M1)"], r"$\left(8(\ln4)^2-8\ln4+4\right)-\left(0-0+\frac14\right)$"),
        step("(b)", r"Use $\ln4=2\ln2$", ["(M1)","A1","AG"], r"$=32(\ln2)^2-16\ln2+\frac{15}4$")],
 final=r"(a) $\frac{x^2(\ln x)^2}2-\frac{x^2\ln x}2+\frac{x^2}4+c$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 5.13", difficulty="Hard", pdf_page=12, secondary=["SL 2.5"],
 statement=r"Consider the function $f(x)=\dfrac{\sin^2(kx)}{x^2}$, where $x\ne0$ and $k\in\mathbb{R}^+$.",
 parts=[P("(a)", 2, r"Show that $f$ is an even function."), P("(b)", 6, r"Given that $\displaystyle\lim_{x\to0}f(x)=16$, find the value of $k$.")],
 steps=[step("(a)", r"Replace $x$ with $-x$", ["M1","A1","AG"], r"$f(-x)=\dfrac{\sin^2(-kx)}{(-x)^2}=\dfrac{(-\sin kx)^2}{x^2}=f(x)$, so $f$ is even."),
        step("(b)", r"$\frac00$ form: l'Hôpital", ["(M1)","M1","A1"], r"$\displaystyle\lim_{x\to0}\frac{2k\sin kx\cos kx}{2x}=\lim_{x\to0}\frac{k\sin2kx}{2x}$"),
        step("(b)", r"Apply again", ["M1","A1"], r"$\displaystyle\lim_{x\to0}\frac{2k^2\cos2kx}2=k^2$"),
        step("(b)", r"Solve", ["A1"], r"$k^2=16\Rightarrow k=4$ (as $k>0$)")],
 final=r"(b) $k=4$", ms_notes=r"Alternatively use $\sin kx\approx kx$ (Maclaurin) or $\lim\frac{\sin kx}x=k$ twice.")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 1.7", difficulty="Hard", pdf_page=13, diagrams=[D+"14.png"], secondary=["SL 2.7", "SL 2.10"],
 statement=r"The functions $f$ and $g$ are defined by $f(x)=\ln(2x-9)$, where $x>\frac92$, and $g(x)=2\ln x-\ln d$, where $x>0$, $d\in\mathbb{R}^+$.",
 parts=[P("(a)", 1, r"State the equation of the vertical asymptote to the graph of $y=g(x)$."),
        P("(b)", 9, r"The graphs of $y=f(x)$ and $y=g(x)$ intersect at two distinct points. (i) Show that, at the points of intersection, $x^2-2dx+9d=0$. (ii) Hence show that $d^2-9d>0$. (iii) Find the range of possible values of $d$."),
        P("(c)", 5, r"The graphs intersect at $x=p$ and $x=q$, where $p<q$. In the case where $d=10$, find the value of $q-p$. Express your answer in the form $a\sqrt b$, where $a,b\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Asymptote", ["A1"], r"$x=0$"),
        step("(b)(i)", r"Equate and use log laws", ["M1","(M1)","(M1)","A1","AG"], r"$\ln(2x-9)=\ln\dfrac{x^2}d\Rightarrow d(2x-9)=x^2\Rightarrow x^2-2dx+9d=0$"),
        step("(b)(ii)", r"Two distinct roots", ["(A1)","(M1)","A1","AG"], r"Discriminant $4d^2-36d>0\Rightarrow d^2-9d>0$"),
        step("(b)(iii)", r"Solve", ["(M1)","A1"], r"$d(d-9)>0$ gives $d<0$ or $d>9$; since $d>0$, $d>9$."),
        step("(c)", r"Quadratic with $d=10$", ["A1","(M1)","(A1)"], r"$x^2-20x+90=0\Rightarrow x=10\pm\sqrt{10}$"),
        step("(c)", r"Difference", ["(M1)","A1"], r"$q-p=2\sqrt{10}$")],
 final=r"(a) $x=0$ &nbsp; (b)(iii) $d>9$ &nbsp; (c) $2\sqrt{10}$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=21, subtopic="AHL 5.19", difficulty="Hard", pdf_page=15, secondary=["SL 5.7", "SL 5.8"],
 statement=r"Consider the function $f(x)=e^{\cos2x}$, where $-\frac\pi4\le x\le\frac{5\pi}4$.",
 parts=[P("(a)", 5, r"Find the coordinates of the points on the curve $y=f(x)$ where the gradient is zero."),
        P("(b)", 4, r"Using the second derivative at each point found in part (a), show that the curve $y=f(x)$ has two local maximum points and one local minimum point."),
        P("(c)", 3, r"Sketch the curve of $y=f(x)$ for $0\le x\le\pi$, taking into consideration the relative values of the second derivative found in part (b)."),
        P("(d)", 6, r"(i) Find the Maclaurin series for $\cos2x$, up to and including the term in $x^4$. (ii) Hence, find the Maclaurin series for $e^{\cos2x-1}$, up to and including the term in $x^4$. (iii) Hence, write down the Maclaurin series for $f(x)$, up to and including the term in $x^4$."),
        P("(e)", 3, r"Use the first two non-zero terms in the Maclaurin series for $f(x)$ to show that $\displaystyle\int_0^{1/10}e^{\cos2x}dx\approx\frac{149e}{1500}$.")],
 steps=[step("(a)", r"Chain rule", ["(M1)","A1"], r"$f'(x)=-2\sin2x\,e^{\cos2x}=0\Rightarrow\sin2x=0$"),
        step("(a)", r"Solutions in the domain", ["(M1)","A1","A1"], r"$x=0,\frac\pi2,\pi$: points $(0,e)$, $\left(\frac\pi2,\frac1e\right)$, $(\pi,e)$"),
        step("(b)", r"Second derivative", ["(M1)","A1"], r"$f''(x)=4\sin^22x\,e^{\cos2x}-4\cos2x\,e^{\cos2x}$"),
        step("(b)", r"Classify", ["R1","R1"], r"$f''(0)=f''(\pi)=-4e<0$: maxima. $f''\left(\frac\pi2\right)=\frac4e>0$: minimum."),
        step("(c)", r"Sketch", ["A1","A1","A1"], r"Maxima at $(0,e)$ and $(\pi,e)$ with sharply curved peaks (large $|f''|$), and a broad, flatter minimum at $\left(\frac\pi2,\frac1e\right)$ (small $f''$)."),
        step("(d)(i)", r"Substitute $2x$ into the cosine series", ["(M1)","A1"], r"$\cos2x=1-2x^2+\frac23x^4-\dots$"),
        step("(d)(ii)", r"Substitute $u=\cos2x-1$ into $e^u$", ["(M1)","A1","A1"], r"$e^u=1+u+\frac{u^2}2$ with $u=-2x^2+\frac23x^4$: $1-2x^2+\frac23x^4+2x^4=1-2x^2+\frac83x^4$"),
        step("(d)(iii)", r"Multiply by $e$", ["A1"], r"$f(x)=e\cdot e^{\cos2x-1}\approx e-2ex^2+\frac{8e}3x^4$"),
        step("(e)", r"Integrate", ["(M1)","A1","A1","AG"], r"$e\displaystyle\int_0^{1/10}(1-2x^2)dx=e\left[x-\frac{2x^3}3\right]_0^{1/10}=e\left(\frac1{10}-\frac2{3000}\right)=\frac{298e}{3000}=\frac{149e}{1500}$")],
 final=r"(a) $(0,e)$, $\left(\frac\pi2,\frac1e\right)$, $(\pi,e)$ &nbsp; (d)(iii) $e-2ex^2+\frac{8e}3x^4$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=17, subtopic="AHL 1.14", difficulty="Hard", pdf_page=16, secondary=["SL 1.9", "SL 2.7"],
 parts=[P("(a)", 4, r"Find the binomial expansion of $(\cos\theta+i\sin\theta)^5$. Give your answer in the form $a+bi$ where $a$ and $b$ are expressed in terms of $\sin\theta$ and $\cos\theta$."),
        P("(b)", 6, r"By using De Moivre's theorem and your answer to part (a), show that $\sin5\theta\equiv16\sin^5\theta-20\sin^3\theta+5\sin\theta$."),
        P("(c)", 7, r"(i) Hence, show that $\theta=\frac\pi5$ and $\theta=\frac{3\pi}5$ are solutions of the equation $16\sin^4\theta-20\sin^2\theta+5=0$. (ii) Hence, show that $\sin\frac\pi5\sin\frac{3\pi}5=\frac{\sqrt5}4$.")],
 statement="",
 steps=[step("(a)", r"Binomial expansion", ["(M1)","A1"], r"$\cos^5\theta+5i\cos^4\theta\sin\theta-10\cos^3\theta\sin^2\theta-10i\cos^2\theta\sin^3\theta+5\cos\theta\sin^4\theta+i\sin^5\theta$"),
        step("(a)", r"Collect", ["A1","A1"], r"$\left(\cos^5\theta-10\cos^3\theta\sin^2\theta+5\cos\theta\sin^4\theta\right)+i\left(5\cos^4\theta\sin\theta-10\cos^2\theta\sin^3\theta+\sin^5\theta\right)$"),
        step("(b)", r"De Moivre and imaginary parts", ["(A1)","(M1)","A1"], r"$(\cos\theta+i\sin\theta)^5=\cos5\theta+i\sin5\theta$, so $\sin5\theta=5\cos^4\theta\sin\theta-10\cos^2\theta\sin^3\theta+\sin^5\theta$"),
        step("(b)", r"Replace $\cos^2\theta=1-\sin^2\theta$", ["(M1)","A1","A1","AG"], r"$5(1-2\sin^2\theta+\sin^4\theta)\sin\theta-10\sin^3\theta(1-\sin^2\theta)+\sin^5\theta=16\sin^5\theta-20\sin^3\theta+5\sin\theta$"),
        step("(c)(i)", r"Factorise", ["M1","R1","R1","AG"], r"$\sin5\theta=\sin\theta(16\sin^4\theta-20\sin^2\theta+5)$. For $\theta=\frac\pi5,\frac{3\pi}5$: $\sin5\theta=0$ but $\sin\theta\ne0$, so the quartic factor is zero."),
        step("(c)(ii)", r"Quadratic in $\sin^2\theta$", ["(M1)","A1"], r"$\sin^2\theta=\dfrac{20\pm\sqrt{80}}{32}=\dfrac{5\pm\sqrt5}8$"),
        step("(c)(ii)", r"Product", ["M1","A1","AG"], r"$\sin^2\frac\pi5$ and $\sin^2\frac{3\pi}5$ are the two roots, with product $\frac{5}{16}$. As both sines are positive, $\sin\frac\pi5\sin\frac{3\pi}5=\sqrt{\frac5{16}}=\frac{\sqrt5}4$.")],
 final=r"(c)(ii) $\frac{\sqrt5}4$", ms_notes=r"In (c)(ii), $\frac\pi5$ and $\frac{3\pi}5$ give different values of $\sin^2\theta$ (namely $\frac{5-\sqrt5}8$ and $\frac{5+\sqrt5}8$).")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
