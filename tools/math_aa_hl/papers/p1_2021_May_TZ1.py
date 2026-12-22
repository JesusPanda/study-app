from common import *
A = dict(year=2021, session="May", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2021, session="May", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2021-May-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 2.11", difficulty="Easy", pdf_page=3, diagrams=[D+"3.png"], secondary=["SL 2.5"],
 statement=r"The graph of $y=f(x)$ for $-4\le x\le6$ is shown in the diagram (a horizontal line segment $y=4$ for $-4\le x\le0$, then a concave-down curve with maximum point $(2,6)$ ending at $(6,-2)$).",
 parts=[P("(a)", 2, r"Write down the value of (i) $f(2)$; (ii) $(f\circ f)(2)$."),
        P("(b)", 3, r"Let $g(x)=\dfrac12f(x)+1$ for $-4\le x\le6$. On the axes above, sketch the graph of $g$.")],
 steps=[step("(a)", r"Read from the graph", ["A1","A1"], r"(i) $f(2)=6$ &nbsp; (ii) $(f\circ f)(2)=f(6)=-2$"),
        step("(b)", r"Vertical stretch by $\frac12$ then translation up $1$", ["M1"], r"Each $y$-value is halved then increased by $1$."),
        step("(b)", r"Key points", ["A1","A1"], r"Horizontal segment at $y=3$ for $-4\le x\le0$; concave-down parabola-shaped curve from $(0,3)$ with maximum at $(2,4)$ ending at $(6,0)$.")],
 final=r"(a) $6$, $-2$ &nbsp; (b) segment at $y=3$, maximum $(2,4)$, end points $(0,3)$ and $(6,0)$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 1.8", difficulty="Easy", pdf_page=4,
 statement=r"Consider an arithmetic sequence where $u_8=S_8=8$. Find the value of the first term, $u_1$, and the value of the common difference, $d$.",
 parts=[],
 steps=[step("", r"Use $S_8=8$", ["(A1)","A1"], r"$S_8=4(u_1+u_8)=4(u_1+8)=8\Rightarrow u_1=-6$"),
        step("", r"Use $u_8=u_1+7d=8$", ["(A1)","(M1)","A1"], r"$-6+7d=8\Rightarrow d=2$ *(Method 2: solve $u_1+7d=8$ and $4(2u_1+7d)=8$ simultaneously.)*")],
 final=r"$u_1=-6$, $d=2$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 4.3", difficulty="Medium", pdf_page=5, diagrams=[D+"5.png"],
 statement=r"A research student weighed lizard eggs in grams. The box and whisker diagram shows a summary of the results (minimum $10$, median $40$, maximum $75$), where $L$ and $U$ are the lower and upper quartiles respectively. The interquartile range is $20$ grams and there are no outliers in the results.",
 parts=[P("(a)", 3, r"Find the minimum possible value of $U$."), P("(b)", 2, r"Hence, find the minimum possible value of $L$.")],
 steps=[step("(a)", r"No outliers: the maximum is not above $Q_3+1.5\times\mathrm{IQR}$", ["(M1)","A1"], r"$75\le U+1.5(20)=U+30\Rightarrow U\ge45$"),
        step("(a)", r"Minimum", ["A1"], r"minimum $U=45$"),
        step("(b)", r"Use $\mathrm{IQR}=U-L=20$", ["(M1)","A1"], r"$L=U-20\ge25$, so minimum $L=25$")],
 final=r"(a) $45$ &nbsp; (b) $25$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 5.6", difficulty="Medium", pdf_page=6, secondary=["SL 5.4", "SL 2.5"],
 statement=r"Consider the functions $f(x)=-(x-h)^2+2k$ and $g(x)=e^{x-2}+k$ where $h,k\in\mathbb{R}$.",
 parts=[P("(a)", 1, r"Find $f'(x)$."),
        P("(b)", 3, r"The graphs of $f$ and $g$ have a common tangent at $x=3$. Show that $h=\dfrac{e+6}{2}$."),
        P("(c)", 3, r"Hence, show that $k=e+\dfrac{e^2}4$.")],
 steps=[step("(a)", r"Differentiate", ["A1"], r"$f'(x)=-2(x-h)$"),
        step("(b)", r"Equal gradients at $x=3$", ["A1","(M1)"], r"$g'(x)=e^{x-2}$, so $g'(3)=e$. A common tangent requires $f'(3)=g'(3)$: $-2(3-h)=e$."),
        step("(b)", r"Solve for $h$", ["A1"], r"$2h-6=e\Rightarrow h=\dfrac{e+6}2$"),
        step("(c)", r"Equal values at $x=3$", ["(M1)"], r"$f(3)=g(3)$: $-(3-h)^2+2k=e+k$"),
        step("(c)", r"Substitute $h$", ["A1","A1"], r"$3-h=\dfrac{6-e-6}{2}=-\dfrac e2$, so $-\dfrac{e^2}4+2k=e+k\Rightarrow$ $$k=e+\frac{e^2}4$$")],
 final=r"(a) $-2(x-h)$ &nbsp; (b), (c) shown", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=8, subtopic="SL 3.8", difficulty="Medium", pdf_page=7, secondary=["SL 3.6"],
 parts=[P("(a)", 2, r"Show that $\sin2x+\cos2x-1=2\sin x(\cos x-\sin x)$."),
        P("(b)", 6, r"Hence or otherwise, solve $\sin2x+\cos2x-1+\cos x-\sin x=0$ for $0<x<2\pi$.")],
 statement="",
 steps=[step("(a)", r"Double angle formulae", ["M1","A1","AG"], r"$\sin2x+\cos2x-1=2\sin x\cos x+(1-2\sin^2x)-1=2\sin x\cos x-2\sin^2x=2\sin x(\cos x-\sin x)$"),
        step("(b)", r"Factorise using (a)", ["M1","A1"], r"$2\sin x(\cos x-\sin x)+(\cos x-\sin x)=(\cos x-\sin x)(2\sin x+1)=0$"),
        step("(b)", r"Solve each factor", ["(M1)","(A1)"], r"$\cos x=\sin x\Rightarrow\tan x=1$, giving reference angle $\frac\pi4$; or $\sin x=-\frac12$ with reference angle $\frac\pi6$."),
        step("(b)", r"List the solutions in $0<x<2\pi$", ["A2"], r"$$x=\frac\pi4,\ \frac{5\pi}4,\ \frac{7\pi}6,\ \frac{11\pi}6$$")],
 final=r"(b) $x=\dfrac\pi4,\ \dfrac{5\pi}4,\ \dfrac{7\pi}6,\ \dfrac{11\pi}6$", ms_notes=r"A1A0 for the final marks if extra values are given or if answers are in degrees.")

