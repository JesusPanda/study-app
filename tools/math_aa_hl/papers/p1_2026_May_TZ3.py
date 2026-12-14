from common import *
A = dict(year=2026, session="May", paper="P1", tz="TZ3", section="A", calculator=False)
B = dict(year=2026, session="May", paper="P1", tz="TZ3", section="B", calculator=False)
D = "assets/pages/math-aa/2026-May-P1-TZ3_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 4.2", difficulty="Easy", pdf_page=3, diagrams=[D+"3.png"], secondary=["SL 4.1"],
 statement=r"A school has $600$ students across four grade levels: Grade 9: $114$, Grade 10: $179$, Grade 11: $137$, Grade 12: $170$. A group of $60$ students was surveyed using a stratified sampling technique, such that each grade in the sample was proportional to the population. Each student was asked how much allowance, in Singapore dollars (\$), they received per week. The results are summarized in the box and whisker diagram (minimum $28$, lower quartile $66$, median $80$, upper quartile $a$, maximum $110$).",
 parts=[P("(a)", 2, r"Find the number of Grade $12$ students in the sample."),
        P("(b)", 1, r"State the median."),
        P("(c)", 1, r"The interquartile range is \$24. Write down the value of $a$."),
        P("(d)", 2, r"An outlier is a value that is less than $Q_1-1.5\times\mathrm{IQR}$ or greater than $Q_3+1.5\times\mathrm{IQR}$. Determine the smallest possible allowance, from the sample, that is not an outlier.")],
 steps=[step("(a)", r"Proportion", ["(M1)","A1"], r"$\dfrac{170}{600}\times60=17$"),
        step("(b)", r"Read from the diagram", ["A1"], r"\$80"),
        step("(c)", r"$Q_3=Q_1+\mathrm{IQR}$", ["A1"], r"$a=66+24=90$"),
        step("(d)", r"Lower fence", ["(M1)","A1"], r"$66-1.5\times24=30$, so \$30")],
 final=r"(a) $17$ &nbsp; (b) \$80 &nbsp; (c) $90$ &nbsp; (d) \$30", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=7, subtopic="SL 3.2", difficulty="Easy", pdf_page=5, diagrams=[D+"5.png"], secondary=["SL 3.5"],
 statement=r"The diagram shows triangle ABC. It is known that $\mathrm{AB}=5$ cm, $\mathrm{BC}=6$ cm, and $\cos\mathrm{A\hat BC}=\frac15$ where $\mathrm{A\hat BC}$ is acute.",
 parts=[P("(a)", 3, r"Find AC."), P("(b)", 4, r"(i) Show that $\sin\mathrm{A\hat BC}=\dfrac{2\sqrt6}5$. (ii) Hence, find the area of triangle ABC.")],
 steps=[step("(a)", r"Cosine rule", ["(M1)","(A1)"], r"$\mathrm{AC}^2=25+36-2\cdot5\cdot6\cdot\frac15=49$"),
        step("(a)", r"Solve", ["A1"], r"$\mathrm{AC}=7$ cm"),
        step("(b)(i)", r"Pythagorean identity", ["(M1)","A1","AG"], r"$\sin^2\mathrm{A\hat BC}=1-\frac1{25}=\frac{24}{25}\Rightarrow\sin\mathrm{A\hat BC}=\dfrac{\sqrt{24}}5=\dfrac{2\sqrt6}5$"),
        step("(b)(ii)", r"Area", ["(A1)","A1"], r"$\frac12\cdot5\cdot6\cdot\frac{2\sqrt6}5=6\sqrt6\ \text{cm}^2$")],
 final=r"(a) $7$ cm &nbsp; (b)(ii) $6\sqrt6\ \text{cm}^2$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 1.7", difficulty="Medium", pdf_page=6,
 statement=r"In this question, $p$ and $r$ are positive integers greater than $1$.",
 parts=[P("(a)", 2, r"Given that $\log_3p=3+\log_3r$, show that $p=27r$."),
        P("(b)", 4, r"Hence, find the value of $r$ and the value of $p$ that satisfy the simultaneous equations $\log_3p=3+\log_3r$ and $\log_rp=4$.")],
 steps=[step("(a)", r"Log laws", ["(M1)","A1","AG"], r"$\log_3\dfrac pr=3\Rightarrow\dfrac pr=27\Rightarrow p=27r$"),
        step("(b)", r"Substitute", ["(M1)","(A1)"], r"$\log_r(27r)=4\Rightarrow27r=r^4\Rightarrow r^3=27$"),
        step("(b)", r"Solve", ["A1","A1"], r"$r=3$, $p=81$")],
 final=r"(b) $r=3$, $p=81$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=5, subtopic="AHL 3.10", difficulty="Medium", pdf_page=7, secondary=["AHL 3.9"], parts=[],
 statement=r"Find the exact value of $\sec75^\circ$. Express your answer in the form $\sqrt m+\sqrt n$, where $m,n\in\mathbb{Z}^+$.",
 steps=[step("", r"Compound angle", ["(M1)","(A1)"], r"$\cos75^\circ=\cos45^\circ\cos30^\circ-\sin45^\circ\sin30^\circ=\dfrac{\sqrt3-1}{2\sqrt2}=\dfrac{\sqrt6-\sqrt2}4$"),
        step("", r"Reciprocal and rationalise", ["(M1)","A1"], r"$\sec75^\circ=\dfrac4{\sqrt6-\sqrt2}\cdot\dfrac{\sqrt6+\sqrt2}{\sqrt6+\sqrt2}=\dfrac{4(\sqrt6+\sqrt2)}4$"),
        step("", r"Answer", ["A1"], r"$\sec75^\circ=\sqrt6+\sqrt2$")],
 final=r"$\sqrt6+\sqrt2$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 5.10", difficulty="Medium", pdf_page=8, secondary=["SL 5.6"],
 statement=r"Let $y=x^4-\sin4x$.",
 parts=[P("(a)", 2, r"Find $\dfrac{dy}{dx}$."), P("(b)", 3, r"Hence, or otherwise, find $\displaystyle\int\left(x^4-\sin4x\right)^7\left(x^3-\cos4x\right)dx$.")],
 steps=[step("(a)", r"Differentiate", ["A1","A1"], r"$\dfrac{dy}{dx}=4x^3-4\cos4x$"),
        step("(b)", r"Integrate by inspection", ["(M1)","(A1)"], r"$\displaystyle\frac14\int\left(x^4-\sin4x\right)^7\left(4x^3-4\cos4x\right)dx$"),
        step("(b)", r"Result", ["A1"], r"$\dfrac1{32}\left(x^4-\sin4x\right)^8+c$")],
 final=r"(a) $4x^3-4\cos4x$ &nbsp; (b) $\frac1{32}(x^4-\sin4x)^8+c$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="SL 2.5", difficulty="Medium", pdf_page=9,
 statement=r"The function $f$ is defined by $f(x)=4-\dfrac7{3x+2}$, where $x\in\mathbb{R}$, $x\ne-\frac23$. The function $g$ is defined such that $(f\circ g)\left(\frac x3\right)=x$.",
 parts=[P("(a)", 3, r"Find an expression for $f^{-1}(x)$."), P("(b)", 3, r"Using your answer to part (a) or otherwise, find an expression for $g(x)$.")],
 steps=[step("(a)", r"Interchange and rearrange", ["(M1)","(A1)","A1"], r"$x=4-\dfrac7{3y+2}\Rightarrow3y+2=\dfrac{-7}{x-4}\Rightarrow f^{-1}(x)=\dfrac{1-2x}{3x-12}$, $x\ne4$"),
        step("(b)", r"Apply $f^{-1}$", ["(M1)","(A1)"], r"$g\left(\frac x3\right)=f^{-1}(x)\Rightarrow g(x)=f^{-1}(3x)$"),
        step("(b)", r"Result", ["A1"], r"$g(x)=\dfrac{1-6x}{9x-12}$, $x\ne\frac43$")],
 final=r"(a) $\frac{1-2x}{3x-12}$ &nbsp; (b) $\frac{1-6x}{9x-12}$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="SL 1.8", difficulty="Medium", pdf_page=10,
 statement=r"Consider an infinite convergent geometric sequence, with first three terms $u_1,u_2,u_3$. The sum of the first $k$ terms of this sequence is equal to half of the sum of the infinite geometric sequence. It is given that $u_{k+1}=\frac1{16}$.",
 parts=[P("(a)", 4, r"Show that $u_1=\frac18$."), P("(b)", 2, r"Find $u_{2k+1}$.")],
 steps=[step("(a)", r"Set up", ["(A1)"], r"$\dfrac{u_1(1-r^k)}{1-r}=\dfrac12\cdot\dfrac{u_1}{1-r}$"),
        step("(a)", r"Solve for $r^k$", ["(M1)","A1"], r"$1-r^k=\frac12\Rightarrow r^k=\frac12$"),
        step("(a)", r"Use $u_{k+1}=u_1r^k$", ["A1","AG"], r"$\frac1{16}=\frac12u_1\Rightarrow u_1=\frac18$"),
        step("(b)", r"$u_{2k+1}=u_1(r^k)^2$", ["(M1)","A1"], r"$\frac18\cdot\frac14=\dfrac1{32}$")],
 final=r"(b) $\frac1{32}$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 1.14", difficulty="Hard", pdf_page=11, parts=[],
 statement=r"Consider the complex number $z=3+ki$, where $k\in\mathbb{R}$, $k<0$, and $-\pi<\arg(z)\le\pi$. Given that $z^5$ is a real number, find the values of $k$ in the form $a\tan b\pi$, where $a,b\in\mathbb{R}$, $b<0$.",
 steps=[step("", r"Argument of $z$", ["(A1)"], r"$\arg z=\arctan\dfrac k3$, i.e. $k=3\tan\theta$"),
        step("", r"$z^5$ real", ["(A1)","(M1)"], r"$\arg(z^5)=5\arg z$ must be a multiple of $\pi$"),
        step("", r"Fourth quadrant", ["(A1)","A1"], r"$-\frac\pi2<\arg z<0\Rightarrow5\arg z=-\pi,\,-2\pi\Rightarrow\arg z=-\frac\pi5,\,-\frac{2\pi}5$"),
        step("", r"Values", ["A1"], r"$k=3\tan\left(-\frac\pi5\right)$, $k=3\tan\left(-\frac{2\pi}5\right)$")],
 final=r"$k=3\tan\left(-\frac15\pi\right),\ 3\tan\left(-\frac25\pi\right)$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 1.15", difficulty="Hard", pdf_page=12, parts=[],
 statement=r"Prove by mathematical induction that $\dfrac1{n+1}+\dfrac1{n+2}+\dfrac1{n+3}+\dots+\dfrac1{2n}\ge\dfrac7{12}$, for $n\in\mathbb{Z}^+$, $n\ge2$.",
 steps=[step("", r"Base case", ["R1"], r"$n=2$: $\frac13+\frac14=\frac7{12}\ge\frac7{12}$"),
        step("", r"Assume true for $n=k$", ["M1"], r"$\dfrac1{k+1}+\dots+\dfrac1{2k}\ge\dfrac7{12}$"),
        step("", r"Consider $n=k+1$", ["(M1)","A1"], r"$\dfrac1{k+2}+\dots+\dfrac1{2k+2}\ge\dfrac7{12}-\dfrac1{k+1}+\dfrac1{2k+1}+\dfrac1{2k+2}$"),
        step("", r"Combine the extra terms", ["(M1)","A1"], r"$-\dfrac2{2k+2}+\dfrac1{2k+1}+\dfrac1{2k+2}=\dfrac1{2k+1}-\dfrac1{2k+2}=\dfrac1{(2k+1)(2k+2)}$"),
        step("", r"Positive", ["A1"], r"$\dfrac7{12}+\dfrac1{(2k+1)(2k+2)}\ge\dfrac7{12}$ since $k>0$"),
        step("", r"Conclude", ["R1"], r"True for $n=2$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge2$.")],
 final=r"Proof by induction", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 3.8", difficulty="Medium", pdf_page=13, secondary=["SL 3.6", "SL 5.11", "SL 3.7"],
 statement=r"The functions $f$ and $g$ are defined for $0\le x\le\pi$ by $f(x)=\sin2x$ and $g(x)=1-\cos2x$.",
 parts=[P("(a)", 6, r"Solve the equation $f(x)=g(x)$ for $0\le x\le\pi$."),
        P("(b)", 4, r"Sketch the graphs of $y=f(x)$ and $y=g(x)$ on the same set of axes, clearly labelling the points of intersection with their coordinates."),
        P("(c)", 6, r"The graphs of $f$ and $g$ intersect at $x=a$ and $x=b$, where $0<a<b$. Find the area of the region enclosed by the graphs of $f$ and $g$ for $a\le x\le b$.")],
 steps=[step("(a)", r"Double-angle identities", ["(M1)","(A1)"], r"$2\sin x\cos x=1-(1-2\sin^2x)=2\sin^2x$"),
        step("(a)", r"Factorise", ["(M1)","A1"], r"$2\sin x(\cos x-\sin x)=0\Rightarrow\sin x=0$ or $\tan x=1$"),
        step("(a)", r"Solutions", ["A1","A1"], r"$x=0,\ \frac\pi4,\ \pi$"),
        step("(b)", r"Sketch", ["A1","(M1)","A1","A1"], r"$y=\sin2x$ and $y=1-\cos2x$ (from $0$ up to $2$ at $\frac\pi2$ and back to $0$), meeting at $(0,0)$, $\left(\frac\pi4,1\right)$ and $(\pi,0)$."),
        step("(c)", r"Set up ($g\ge f$ on $\left[\frac\pi4,\pi\right]$)", ["(M1)"], r"$\displaystyle\int_{\pi/4}^{\pi}\left(1-\cos2x-\sin2x\right)dx$"),
        step("(c)", r"Integrate", ["A1","A1"], r"$\left[x-\frac12\sin2x+\frac12\cos2x\right]_{\pi/4}^{\pi}$"),
        step("(c)", r"Evaluate", ["(M1)","(A1)","A1"], r"$\left(\pi+\frac12\right)-\left(\frac\pi4-\frac12\right)=\dfrac{3\pi}4+1$")],
 final=r"(a) $0,\frac\pi4,\pi$ &nbsp; (c) $\frac{3\pi}4+1$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="AHL 3.18", difficulty="Hard", pdf_page=14, secondary=["AHL 3.14", "AHL 3.17"],
 statement=r"The equation of the plane $\Pi$ has the form $2x+y+az=b$, where $a$ and $b$ are real constants. The line $L_1$ is parallel to $\Pi$ but does not lie on $\Pi$. $L_1$ passes through the point $\mathrm A(7,-1,1)$ and has direction vector $\begin{pmatrix}0\\2\\1\end{pmatrix}$.",
 parts=[P("(a)", 4, r"(i) Show that $a=-2$. (ii) Deduce the range of possible values of $b$."),
        P("(b)", 5, r"It is then given that $b=2$. The line $L_2$ passes through the point A and has direction vector $\begin{pmatrix}1\\1\\-1\end{pmatrix}$. $L_2$ intersects $\Pi$ at the point N. Find the coordinates of N."),
        P("(c)", 4, r"The acute angle between $L_2$ and $\Pi$ is $\alpha$. Find the exact value of $\sin\alpha$."),
        P("(d)", 2, r"Given that $\mathrm{AN}=\dfrac{9\sqrt3}5$, find the distance between $L_1$ and $\Pi$."),
        P("(e)", 5, r"Find the vector equation of the line formed when $L_1$ is reflected in $\Pi$.")],
 steps=[step("(a)(i)", r"Direction perpendicular to the normal", ["(M1)","A1","AG"], r"$(0,2,1)\cdot(2,1,a)=2+a=0\Rightarrow a=-2$"),
        step("(a)(ii)", r"A not on $\Pi$", ["(M1)","A1"], r"$2(7)-1-2(1)=11$, so $b\ne11$"),
        step("(b)", r"Substitute $L_2$ into $\Pi$", ["(A1)","(M1)","A1"], r"$2(7+\mu)+(-1+\mu)-2(1-\mu)=2\Rightarrow11+5\mu=2\Rightarrow\mu=-\frac95$"),
        step("(b)", r"Point", ["(M1)","A1"], r"$\mathrm N\left(\frac{26}5,-\frac{14}5,\frac{14}5\right)$"),
        step("(c)", r"Angle with the normal", ["(M1)","(A1)"], r"$\cos\theta=\dfrac{(1,1,-1)\cdot(2,1,-2)}{\sqrt3\cdot3}=\dfrac5{3\sqrt3}$"),
        step("(c)", r"Complement", ["(M1)","A1"], r"$\alpha=90^\circ-\theta\Rightarrow\sin\alpha=\dfrac5{3\sqrt3}$"),
        step("(d)", r"Right-angled trigonometry", ["(M1)","A1"], r"$d=\mathrm{AN}\sin\alpha=\dfrac{9\sqrt3}5\cdot\dfrac5{3\sqrt3}=3$"),
        step("(e)", r"Foot of the perpendicular from A", ["(M1)","(M1)","(A1)"], r"$(7+2t,-1+t,1-2t)$ in $\Pi$: $9t+11=2\Rightarrow t=-1$, foot $(5,-2,3)$"),
        step("(e)", r"Reflect A", ["(M1)"], r"$\mathrm A'=(3,-3,5)$"),
        step("(e)", r"Reflected line (parallel to $L_1$)", ["A1"], r"$\boldsymbol r=\begin{pmatrix}3\\-3\\5\end{pmatrix}+\beta\begin{pmatrix}0\\2\\1\end{pmatrix}$")],
 final=r"(a)(ii) $b\ne11$ &nbsp; (b) $\left(\frac{26}5,-\frac{14}5,\frac{14}5\right)$ &nbsp; (c) $\frac5{3\sqrt3}$ &nbsp; (d) $3$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=19, subtopic="AHL 5.19", difficulty="Hard", pdf_page=15, secondary=["AHL 5.14", "AHL 5.13", "AHL 1.10"],
 statement=r"Consider $y=\tan\left(1-e^{3x}\right)$. The function $f$ is defined by $f(x)=\tan\left(1-e^{3x}\right)$, where $-0.2\le x\le0.2$.",
 parts=[P("(a)", 4, r"Show that $\dfrac{dy}{dx}=-3e^{3x}\left(1+y^2\right)$."),
        P("(b)", 5, r"Show that $\dfrac{d^2y}{dx^2}=-9$, when $x=0$."),
        P("(c)", 2, r"Find the Maclaurin series for $f(x)$, up to and including the term in $x^2$."),
        P("(d)", 3, r"Hence, or otherwise, find $\displaystyle\lim_{x\to0}\frac{\tan\left(1-e^{3x}\right)}x$."),
        P("(e)", 5, r"The answer to part (c) is equal to the first two non-zero terms in the series expansion of $\dfrac x{a+bx}$, where $a,b\in\mathbb{Q}$. Find the value of $a$ and the value of $b$.")],
 steps=[step("(a)", r"Chain rule", ["M1","A1","A1"], r"$\dfrac{dy}{dx}=\sec^2\left(1-e^{3x}\right)\cdot\left(-3e^{3x}\right)$"),
        step("(a)", r"$\sec^2=1+\tan^2$", ["A1","AG"], r"$=-3e^{3x}\left(1+y^2\right)$"),
        step("(b)", r"Product rule and implicit differentiation", ["(M1)","(M1)","A1"], r"$\dfrac{d^2y}{dx^2}=-9e^{3x}(1+y^2)-3e^{3x}\cdot2y\dfrac{dy}{dx}$"),
        step("(b)", r"At $x=0$", ["(A1)","A1","AG"], r"$y=0$, $\dfrac{dy}{dx}=-3$: $\dfrac{d^2y}{dx^2}=-9(1)-0=-9$"),
        step("(c)", r"Maclaurin", ["(M1)","A1"], r"$f(x)\approx-3x-\frac92x^2$"),
        step("(d)", r"Use the series", ["(M1)","A1","A1"], r"$\displaystyle\lim_{x\to0}\left(-3-\tfrac92x\right)=-3$"),
        step("(e)", r"Expand", ["(M1)","A1"], r"$\dfrac x{a+bx}=\dfrac xa\left(1+\dfrac bax\right)^{-1}=\dfrac xa-\dfrac b{a^2}x^2+\dots$"),
        step("(e)", r"Compare coefficients", ["(M1)","A1","A1"], r"$\frac1a=-3\Rightarrow a=-\frac13$; $\ \frac b{a^2}=\frac92\Rightarrow b=\frac12$")],
 final=r"(c) $-3x-\frac92x^2$ &nbsp; (d) $-3$ &nbsp; (e) $a=-\frac13$, $b=\frac12$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
