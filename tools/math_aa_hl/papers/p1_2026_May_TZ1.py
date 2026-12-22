from common import *
A = dict(year=2026, session="May", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2026, session="May", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2026-May-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 2.6", difficulty="Easy", pdf_page=3,
 statement=r"Consider the function $f(x)=3(x-2)(x-q)$, where $x\in\mathbb{R}$ and $q$ is a real constant. The axis of symmetry of the graph of $f$ has equation $x=4$.",
 parts=[P("(a)", 2, r"Show that $q=6$."), P("(b)", 2, r"Find the coordinates of the vertex of the graph of $f$."), P("(c)", 1, r"Hence, write down the range of $f$.")],
 steps=[step("(a)", r"Axis lies midway between the roots", ["(A1)","A1","AG"], r"Roots $2$ and $q$: $\frac12(2+q)=4\Rightarrow q=6$"),
        step("(b)", r"Evaluate $f(4)$", ["(M1)","A1"], r"$f(4)=3(2)(-2)=-12$, vertex $(4,-12)$"),
        step("(c)", r"Range", ["A1"], r"$f(x)\ge-12$")],
 final=r"(b) $(4,-12)$ &nbsp; (c) $f(x)\ge-12$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 5.9", difficulty="Easy", pdf_page=4, secondary=["SL 5.5"],
 statement=r"A particle $P$ is travelling along a straight line, with displacement measured relative to a point O on the line. The velocity, $v\ \mathrm{m\,s^{-1}}$, of the particle at time $t$ seconds is given by $v=\dfrac1{t+1}+e^{-t}$, where $t\ge0$. Initially the particle is at O.",
 parts=[P("(a)", 2, r"Find $\displaystyle\int\left(\frac1{t+1}+e^{-t}\right)dt$."), P("(b)", 3, r"Find an expression for the displacement, $s$ metres, in terms of $t$.")],
 steps=[step("(a)", r"Integrate", ["A1","A1"], r"$\ln(t+1)-e^{-t}+c$"),
        step("(b)", r"Definite integral from $0$", ["(M1)","M1"], r"$s=\left[\ln(u+1)-e^{-u}\right]_0^t=\ln(t+1)-e^{-t}-(0-1)$"),
        step("(b)", r"Simplify", ["A1"], r"$s=\ln(t+1)-e^{-t}+1$")],
 final=r"(b) $s=\ln(t+1)-e^{-t}+1$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 1.3", difficulty="Easy", pdf_page=5, secondary=["SL 1.1"],
 statement=r"Consider a geometric sequence, $u_n$, with common ratio $r$, where each term in the sequence is positive. It is given that $u_6=1.6\times10^5$ and $u_8=6.4\times10^5$.",
 parts=[P("(a)", 3, r"Find the value of $r$."), P("(b)", 3, r"Find the value of $u_1$, giving your answer in the form $a\times10^k$, where $1\le a<10$ and $k\in\mathbb{Z}$.")],
 steps=[step("(a)", r"Ratio of two terms apart", ["(M1)","(A1)","A1"], r"$r^2=\dfrac{6.4\times10^5}{1.6\times10^5}=4\Rightarrow r=2$ (terms positive)"),
        step("(b)", r"Work back", ["(M1)","(A1)","A1"], r"$u_1\cdot2^5=1.6\times10^5\Rightarrow u_1=5000=5\times10^3$")],
 final=r"(a) $r=2$ &nbsp; (b) $5\times10^3$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 1.7", difficulty="Medium", pdf_page=6,
 statement=r"",
 parts=[P("(a)", 4, r"Show that $\log_{25}(81x^2)=\log_59+\log_5x$ for $x>0$."), P("(b)", 3, r"Hence, solve the equation $\log_5\sqrt[3]x=\log_{25}(81x^2)-\log_54$, where $x>0$.")],
 steps=[step("(a)", r"Change of base and power rule", ["M1","M1","A1"], r"$\log_{25}(81x^2)=\dfrac{\log_5(9x)^2}{\log_525}=\dfrac{2\log_5(9x)}2$"),
        step("(a)", r"Product rule", ["A1","AG"], r"$=\log_5(9x)=\log_59+\log_5x$"),
        step("(b)", r"Combine", ["(M1)"], r"$\log_5x^{\frac13}=\log_5\dfrac{9x}4$"),
        step("(b)", r"Solve", ["(A1)","A1"], r"$x^{\frac13}=\dfrac{9x}4\Rightarrow x^{\frac23}=\dfrac49\Rightarrow x=\dfrac8{27}$")],
 final=r"(b) $x=\frac8{27}$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=9, subtopic="SL 4.6", difficulty="Medium", pdf_page=8, secondary=["SL 2.7"],
 statement=r"Consider two events, $A$ and $B$. It is given that $\mathrm P(A\cap B')=\dfrac{5+x}{24}$, $\mathrm P(A\cap B)=\dfrac{7-x}{12}$ and $\mathrm P(A'\cap B)=\dfrac16$, where $0\le x\le7$.",
 parts=[P("(a)", 3, r"Show that $\mathrm P(A)=\dfrac{19-x}{24}$."), P("(b)", 6, r"It is given that $A$ and $B$ are independent. Find the possible values of $x$.")],
 steps=[step("(a)", r"Venn diagram", ["(M1)","(A1)","A1","AG"], r"$\mathrm P(A)=\dfrac{5+x}{24}+\dfrac{2(7-x)}{24}=\dfrac{19-x}{24}$"),
        step("(b)", r"$\mathrm P(B)$", ["(A1)"], r"$\mathrm P(B)=\dfrac{7-x}{12}+\dfrac16=\dfrac{9-x}{12}$"),
        step("(b)", r"Independence", ["(M1)","A1"], r"$\dfrac{7-x}{12}=\dfrac{19-x}{24}\cdot\dfrac{9-x}{12}\Rightarrow168-24x=x^2-28x+171\Rightarrow x^2-4x+3=0$"),
        step("(b)", r"Solve", ["(M1)","A1"], r"$x=1$ or $x=3$")],
 final=r"(b) $x=1,\ 3$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=4, subtopic="SL 3.4", difficulty="Medium", pdf_page=9, diagrams=[D+"9.png", D+"9b.png"], parts=[],
 statement=r"Consider a piece of paper in the shape of a circle with centre O and radius $r$ cm, where $r>6$. A second circle with centre O and radius $6$ cm is drawn inside the first and shaded. The points A and B are on the circumference of the larger circle such that the acute angle $\mathrm{A\hat OB}=\frac\pi3$. The paper is cut along the lines AO and BO and the sector AOB with a central angle of $\frac\pi3$ is removed. After removing the sector, it is now given that $\dfrac{\text{the area of the unshaded region}}{\text{the area of the shaded region}}=\dfrac23$. Find the value of $r$, giving your answer in the form $\sqrt k$, where $k\in\mathbb{Z}$.",
 steps=[step("", r"Unshaded area (remaining angle $\frac{5\pi}3$)", ["(M1)"], r"$\frac12r^2\cdot\frac{5\pi}3-\frac12\cdot6^2\cdot\frac{5\pi}3$"),
        step("", r"Set up the ratio", ["(M1)","A1"], r"$\dfrac{r^2-36}{36}=\dfrac23$"),
        step("", r"Solve", ["A1"], r"$r^2=60\Rightarrow r=\sqrt{60}$")],
 final=r"$r=\sqrt{60}$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="SL 4.6", difficulty="Easy", pdf_page=11,
 statement=r"Reyn is investigating the fertility of a group of adult female foxes. He has developed a clinical test that aims to identify whether or not a given fox is pregnant. Reyn knows that $40\%$ of the foxes in the group are pregnant; if a fox is pregnant, the probability that it will test positive is $90\%$; if a fox is not pregnant, the probability it will test positive is $20\%$.",
 parts=[P("(a)", 3, r"Find the probability that a randomly selected fox from the group will test positive."),
        P("(b)", 3, r"Find the probability that a randomly selected fox from the group is pregnant, given that it tested positive.")],
 steps=[step("(a)", r"Tree diagram", ["(M1)","(A1)","A1"], r"$0.4\times0.9+0.6\times0.2=0.48$"),
        step("(b)", r"Conditional probability", ["(M1)","(A1)","A1"], r"$\dfrac{0.36}{0.48}=0.75$")],
 final=r"(a) $0.48$ &nbsp; (b) $0.75$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 2.12", difficulty="Hard", pdf_page=12, secondary=["AHL 1.14"],
 statement=r"Consider the polynomial $p(z)=3z^5-7z^4+cz^3+dz^2+ez-26$, where $z\in\mathbb{C}$ and $c,d,e\in\mathbb{R}$. Three of the roots of $p(z)$ are $\frac13$, $a-i$, $2+bi$, where $a,b\in\mathbb{R}$, $b>1$.",
 parts=[P("(a)", 5, r"By considering the sum and the product of the roots of $p(z)$, (i) show that $a=-1$; (ii) find the value of $b$."),
        P("(b)", 3, r"Show that $p(z)=(Az+B)(z^2+Cz+D)(z^2+Ez+F)$, where $A,B,C,D,E,F$ are integers to be determined.")],
 steps=[step("(a)(i)", r"Conjugate roots and sum", ["(A1)","A1","AG"], r"Other roots $a+i$, $2-bi$: $\frac73=\frac13+2a+4\Rightarrow a=-1$"),
        step("(a)(ii)", r"Product of the five roots", ["(M1)","A1","A1"], r"$\frac{26}3=\frac13(-1+i)(-1-i)(2+bi)(2-bi)=\frac23(4+b^2)\Rightarrow b^2=9\Rightarrow b=3$"),
        step("(b)", r"Factorise", ["(M1)","A1","A1"], r"$p(z)=(3z-1)(z^2+2z+2)(z^2-4z+13)$: $A=3$, $B=-1$, $C=2$, $D=2$, $E=-4$, $F=13$")],
 final=r"(a)(ii) $b=3$ &nbsp; (b) $(3z-1)(z^2+2z+2)(z^2-4z+13)$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 3.16", difficulty="Hard", pdf_page=13, secondary=["AHL 3.13"],
 statement=r"Consider non-zero vectors $\boldsymbol a$, $\boldsymbol b$ and $\boldsymbol c$ in three-dimensional space. The non-zero vector $\boldsymbol v$ is defined as $\boldsymbol v=(\boldsymbol a\cdot\boldsymbol c)\boldsymbol b-(\boldsymbol a\cdot\boldsymbol b)\boldsymbol c$.",
 parts=[P("(a)", 2, r"Show that $\boldsymbol v\cdot\boldsymbol a=0$."),
        P("(b)", 4, r"It is given that $\boldsymbol b\times\boldsymbol c$ and $\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)$ are non-zero vectors. (i) Justify why $\boldsymbol b\cdot(\boldsymbol b\times\boldsymbol c)=0$. (ii) Show that $\boldsymbol v\cdot(\boldsymbol b\times\boldsymbol c)=0$."),
        P("(c)", 2, r"Hence, state the geometrical relationship between $\boldsymbol v$ and $\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)$, briefly justifying your answer.")],
 steps=[step("(a)", r"Expand", ["A1","R1","AG"], r"$\boldsymbol v\cdot\boldsymbol a=(\boldsymbol a\cdot\boldsymbol c)(\boldsymbol b\cdot\boldsymbol a)-(\boldsymbol a\cdot\boldsymbol b)(\boldsymbol c\cdot\boldsymbol a)=0$ since the scalar product is commutative"),
        step("(b)(i)", r"Perpendicularity", ["R1"], r"$\boldsymbol b\times\boldsymbol c$ is perpendicular to $\boldsymbol b$"),
        step("(b)(ii)", r"Expand", ["A1","(R1)","A1","AG"], r"$\boldsymbol v\cdot(\boldsymbol b\times\boldsymbol c)=(\boldsymbol a\cdot\boldsymbol c)\,\boldsymbol b\cdot(\boldsymbol b\times\boldsymbol c)-(\boldsymbol a\cdot\boldsymbol b)\,\boldsymbol c\cdot(\boldsymbol b\times\boldsymbol c)=0-0$"),
        step("(c)", r"Relationship", ["R1","A1"], r"$\boldsymbol v$ is perpendicular to both $\boldsymbol a$ and $\boldsymbol b\times\boldsymbol c$, as is $\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)$; hence $\boldsymbol v$ is parallel to $\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)$.")],
 final=r"(c) $\boldsymbol v\parallel\boldsymbol a\times(\boldsymbol b\times\boldsymbol c)$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 5.7", difficulty="Medium", pdf_page=14, secondary=["SL 5.6", "SL 5.4"],
 statement=r"Consider the function $f(x)=ax^3+bx^2+cx+d$, where $x\in\mathbb{R}$ and where $a,b,c$ and $d$ are real constants. The graph of $f$ has a point of inflexion at $(-2,\,-2c+d+24)$.",
 parts=[P("(a)", 6, r"Show that $a=\frac32$ and $b=9$."),
        P("(b)", 7, r"It is given that the tangents to the graph of $f$ at $x=-3$ and $x=k$ are horizontal. (i) Show that $c=\frac{27}2$. (ii) Find the value of $k$. (iii) State whether $f$ has a local maximum or a local minimum at $x=k$, justifying your answer."),
        P("(c)", 2, r"The graph of $f$ intersects the $y$-axis at the point P. Show that the tangent to the graph of $f$ at $x=-3$ passes through P.")],
 steps=[step("(a)", r"$f''(-2)=0$", ["(A1)","(M1)","A1"], r"$f''(x)=6ax+2b\Rightarrow-12a+2b=0$"),
        step("(a)", r"Point on the curve", ["A1"], r"$-8a+4b-2c+d=-2c+d+24\Rightarrow-2a+b=6$"),
        step("(a)", r"Solve", ["(M1)","A1","AG"], r"$b=6a\Rightarrow4a=6\Rightarrow a=\frac32$, $b=9$"),
        step("(b)(i)", r"$f'(-3)=0$", ["(M1)","A1","AG"], r"$f'(x)=\frac92x^2+18x+c$: $\frac{81}2-54+c=0\Rightarrow c=\frac{27}2$"),
        step("(b)(ii)", r"Other root of $f'$", ["(A1)","(M1)","A1"], r"$\frac92k^2+18k+\frac{27}2=0\Rightarrow k^2+4k+3=0\Rightarrow k=-1$"),
        step("(b)(iii)", r"Second derivative test", ["A1","A1"], r"$f''(-1)=-9+18=9>0$, so a local minimum"),
        step("(c)", r"Horizontal tangent at $x=-3$", ["(M1)","A1","AG"], r"$f(-3)=-\frac{81}2+81-\frac{81}2+d=d$, so the tangent is $y=d$, which passes through $\mathrm P(0,d)$.")],
 final=r"(b)(ii) $k=-1$ &nbsp; (iii) local minimum", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 3.10", difficulty="Hard", pdf_page=15, diagrams=[D+"15.png"], secondary=["AHL 3.9", "SL 3.8", "SL 5.6"],
 statement=r"",
 parts=[P("(a)", 3, r"Prove the identity $\cot2\theta\equiv\frac12\left(\cot\theta-\dfrac1{\cot\theta}\right)$."),
        P("(b)", 6, r"Hence, solve the equation $\cot2\theta=\frac32\cot\theta\left(\cot^2\theta-1\right)$ for $0<\theta<\pi$ where $\theta\ne\frac\pi2$."),
        P("(c)", 5, r"By differentiating both sides of the identity in part (a), show that $4\,\mathrm{cosec}^22\theta\equiv\mathrm{cosec}^2\theta+\sec^2\theta$."),
        P("(d)", 5, r"Consider the right-angled triangle PQR, where $\mathrm{R\hat PQ}=\frac\pi2$, $\mathrm{PR}=\mathrm{cosec}\,\theta$, $\mathrm{QR}=2\,\mathrm{cosec}\,2\theta$, where $0<\theta<\frac\pi2$ and all lengths are in metres. QR has length $L$ metres and triangle PQR has area $A$ square metres. Calculate the ratio $L:A$ in the form $n:1$, where $n\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Double angle for tangent", ["(A1)","A1","A1","AG"], r"$\cot2\theta=\dfrac{1-\tan^2\theta}{2\tan\theta}=\dfrac1{2\tan\theta}-\dfrac{\tan\theta}2=\frac12\left(\cot\theta-\dfrac1{\cot\theta}\right)$"),
        step("(b)", r"Clear denominators", ["(M1)"], r"$\frac12\left(\cot^2\theta-1\right)=\frac32\cot^2\theta\left(\cot^2\theta-1\right)\Rightarrow3\cot^4\theta-4\cot^2\theta+1=0$"),
        step("(b)", r"Solve the quadratic in $\cot^2\theta$", ["(M1)","(A1)","(A1)"], r"$(3\cot^2\theta-1)(\cot^2\theta-1)=0\Rightarrow\cot\theta=\pm1,\ \pm\frac1{\sqrt3}$"),
        step("(b)", r"Angles", ["A1","A1"], r"$\theta=\frac\pi4,\ \frac\pi3,\ \frac{2\pi}3,\ \frac{3\pi}4$"),
        step("(c)", r"Differentiate the left side", ["A1"], r"$\dfrac{d}{d\theta}\cot2\theta=-2\,\mathrm{cosec}^22\theta$"),
        step("(c)", r"Differentiate the right side", ["(M1)","A1","A1"], r"$\frac12\left(-\mathrm{cosec}^2\theta-\dfrac{\mathrm{cosec}^2\theta}{\cot^2\theta}\right)=\frac12\left(-\mathrm{cosec}^2\theta-\sec^2\theta\right)$"),
        step("(c)", r"Equate", ["A1","AG"], r"$-2\,\mathrm{cosec}^22\theta=-\frac12\left(\mathrm{cosec}^2\theta+\sec^2\theta\right)\Rightarrow4\,\mathrm{cosec}^22\theta=\mathrm{cosec}^2\theta+\sec^2\theta$"),
        step("(d)", r"Pythagoras with part (c)", ["(M1)","A1"], r"$\mathrm{PQ}^2=4\,\mathrm{cosec}^22\theta-\mathrm{cosec}^2\theta=\sec^2\theta\Rightarrow\mathrm{PQ}=\sec\theta$"),
        step("(d)", r"Area", ["(M1)","A1"], r"$A=\frac12\,\mathrm{cosec}\,\theta\sec\theta=\dfrac1{2\sin\theta\cos\theta}=\mathrm{cosec}\,2\theta$"),
        step("(d)", r"Ratio", ["A1"], r"$L:A=2\,\mathrm{cosec}\,2\theta:\mathrm{cosec}\,2\theta=2:1$")],
 final=r"(b) $\frac\pi4,\frac\pi3,\frac{2\pi}3,\frac{3\pi}4$ &nbsp; (d) $2:1$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=18, subtopic="AHL 5.18", difficulty="Hard", pdf_page=16, secondary=["AHL 1.11", "AHL 5.15"],
 statement=r"Rowan is investigating the spread of an infection through a population of rabbits. He models $N$, the number (in thousands) of infected rabbits in the population, at time $t$ days, by the differential equation $\dfrac{dN}{dt}=k\left(-3+4N-N^2\right)$, where $t\ge0$ and $k\in\mathbb{R}^+$. Initially, $1500$ rabbits are infected.",
 parts=[P("(a)", 3, r"Express $\dfrac1{-3+4x-x^2}$ in the form $\dfrac A{x-1}+\dfrac B{3-x}$, where $A,B\in\mathbb{R}$."),
        P("(b)", 8, r"Hence, show that $\ln\left(\dfrac{N-1}{3-N}\right)=2kt-\ln p$, where $p\in\mathbb{R}^+$ is a constant to be determined."),
        P("(c)", 5, r"Find an expression for $N$ in the form $N=\dfrac{a+be^{-2kt}}{1+ce^{-2kt}}$, where $a,b,c\in\mathbb{Z}$."),
        P("(d)", 2, r"According to Rowan's model, the number of infected rabbits approaches a limit, $L$, over the long term. Find the value of $L$.")],
 steps=[step("(a)", r"Cover-up / compare", ["(A1)","(M1)","A1"], r"$A(3-x)+B(x-1)\equiv1\Rightarrow A=B=\frac12$"),
        step("(b)", r"Separate variables with partial fractions", ["(M1)","(M1)"], r"$\displaystyle\int\left(\frac1{2(N-1)}+\frac1{2(3-N)}\right)dN=\int k\,dt$"),
        step("(b)", r"Integrate", ["A1","A1","A1"], r"$\frac12\ln(N-1)-\frac12\ln(3-N)=kt+c$"),
        step("(b)", r"Combine", ["A1"], r"$\ln\left(\dfrac{N-1}{3-N}\right)=2kt+2c$"),
        step("(b)", r"Initial condition $N=1.5$", ["(M1)","A1"], r"$\ln\dfrac{0.5}{1.5}=2c\Rightarrow2c=-\ln3$, so $p=3$"),
        step("(c)", r"Exponentiate", ["(M1)","(A1)"], r"$\dfrac{N-1}{3-N}=\dfrac{e^{2kt}}3$"),
        step("(c)", r"Rearrange", ["(M1)","(A1)","A1"], r"$3N-3=3e^{2kt}-Ne^{2kt}\Rightarrow N=\dfrac{3+3e^{2kt}}{3+e^{2kt}}=\dfrac{3+3e^{-2kt}}{1+3e^{-2kt}}$"),
        step("(d)", r"Long-term limit", ["(M1)","A1"], r"$e^{-2kt}\to0\Rightarrow N\to3$, so $L=3000$ rabbits")],
 final=r"(a) $A=B=\frac12$ &nbsp; (b) $p=3$ &nbsp; (c) $\dfrac{3+3e^{-2kt}}{1+3e^{-2kt}}$ &nbsp; (d) $3000$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