Q6 = problem(**A, qnum=6, marks=4, subtopic="SL 3.6", difficulty="Medium", pdf_page=8, secondary=["SL 3.5"],
 statement=r"It is given that $\operatorname{cosec}\theta=\dfrac32$, where $\dfrac\pi2<\theta<\dfrac{3\pi}2$. Find the exact value of $\cot\theta$.",
 parts=[],
 steps=[step("", r"Use $1+\cot^2\theta=\operatorname{cosec}^2\theta$", ["M1","(A1)"], r"$\cot^2\theta=\dfrac94-1=\dfrac54\Rightarrow\cot\theta=\pm\dfrac{\sqrt5}2$"),
        step("", r"Choose the sign", ["R1"], r"$\operatorname{cosec}\theta>0$ puts $\theta$ in the second quadrant, where $\cot\theta<0$."),
        step("", r"Result", ["A1"], r"$$\cot\theta=-\frac{\sqrt5}2$$")],
 final=r"$-\dfrac{\sqrt5}2$", ms_notes=r"A right-angled triangle (opposite $2$, hypotenuse $3$, adjacent $\sqrt5$) or $\sin^2\theta+\cos^2\theta=1$ also earn the method marks.")

Q7 = problem(**A, qnum=7, marks=8, subtopic="AHL 1.14", difficulty="Hard", pdf_page=9, secondary=["AHL 1.12"],
 statement=r"Consider the quartic equation $z^4+4z^3+8z^2+80z+400=0$, $z\in\mathbb{C}$. Two of the roots of this equation are $a+bi$ and $b+ai$, where $a,b\in\mathbb{Z}$. Find the possible values of $a$.",
 parts=[],
 steps=[step("", r"Conjugate roots (real coefficients)", ["A1"], r"The other two roots are $a-bi$ and $b-ai$."),
        step("", r"Sum and product of the four roots", ["A1","M1"], r"Sum $=-4$ and product $=400$."),
        step("", r"Sum equation", ["A1"], r"$2a+2b=-4\Rightarrow a+b=-2$"),
        step("", r"Product equation", ["A1"], r"$(a^2+b^2)^2=400\Rightarrow a^2+b^2=20$"),
        step("", r"Solve simultaneously", ["(M1)","A1","A1"], r"$a^2+(-2-a)^2=20\Rightarrow a^2+2a-8=0\Rightarrow a=2$ or $a=-4$ (with $b=-4$ or $2$ respectively).")],
 final=r"$a=2$ or $a=-4$", ms_notes=r"Method 2: expand $(z^2-2az+a^2+b^2)(z^2-2bz+a^2+b^2)$ and equate coefficients of $z^3$ and the constant.")

