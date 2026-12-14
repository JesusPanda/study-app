from common import *
A = dict(year=2023, session="May", paper="P1", tz="TZ2", section="A", calculator=False)
B = dict(year=2023, session="May", paper="P1", tz="TZ2", section="B", calculator=False)
D = "assets/pages/math-aa/2023-May-P1-TZ2_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.4", difficulty="Easy", pdf_page=3, diagrams=[D+"3.png"],
 statement=r"The diagram shows a circle with centre O and radius $4$ cm. The points P, Q and R lie on the circumference and $\mathrm P\hat{\mathrm O}\mathrm R=\theta$, where $\theta$ is measured in radians. The length of arc PQR is $10$ cm.",
 parts=[P("(a)", 2, r"Find the perimeter of the shaded sector."), P("(b)", 2, r"Find $\theta$."), P("(c)", 2, r"Find the area of the shaded sector.")],
 steps=[step("(a)", r"Arc plus two radii", ["(M1)","A1"], r"$10+4+4=18$ cm"),
        step("(b)", r"Arc length $r\theta$", ["(A1)","A1"], r"$10=4\theta\Rightarrow\theta=\frac52$"),
        step("(c)", r"Sector area $\frac12r^2\theta$", ["(A1)","A1"], r"$\frac12\cdot16\cdot\frac52=20\ \text{cm}^2$")],
 final=r"(a) $18$ cm &nbsp; (b) $\frac52$ &nbsp; (c) $20\ \text{cm}^2$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 2.8", difficulty="Easy", pdf_page=5,
 statement=r"A function $f$ is defined by $f(x)=1-\dfrac1{x-2}$, where $x\in\mathbb{R}$, $x\ne2$.",
 parts=[P("(a)", 2, r"The graph of $y=f(x)$ has a vertical asymptote and a horizontal asymptote. Write down the equation of (i) the vertical asymptote; (ii) the horizontal asymptote."),
        P("(b)", 2, r"Find the coordinates of the point where the graph of $y=f(x)$ intersects (i) the $y$-axis; (ii) the $x$-axis."),
        P("(c)", 1, r"Sketch the graph of $y=f(x)$, showing all the features found in parts (a) and (b).")],
 steps=[step("(a)", r"Asymptotes", ["A1","A1"], r"(i) $x=2$ &nbsp; (ii) $y=1$"),
        step("(b)", r"Intercepts", ["A1","A1"], r"(i) $f(0)=1+\frac12$: $\left(0,\frac32\right)$ &nbsp; (ii) $\frac1{x-2}=1\Rightarrow(3,0)$"),
        step("(c)", r"Sketch", ["A1"], r"Two branches with asymptotes $x=2$ and $y=1$: the left branch passes through $\left(0,\frac32\right)$ and rises to $+\infty$ as $x\to2^-$; the right branch comes up from $-\infty$ as $x\to2^+$, through $(3,0)$, approaching $y=1$ from below.")],
 final=r"(a) $x=2$, $y=1$ &nbsp; (b) $\left(0,\frac32\right)$, $(3,0)$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 4.6", difficulty="Medium", pdf_page=7, parts=[],
 statement=r"Events $A$ and $B$ are such that $\mathrm P(A)=0.4$, $\mathrm P(A\mid B)=0.25$ and $\mathrm P(A\cup B)=0.55$. Find $\mathrm P(B)$.",
 steps=[step("", r"Addition rule", ["(A1)"], r"$0.55=0.4+\mathrm P(B)-\mathrm P(A\cap B)$"),
        step("", r"Conditional probability", ["(A1)"], r"$\mathrm P(A\cap B)=0.25\,\mathrm P(B)$"),
        step("", r"Combine", ["(M1)","A1"], r"$0.55=0.4+\mathrm P(B)-0.25\,\mathrm P(B)\Rightarrow0.75\,\mathrm P(B)=0.15$"),
        step("", r"Solve", ["A1"], r"$\mathrm P(B)=0.2$")],
 final=r"$0.2$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 5.11", difficulty="Medium", pdf_page=8, diagrams=[D+"8.png"], secondary=["SL 1.7"], parts=[],
 statement=r"The diagram shows part of the graph of $y=\dfrac x{x^2+2}$ for $x\ge0$. The shaded region $R$ is bounded by the curve, the $x$-axis and the line $x=c$. The area of $R$ is $\ln3$. Find the value of $c$.",
 steps=[step("", r"Integrate by inspection", ["(M1)","A1"], r"$\displaystyle\int_0^c\frac x{x^2+2}dx=\left[\tfrac12\ln(x^2+2)\right]_0^c$"),
        step("", r"Substitute limits and use log laws", ["(M1)","(M1)"], r"$\tfrac12\ln\left(\dfrac{c^2+2}2\right)=\ln3$"),
        step("", r"Solve", ["A1","A1"], r"$\dfrac{c^2+2}2=9\Rightarrow c^2=16\Rightarrow c=4$ (as $c>0$)")],
 final=r"$c=4$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 2.5", difficulty="Medium", pdf_page=9, parts=[],
 statement=r"The functions $f$ and $g$ are defined for $x\in\mathbb{R}$ by $f(x)=ax+b$, where $a,b\in\mathbb{Z}$, and $g(x)=x^2+x+3$. Find the two possible functions $f$ such that $(g\circ f)(x)=4x^2-14x+15$.",
 steps=[step("", r"Compose", ["(M1)","(A1)"], r"$(ax+b)^2+ax+b+3=a^2x^2+(2ab+a)x+b^2+b+3$"),
        step("", r"Equate coefficients", ["(M1)","A1"], r"$a^2=4\Rightarrow a=\pm2$; $2ab+a=-14$; $b^2+b+3=15$"),
        step("", r"Pair values", ["(M1)","A1","A1"], r"$a=2$: $4b+2=-14\Rightarrow b=-4$. $a=-2$: $-4b-2=-14\Rightarrow b=3$. So $f(x)=2x-4$ or $f(x)=-2x+3$ (both satisfy $b^2+b+3=15$).")],
 final=r"$f(x)=2x-4$ or $f(x)=-2x+3$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="AHL 4.14", difficulty="Medium", pdf_page=10,
 statement=r"A continuous random variable $X$ has probability density function $f(x)=\dfrac1{2a}$ for $a\le x\le3a$, and $f(x)=0$ otherwise, where $a$ is a positive real number.",
 parts=[P("(a)", 1, r"State $\mathrm E(X)$ in terms of $a$."), P("(b)", 4, r"Use integration to find $\mathrm{Var}(X)$ in terms of $a$.")],
 steps=[step("(a)", r"Symmetry", ["A1"], r"$\mathrm E(X)=2a$"),
        step("(b)", r"$\mathrm{Var}(X)=\mathrm E(X^2)-[\mathrm E(X)]^2$", ["(M1)","A1"], r"$\displaystyle\int_a^{3a}\frac{x^2}{2a}dx=\left[\frac{x^3}{6a}\right]_a^{3a}$"),
        step("(b)", r"Evaluate", ["(A1)","A1"], r"$\dfrac{27a^3-a^3}{6a}-4a^2=\dfrac{13a^2}3-4a^2=\dfrac{a^2}3$")],
 final=r"(a) $2a$ &nbsp; (b) $\dfrac{a^2}3$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 1.15", difficulty="Medium", pdf_page=11, parts=[],
 statement=r"Use mathematical induction to prove that $\displaystyle\sum_{r=1}^n\frac r{(r+1)!}=1-\frac1{(n+1)!}$ for all integers $n\ge1$.",
 steps=[step("", r"Base case", ["R1"], r"$n=1$: LHS $=\frac12$, RHS $=1-\frac12=\frac12$, so true."),
        step("", r"Assume true for $n=k$", ["M1"], r"$\displaystyle\sum_{r=1}^k\frac r{(r+1)!}=1-\frac1{(k+1)!}$"),
        step("", r"Consider $n=k+1$", ["(M1)","A1"], r"$\displaystyle\sum_{r=1}^{k+1}\frac r{(r+1)!}=1-\frac1{(k+1)!}+\frac{k+1}{(k+2)!}$"),
        step("", r"Common denominator", ["A1","A1"], r"$=1-\dfrac{(k+2)-(k+1)}{(k+2)!}=1-\dfrac1{(k+2)!}=1-\dfrac1{((k+1)+1)!}$"),
        step("", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k+1$ whenever true for $n=k$, so true for all integers $n\ge1$ by induction.")],
 final=r"Proof by induction.", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="SL 3.6", difficulty="Hard", pdf_page=12, secondary=["SL 5.4", "AHL 3.9"],
 statement=r"The functions $f$ and $g$ are defined by $f(x)=\cos x$, $0\le x\le\frac\pi2$ and $g(x)=\tan x$, $0\le x<\frac\pi2$. The curves $y=f(x)$ and $y=g(x)$ intersect at a point P whose $x$-coordinate is $k$, where $0<k<\frac\pi2$.",
 parts=[P("(a)", 1, r"Show that $\cos^2k=\sin k$."),
        P("(b)", 3, r"Hence, show that the tangent to the curve $y=f(x)$ at P and the tangent to the curve $y=g(x)$ at P intersect at right angles."),
        P("(c)", 3, r"Find the value of $\sin k$. Give your answer in the form $\dfrac{a+\sqrt b}c$, where $a,c\in\mathbb{Z}$ and $b\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Equate", ["A1","AG"], r"$\cos k=\dfrac{\sin k}{\cos k}\Rightarrow\cos^2k=\sin k$"),
        step("(b)", r"Gradients", ["A1"], r"$f'(k)=-\sin k$, $g'(k)=\sec^2k=\dfrac1{\cos^2k}$"),
        step("(b)", r"Product of gradients", ["M1","R1","AG"], r"$f'(k)g'(k)=-\dfrac{\sin k}{\cos^2k}=-\dfrac{\sin k}{\sin k}=-1$, so the tangents are perpendicular."),
        step("(c)", r"Quadratic in $\sin k$", ["A1","(M1)"], r"$1-\sin^2k=\sin k\Rightarrow\sin^2k+\sin k-1=0$"),
        step("(c)", r"Positive root", ["A1"], r"$\sin k=\dfrac{-1+\sqrt5}2$ (since $\sin k>0$)")],
 final=r"(c) $\dfrac{-1+\sqrt5}2$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=9, subtopic="AHL 3.13", difficulty="Hard", pdf_page=13, diagrams=[D+"13.png"], secondary=["AHL 3.12"],
 statement=r"The diagram shows parallelogram OABC with $\overrightarrow{\mathrm{OA}}=\boldsymbol a$, $\overrightarrow{\mathrm{OC}}=\boldsymbol c$ and $|\boldsymbol c|=2|\boldsymbol a|$, where $|\boldsymbol a|\ne0$. The angle between $\overrightarrow{\mathrm{OA}}$ and $\overrightarrow{\mathrm{OC}}$ is $\theta$, where $0<\theta<\pi$. Point M is on [AB] such that $\overrightarrow{\mathrm{AM}}=k\overrightarrow{\mathrm{AB}}$, where $0\le k\le1$, and $\overrightarrow{\mathrm{OM}}\cdot\overrightarrow{\mathrm{MC}}=0$.",
 parts=[P("(a)", 2, r"Express $\overrightarrow{\mathrm{OM}}$ and $\overrightarrow{\mathrm{MC}}$ in terms of $\boldsymbol a$ and $\boldsymbol c$."),
        P("(b)", 3, r"Hence, use a vector method to show that $|\boldsymbol a|^2(1-2k)\big(2\cos\theta-(1-2k)\big)=0$."),
        P("(c)", 4, r"Find the range of values for $\theta$ such that there are two possible positions for M.")],
 steps=[step("(a)", r"Vectors", ["A1","A1"], r"$\overrightarrow{\mathrm{OM}}=\boldsymbol a+k\boldsymbol c$, $\overrightarrow{\mathrm{MC}}=(1-k)\boldsymbol c-\boldsymbol a$"),
        step("(b)", r"Expand the dot product", ["M1"], r"$(\boldsymbol a+k\boldsymbol c)\cdot((1-k)\boldsymbol c-\boldsymbol a)=(1-2k)\,\boldsymbol a\cdot\boldsymbol c-|\boldsymbol a|^2+k(1-k)|\boldsymbol c|^2$"),
        step("(b)", r"Use $|\boldsymbol c|=2|\boldsymbol a|$, $\boldsymbol a\cdot\boldsymbol c=2|\boldsymbol a|^2\cos\theta$", ["M1","A1","AG"], r"$=2(1-2k)|\boldsymbol a|^2\cos\theta-|\boldsymbol a|^2(1-4k+4k^2)=|\boldsymbol a|^2(1-2k)\big(2\cos\theta-(1-2k)\big)=0$"),
        step("(c)", r"Solve for $k$", ["(M1)"], r"$k=\frac12$ or $k=\frac12-\cos\theta$"),
        step("(c)", r"Second position must lie in $[0,1]$", ["A1"], r"$0\le\frac12-\cos\theta\le1\Rightarrow-\frac12\le\cos\theta\le\frac12$"),
        step("(c)", r"Range, excluding a repeated root", ["A1","A1"], r"$\dfrac\pi3\le\theta\le\dfrac{2\pi}3$, $\theta\ne\dfrac\pi2$ (at $\theta=\frac\pi2$ both values give $k=\frac12$)")],
 final=r"(c) $\frac\pi3\le\theta\le\frac{2\pi}3$, $\theta\ne\frac\pi2$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=14, subtopic="SL 5.8", difficulty="Hard", pdf_page=14, diagrams=[D+"14.png"], secondary=["SL 5.6", "SL 3.1"],
 statement=r"A circle with equation $x^2+y^2=9$ has centre $(0,0)$ and radius $3$. A triangle, PQR, is inscribed in the circle with vertices $\mathrm P(-3,0)$, $\mathrm Q(x,y)$ and $\mathrm R(x,-y)$, where Q and R are variable points in the first and fourth quadrants respectively.",
 parts=[P("(a)", 1, r"For point Q, show that $y=\sqrt{9-x^2}$."),
        P("(b)", 3, r"Hence, find an expression for $A$, the area of triangle PQR, in terms of $x$."),
        P("(c)", 4, r"Show that $\dfrac{dA}{dx}=\dfrac{9-3x-2x^2}{\sqrt{9-x^2}}$."),
        P("(d)", 6, r"Hence or otherwise, find the $y$-coordinate of R such that $A$ is a maximum.")],
 steps=[step("(a)", r"Rearrange", ["A1","AG"], r"$y^2=9-x^2$ and $y>0$ in the first quadrant, so $y=\sqrt{9-x^2}$."),
        step("(b)", r"Base QR and height", ["(A1)","(M1)","A1"], r"Base $2\sqrt{9-x^2}$, height $x+3$: $A=(x+3)\sqrt{9-x^2}$"),
        step("(c)", r"Product and chain rules", ["(M1)","(M1)","A1"], r"$\dfrac{dA}{dx}=\sqrt{9-x^2}+(x+3)\cdot\dfrac{-x}{\sqrt{9-x^2}}$"),
        step("(c)", r"Common denominator", ["A1","AG"], r"$=\dfrac{9-x^2-x^2-3x}{\sqrt{9-x^2}}=\dfrac{9-3x-2x^2}{\sqrt{9-x^2}}$"),
        step("(d)", r"Set to zero", ["(M1)","(M1)","(A1)","A1"], r"$9-3x-2x^2=0\Rightarrow-(2x-3)(x+3)=0\Rightarrow x=\frac32$ ($x=-3$ is P itself)"),
        step("(d)", r"$y$-coordinate of R", ["(M1)","A1"], r"$-\sqrt{9-\frac94}=-\sqrt{\frac{27}4}=-\dfrac{3\sqrt3}2$")],
 final=r"(b) $A=(x+3)\sqrt{9-x^2}$ &nbsp; (d) $-\dfrac{3\sqrt3}2$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=22, subtopic="AHL 1.14", difficulty="Hard", pdf_page=15, secondary=["AHL 1.12", "AHL 1.13", "AHL 2.12"],
 statement=r"Consider the complex number $u=-1+\sqrt3i$.",
 parts=[P("(a)", 3, r"By finding the modulus and argument of $u$, show that $u=2e^{i\frac{2\pi}3}$."),
        P("(b)", 5, r"(i) Find the smallest positive integer $n$ such that $u^n$ is a real number. (ii) Find the value of $u^n$ when $n$ takes the value found in part (b)(i)."),
        P("(c)", 9, r"Consider the equation $z^3+5z^2+10z+12=0$, where $z\in\mathbb{C}$. (i) Given that $u$ is a root, find the other roots. (ii) By using a suitable transformation from $z$ to $w$, or otherwise, find the roots of the equation $1+5w+10w^2+12w^3=0$, where $w\in\mathbb{C}$."),
        P("(d)", 5, r"Consider the equation $z^2=2z^*$, where $z\in\mathbb{C}$, $z\ne0$. By expressing $z$ in the form $a+bi$, find the roots of the equation.")],
 steps=[step("(a)", r"Modulus and argument", ["A1","M1","A1","AG"], r"$|u|=\sqrt{1+3}=2$; reference angle $\frac\pi3$ and $u$ is in the second quadrant, so $\arg u=\pi-\frac\pi3=\frac{2\pi}3$."),
        step("(b)(i)", r"Real when the argument is a multiple of $\pi$", ["(M1)","(A1)","A1"], r"$\dfrac{2n\pi}3=k\pi\Rightarrow n=3$"),
        step("(b)(ii)", r"Evaluate", ["(M1)","A1"], r"$u^3=8e^{2\pi i}=8$"),
        step("(c)(i)", r"Conjugate root and sum of roots", ["A1","(M1)","(A1)","(A1)"], r"$-1-\sqrt3i$ is also a root. With real root $c$: $(-1+\sqrt3i)+(-1-\sqrt3i)+c=-5\Rightarrow c=-3$"),
        step("(c)(i)", r"Roots", ["A1"], r"$z=-1-\sqrt3i$ and $z=-3$"),
        step("(c)(ii)", r"Substitute $z=\frac1w$", ["A2"], r"Multiplying $\frac1{w^3}+\frac5{w^2}+\frac{10}w+12=0$ by $w^3$ gives $1+5w+10w^2+12w^3=0$, so $w=\frac1z$."),
        step("(c)(ii)", r"Roots", ["A1","A1"], r"$w=-\dfrac13$ and $w=\dfrac1{-1\pm\sqrt3i}=\dfrac{-1\mp\sqrt3i}4$, i.e. $w=\dfrac{-1\pm\sqrt3i}4$"),
        step("(d)", r"Expand", ["A1","M1"], r"$(a+bi)^2=2(a-bi)\Rightarrow a^2-b^2=2a$ and $2ab=-2b$"),
        step("(d)", r"Solve", ["M1","A1","A1"], r"$2b(a+1)=0$. If $b=0$: $a^2=2a\Rightarrow a=2$ ($z\ne0$). If $a=-1$: $1-b^2=-2\Rightarrow b=\pm\sqrt3$. Roots: $z=2$, $z=-1\pm\sqrt3i$.")],
 final=r"(b) $n=3$, $u^3=8$ &nbsp; (c)(i) $-1-\sqrt3i$, $-3$; (ii) $-\frac13$, $\frac{-1\pm\sqrt3i}4$ &nbsp; (d) $2$, $-1\pm\sqrt3i$", ms_notes=r"In (c)(ii), factorising $(3w+1)(4w^2+2w+1)$ is also accepted.")

Q12 = problem(**B, qnum=12, marks=17, subtopic="AHL 5.16", difficulty="Hard", pdf_page=16, diagrams=[D+"16.png"], secondary=["SL 5.11", "SL 1.2"],
 statement=r"The diagram shows part of the curve $y=\cos\sqrt x$ for $x\ge0$. The curve intersects the $x$-axis at $x_1,x_2,x_3,x_4,\dots$, where the $n$th $x$-intercept is $x_n=\dfrac{(2n-1)^2\pi^2}4$, $n\in\mathbb{Z}^+$. The regions bounded by the curve and the $x$-axis are denoted by $R_1,R_2,R_3,\dots$.",
 parts=[P("(a)", 6, r"By using an appropriate substitution, show that $\displaystyle\int\cos\sqrt x\,dx=2\sqrt x\sin\sqrt x+2\cos\sqrt x+C$."),
        P("(b)", 1, r"Write down a similar expression for $x_{n+1}$."),
        P("(c)", 7, r"Calculate the area of region $R_n$. Give your answer in the form $kn\pi$, where $k\in\mathbb{Z}^+$."),
        P("(d)", 3, r"Hence, show that the areas of the regions $R_1,R_2,R_3,\dots$ form an arithmetic sequence.")],
 steps=[step("(a)", r"Substitute $t=\sqrt x$", ["M1","A1","A1"], r"$x=t^2$, $dx=2t\,dt$, so $\displaystyle\int\cos\sqrt x\,dx=2\int t\cos t\,dt$"),
        step("(a)", r"Integration by parts", ["(M1)","(A1)","A1","AG"], r"$2\displaystyle\int t\cos t\,dt=2t\sin t-2\int\sin t\,dt=2t\sin t+2\cos t+C=2\sqrt x\sin\sqrt x+2\cos\sqrt x+C$"),
        step("(b)", r"Replace $n$ by $n+1$", ["A1"], r"$x_{n+1}=\dfrac{(2n+1)^2\pi^2}4$"),
        step("(c)", r"Integrate between consecutive roots", ["(M1)","A1","(M1)"], r"At $x_n$, $\sqrt{x_n}=\frac{(2n-1)\pi}2$, where $\cos=0$ and $\sin\frac{(2n-1)\pi}2=(-1)^{n+1}$."),
        step("(c)", r"Evaluate", ["A1","A1","A1"], r"$\Big[2\sqrt x\sin\sqrt x+2\cos\sqrt x\Big]_{x_n}^{x_{n+1}}=(2n+1)\pi(-1)^n-(2n-1)\pi(-1)^{n+1}=(-1)^n\,4n\pi$"),
        step("(c)", r"Area is the modulus", ["A1"], r"Area of $R_n=4n\pi$"),
        step("(d)", r"Common difference", ["M1","A1","R1","AG"], r"$R_{n+1}-R_n=4(n+1)\pi-4n\pi=4\pi$, a constant, so the areas form an arithmetic sequence.")],
 final=r"(b) $\frac{(2n+1)^2\pi^2}4$ &nbsp; (c) $4n\pi$ &nbsp; (d) common difference $4\pi$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