Q8 = problem(**A, qnum=8, marks=5, subtopic="AHL 5.13", difficulty="Medium", pdf_page=10,
 statement=r"Use l'Hôpital's rule to find $\displaystyle\lim_{x\to0}\left(\frac{\arctan2x}{\tan3x}\right)$.",
 parts=[],
 steps=[step("", r"Differentiate numerator and denominator ($\frac00$ form)", ["M1","A1","A1"], r"$$\lim_{x\to0}\frac{\dfrac2{1+4x^2}}{3\sec^23x}$$"),
        step("", r"Substitute $x=0$", ["(M1)","A1"], r"$$\frac{2}{3}$$")],
 final=r"$\dfrac23$", ms_notes=r"Maximum M1A1A0M1A1 if the limit notation is omitted.")

Q9 = problem(**A, qnum=9, marks=8, subtopic="SL 1.9", difficulty="Medium", pdf_page=11, secondary=["AHL 1.10"],
 statement=r"A farmer has six sheep pens, arranged in a grid with three rows and two columns. Five sheep called Amber, Brownie, Curly, Daisy and Eden are to be placed in the pens. Amber and Brownie are known to fight. Find the number of ways of placing the sheep in the pens in each of the following cases:",
 parts=[P("(a)", 4, r"Each pen is large enough to contain five sheep. Amber and Brownie must not be placed in the same pen."),
        P("(b)", 4, r"Each pen may only contain one sheep. Amber and Brownie must not be placed in pens which share a boundary.")],
 steps=[step("(a)", r"Choose pens", ["(M1)","(A1)","(A1)"], r"Amber has $6$ choices, Brownie has $5$ (a different pen), and each of Curly, Daisy, Eden has $6$ choices."),
        step("(a)", r"Total", ["A1"], r"$6\cdot5\cdot6^3=5\cdot6^4=6480$ *(Method 2: $6^5-6^4=6480$.)*"),
        step("(b)", r"Count by subtraction", ["(A1)","(A1)","(M1)"], r"All arrangements: $6!=720$. Adjacent pen pairs in a $3\times2$ grid: $3$ horizontal $+\,4$ vertical $=7$, each ordered $2$ ways for A and B, with $4!$ ways for the others: $2\cdot7\cdot4!=336$ (hmm: here the five sheep occupy five of six pens)."),
        step("(b)", r"Result", ["A1"], r"$720-336=384$")],
 final=r"(a) $6480$ &nbsp; (b) $384$", ms_notes=r"Markscheme uses the total $6!=720$ with the five sheep and one empty pen counted as a sixth object.")
Q9["steps"][2]["contentLatex"] = r"Treat the empty pen as a sixth object, so the total number of arrangements is $6!=720$. The number of adjacent pen pairs in the $3\times2$ grid is $3+4=7$; Amber and Brownie can occupy such a pair in $2$ orders, and the remaining four objects fill the other four pens in $4!$ ways: $2\cdot7\cdot4!=336$."

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 4.7", difficulty="Medium", pdf_page=12, secondary=["SL 4.8", "SL 4.6"],
 statement=r"A biased four-sided die, A, is rolled. Let $X$ be the score obtained. The distribution of $X$ is: $\mathrm P(X=1)=\mathrm P(X=2)=\mathrm P(X=3)=p$ and $\mathrm P(X=4)=\frac12p$.",
 parts=[P("(a)", 2, r"Find the value of $p$."), P("(b)", 2, r"Hence, find the value of $\mathrm E(X)$."),
        P("(c)", 3, r"A second biased four-sided die, B, is rolled. Let $Y$ be the score, with $\mathrm P(Y=1)=\mathrm P(Y=2)=\mathrm P(Y=3)=q$ and $\mathrm P(Y=4)=r$. (i) State the range of possible values of $r$. (ii) Hence, find the range of possible values of $q$."),
        P("(d)", 3, r"Hence, find the range of possible values for $\mathrm E(Y)$."),
        P("(e)", 6, r"Agnes and Barbara play a game using these dice. Agnes rolls die A once and Barbara rolls die B once. The probability that Agnes' score is less than Barbara's score is $\frac12$. Find the value of $\mathrm E(Y)$.")],
 steps=[step("(a)", r"Probabilities sum to $1$", ["(M1)","A1"], r"$3p+\frac12p=1\Rightarrow p=\frac27$"),
        step("(b)", r"$\mathrm E(X)=\sum xP(X=x)$", ["(M1)","A1"], r"$p(1+2+3+2)=8p=\dfrac{16}7$"),
        step("(c)", r"Range of $r$ and $q$", ["A1","(M1)","A1"], r"(i) $0\le r\le1$. (ii) $3q+r=1\Rightarrow r=1-3q$, and $0\le1-3q\le1$ gives $0\le q\le\dfrac13$."),
        step("(d)", r"$\mathrm E(Y)=6q+4r$", ["(A1)","A1","A1"], r"$\mathrm E(Y)=6q+4(1-3q)=4-6q$, which decreases from $4$ (at $q=0$) to $2$ (at $q=\frac13$): $$2\le\mathrm E(Y)\le4$$"),
        step("(e)", r"Outcomes with $X<Y$: $(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)$", ["(M1)","(A1)"], r"$\mathrm P(X<Y)=p[(2q+r)+(q+r)+r]=\tfrac27(3q+3r)=\tfrac67(q+r)=\tfrac12$"),
        step("(e)", r"Solve", ["M1","A1","A1"], r"$q+r=\frac7{12}$ and $r=1-3q$, so $1-2q=\frac7{12}\Rightarrow q=\dfrac5{24}$, $r=\dfrac38$."),
        step("(e)", r"Expected value", ["A1"], r"$\mathrm E(Y)=4-6\cdot\dfrac5{24}=\dfrac{11}4$")],
 final=r"(a) $\frac27$ &nbsp; (b) $\frac{16}7$ &nbsp; (c) $0\le r\le1$, $0\le q\le\frac13$ &nbsp; (d) $2\le\mathrm E(Y)\le4$ &nbsp; (e) $\frac{11}4$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 3.12", difficulty="Hard", pdf_page=13, secondary=["AHL 3.13"],
 statement=r"Consider the line $L_1$ defined by the Cartesian equation $\dfrac{x+1}2=y=3-z$.",
 parts=[P("(a)", 4, r"(i) Show that the point $(-1,0,3)$ lies on $L_1$. (ii) Find a vector equation of $L_1$."),
        P("(b)", 8, r"Consider a second line $L_2$ defined by $\boldsymbol r=\begin{pmatrix}0\\1\\2\end{pmatrix}+t\begin{pmatrix}a\\1\\-1\end{pmatrix}$, where $t\in\mathbb{R}$ and $a\in\mathbb{R}$. Find the possible values of $a$ when the acute angle between $L_1$ and $L_2$ is $45^\circ$."),
        P("(c)", 7, r"It is given that the lines $L_1$ and $L_2$ have a unique point of intersection, A, when $a\ne k$. Find the value of $k$, and find the coordinates of the point A in terms of $a$.")],
 steps=[step("(a)(i)", r"Substitute", ["A1","AG"], r"$\frac{-1+1}2=0$ and $3-3=0$, so $y=0$ matches: the point lies on $L_1$."),
        step("(a)(ii)", r"Direction vector", ["(M1)","(A1)"], r"Let $y=\lambda$: $x=2\lambda-1$, $z=3-\lambda$, direction $\begin{pmatrix}2\\1\\-1\end{pmatrix}$."),
        step("(a)(ii)", r"Equation", ["A1"], r"$$\boldsymbol r=\begin{pmatrix}-1\\0\\3\end{pmatrix}+\lambda\begin{pmatrix}2\\1\\-1\end{pmatrix}$$"),
        step("(b)", r"Scalar product with directions $\begin{pmatrix}2\\1\\-1\end{pmatrix}$ and $\begin{pmatrix}a\\1\\-1\end{pmatrix}$", ["(M1)","(A1)","(A1)"], r"$2a+2=\sqrt6\sqrt{a^2+2}\cos45^\circ=\sqrt3\sqrt{a^2+2}$ (taking $\cos45^\circ=\frac1{\sqrt2}$)."),
        step("(b)", r"Square both sides", ["A1","A1","A1"], r"$4a^2+8a+4=3a^2+6\Rightarrow a^2+8a-2=0$"),
        step("(b)", r"Quadratic formula", ["M1","A1"], r"$$a=\frac{-8\pm\sqrt{72}}{2}=-4\pm3\sqrt2$$"),
        step("(c)", r"Parallel direction vectors give no unique intersection", ["A1"], r"$\begin{pmatrix}2\\1\\-1\end{pmatrix}\parallel\begin{pmatrix}a\\1\\-1\end{pmatrix}$ exactly when $a=2$, so $k=2$."),
        step("(c)", r"Equate $L_1$ and $L_2$", ["(M1)","A1","(M1)"], r"$2\lambda-1=ta$, $\lambda=1+t$, $3-\lambda=2-t$. The last two give $\lambda=t+1$ (consistent); substituting: $2+2t-1=ta\Rightarrow1=t(a-2)$."),
        step("(c)", r"Parameters", ["A1"], r"$t=\dfrac1{a-2}$, $\lambda=\dfrac{a-1}{a-2}$"),
        step("(c)", r"Point of intersection", ["A2"], r"$$\mathrm A=\left(\frac a{a-2},\ \frac{a-1}{a-2},\ \frac{2a-5}{a-2}\right)$$")],
 final=r"(b) $a=-4\pm3\sqrt2$ &nbsp; (c) $k=2$, $\mathrm A=\left(\frac a{a-2},\frac{a-1}{a-2},\frac{2a-5}{a-2}\right)$", ms_notes=r"In (c), A1 for any two correct coordinates; the $k=2$ mark is independent of the later marks.")

Q12 = problem(**B, qnum=12, marks=20, subtopic="AHL 1.15", difficulty="Hard", pdf_page=13, secondary=["AHL 5.19", "AHL 5.9"],
 statement=r"Let $f(x)=\sqrt{1+x}$ for $x>-1$.",
 parts=[P("(a)", 3, r"Show that $f''(x)=-\dfrac1{4\sqrt{(1+x)^3}}$."),
        P("(b)", 9, r"Use mathematical induction to prove that $f^{(n)}(x)=\left(-\dfrac14\right)^{n-1}\dfrac{(2n-3)!}{(n-2)!}(1+x)^{\frac12-n}$ for $n\in\mathbb{Z}$, $n\ge2$."),
        P("(c)", 8, r"Let $g(x)=e^{mx}$, $m\in\mathbb{Q}$, and consider $h(x)=f(x)\times g(x)$ for $x>-1$. It is given that the $x^2$ term in the Maclaurin series for $h(x)$ has a coefficient of $\frac74$. Find the possible values of $m$.")],
 steps=[step("(a)", r"Chain rule twice", ["M1","A1","A1","AG"], r"$f'(x)=\frac12(1+x)^{-\frac12}$, so $f''(x)=-\frac14(1+x)^{-\frac32}=-\dfrac1{4\sqrt{(1+x)^3}}$."),
        step("(b)", r"Base case $n=2$", ["R1"], r"$\left(-\frac14\right)^1\frac{1!}{0!}(1+x)^{-\frac32}=-\frac14(1+x)^{-\frac32}$, which agrees with (a)."),
        step("(b)", r"Assume true for $n=k$", ["M1"], r"$f^{(k)}(x)=\left(-\frac14\right)^{k-1}\frac{(2k-3)!}{(k-2)!}(1+x)^{\frac12-k}$"),
        step("(b)", r"Differentiate", ["M1","A1"], r"$f^{(k+1)}(x)=\left(-\frac14\right)^{k-1}\frac{(2k-3)!}{(k-2)!}\left(\frac12-k\right)(1+x)^{-\frac12-k}$"),
        step("(b)", r"Rewrite $\frac12-k=-\frac{2k-1}2$", ["A1","A1","A1"], r"$=\left(-\frac14\right)^{k-1}\left(-\frac12\right)\frac{(2k-1)(2k-3)!}{(k-2)!}(1+x)^{-\frac12-k}$. Now $(2k-1)(2k-3)!=\dfrac{(2k-1)!}{2k-2}$ and $(k-2)!\,(2k-2)=2(k-1)!$, so $=\left(-\frac14\right)^{k-1}\left(-\frac14\right)\frac{(2k-1)!}{(k-1)!}(1+x)^{-\frac12-k}$."),
        step("(b)", r"Conclude", ["A1","R1"], r"$=\left(-\frac14\right)^{k}\dfrac{(2(k+1)-3)!}{((k+1)-2)!}(1+x)^{\frac12-(k+1)}$, which is the formula for $n=k+1$. True for $n=2$, and true for $n=k\Rightarrow$ true for $n=k+1$, so true for all $n\ge2$ by induction."),
        step("(c)", r"Derivatives of $h=f\,g$ at $0$", ["(M1)","A1","A1"], r"$h'=f'g+fg'$, $h''=f''g+2f'g'+fg''$. At $x=0$: $f(0)=1$, $f'(0)=\frac12$, $f''(0)=-\frac14$; $g(0)=1$, $g'(0)=m$, $g''(0)=m^2$."),
        step("(c)", r"$h''(0)$", ["M1","A1"], r"$h''(0)=-\frac14+m+m^2$"),
        step("(c)", r"Coefficient of $x^2$ is $\frac{h''(0)}{2!}=\frac74$", ["M1","A1"], r"$m^2+m-\frac14=\frac72\Rightarrow4m^2+4m-15=0$"),
        step("(c)", r"Solve", ["A1"], r"$(2m+5)(2m-3)=0\Rightarrow m=-\dfrac52$ or $m=\dfrac32$")],
 final=r"(c) $m=-\dfrac52$ or $m=\dfrac32$", ms_notes=r"The final R1 in (b) requires at least four of the previous marks.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
