from common import *
A = dict(year=2025, session="Nov", paper="P1", tz="TZ3", section="A", calculator=False)
B = dict(year=2025, session="Nov", paper="P1", tz="TZ3", section="B", calculator=False)
D = "assets/pages/math-aa/2025-Nov-P1-TZ3_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 1.2", difficulty="Easy", pdf_page=3, parts=[],
 statement=r"The $7$th term of an arithmetic sequence is $6$. The sum of the $6$th term and the $12$th term is $24$. Find the first term and the common difference.",
 steps=[step("", r"Set up equations", ["(M1)","(A1)","(A1)"], r"$u_1+6d=6$ and $(u_1+5d)+(u_1+11d)=24\Rightarrow u_1+8d=12$"),
        step("", r"Solve simultaneously", ["(M1)","A1"], r"$2d=6\Rightarrow d=3$, $u_1=-12$")],
 final=r"$u_1=-12$, $d=3$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 4.6", difficulty="Easy", pdf_page=4,
 statement=r"Events $A$ and $B$ are such that $\mathrm P(A)=\frac12$, $\mathrm P(B)=\frac13$ and $\mathrm P(A\mid B)=\frac14$.",
 parts=[P("(a)", 2, r"Find the probability that both events $A$ and $B$ occur."), P("(b)", 4, r"Find $\mathrm P(A\mid B')$.")],
 steps=[step("(a)", r"Multiplication rule", ["(M1)","A1"], r"$\mathrm P(A\cap B)=\frac14\times\frac13=\frac1{12}$"),
        step("(b)", r"Complement pieces", ["(A1)"], r"$\mathrm P(B')=\frac23$, $\mathrm P(A\cap B')=\frac12-\frac1{12}=\frac5{12}$"),
        step("(b)", r"Conditional probability", ["(M1)","(A1)","A1"], r"$\mathrm P(A\mid B')=\dfrac{5/12}{2/3}=\dfrac58$")],
 final=r"(a) $\frac1{12}$ &nbsp; (b) $\frac58$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=8, subtopic="SL 2.8", difficulty="Medium", pdf_page=5, diagrams=[D+"5.png"], secondary=["SL 2.11"],
 statement=r"The diagram shows the graph of $y=\dfrac{Ax+B}{x-4}$, where $x\in\mathbb{R}$, $x\ne4$ and $A,B\in\mathbb{Z}$. The graph passes through the points $\mathrm P(-10,1)$ and $\mathrm Q(3,-12)$.",
 parts=[P("(a)", 3, r"Determine the value of $A$ and the value of $B$."),
        P("(b)", 5, r"Describe a sequence of transformations that would map the graph of $y=\frac1x$ onto the graph of $y=\dfrac{Ax+B}{x-4}$.")],
 steps=[step("(a)", r"Substitute P and Q", ["(M1)"], r"$-14=-10A+B$ and $12=3A+B$"),
        step("(a)", r"Solve", ["(M1)","A1"], r"$13A=26\Rightarrow A=2$, $B=6$"),
        step("(b)", r"Rewrite", ["(M1)","(A1)"], r"$\dfrac{2x+6}{x-4}=2+\dfrac{14}{x-4}$"),
        step("(b)", r"Asymptotes", ["A1","A1"], r"Vertical asymptote $x=4$ (shift $4$ right); horizontal asymptote $y=2$ (shift $2$ up)"),
        step("(b)", r"Sequence", ["A1"], r"Horizontal translation $4$ units right; vertical stretch with scale factor $14$; then vertical translation $2$ units up.")],
 final=r"(a) $A=2$, $B=6$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 1.7", difficulty="Medium", pdf_page=6, parts=[],
 statement=r"Solve the equation $3\log_8(10x)-\log_4x=1$ for $x>0$.",
 steps=[step("", r"Power rule and change of base", ["(M1)","(M1)","A1"], r"$3\cdot\dfrac{\log_2(10x)}3-\dfrac{\log_2x}2=1\Rightarrow\log_2(10x)-\frac12\log_2x=1$"),
        step("", r"Remove logarithms", ["A1"], r"$\log_2\left(10\sqrt x\right)=1\Rightarrow10\sqrt x=2$"),
        step("", r"Solve", ["A1"], r"$\sqrt x=\frac15\Rightarrow x=\dfrac1{25}$")],
 final=r"$x=\frac1{25}$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=8, subtopic="AHL 2.16", difficulty="Medium", pdf_page=7, diagrams=[D+"7.png"],
 statement=r"The graph of $y=f(x)$ for $-5\le x\le5$ is shown in the diagram. The curve passes through the points $(-4.93,1)$, $(-4.27,-1)$ and $(0.292,-1)$.",
 parts=[P("(a)", 4, r"On a set of axes, (i) sketch the graph $y=f(|x|)$ showing the approximate intercepts with the axes; (ii) sketch the graph $y=|f(x)|$ showing the approximate intercepts with the axes."),
        P("(b)", 4, r"Solve the inequality $|f(x)|\ge\left(f(x)\right)^2$.")],
 steps=[step("(a)(i)", r"Reflect the right half in the $y$-axis", ["M1","A1"], r"Symmetric about the $y$-axis with a cusp on the $y$-axis at about $(0,-1.2)$ and $x$-intercepts near $\pm2$."),
        step("(a)(ii)", r"Reflect negative parts in the $x$-axis", ["M1","A1"], r"Cusps on the $x$-axis near $x=-4.6$ and $x=2$; maximum $(-2.7,3)$; $y$-intercept about $1.2$."),
        step("(b)", r"Need $|f(x)|\le1$", ["(M1)"], r"$|f|\ge f^2\iff|f|\le1\iff-1\le f(x)\le1$"),
        step("(b)", r"Read from the graph", ["(A1)","A1","A1"], r"$-4.93\le x\le-4.27$ or $0.292\le x\le5$")],
 final=r"(b) $-4.93\le x\le-4.27$, $0.292\le x\le5$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="AHL 5.18", difficulty="Hard", pdf_page=9, parts=[],
 statement=r"In this question you may assume the result $\displaystyle\int x\,\mathrm{cosec}^2x\,dx=\ln|\sin x|-x\cot x+c$. Consider the differential equation $x\dfrac{dy}{dx}+3y=\dfrac{\mathrm{cosec}^2x}x$ for $0<x<\pi$. Given that $y=\dfrac8{\pi^2}$ when $x=\dfrac\pi2$, find the particular solution for this differential equation. Express your answer in the form $y=f(x)$.",
 steps=[step("", r"Standard form", ["(A1)"], r"$\dfrac{dy}{dx}+\dfrac3xy=\dfrac{\mathrm{cosec}^2x}{x^2}$"),
        step("", r"Integrating factor", ["(A1)"], r"$e^{\int\frac3x\,dx}=x^3$"),
        step("", r"Multiply and recognise an exact derivative", ["(M1)","(M1)"], r"$\dfrac{d}{dx}\left(x^3y\right)=x\,\mathrm{cosec}^2x$"),
        step("", r"Integrate", ["A1"], r"$x^3y=\ln\sin x-x\cot x+c$"),
        step("", r"Initial condition", ["(M1)","A1"], r"$\dfrac{\pi^3}8\cdot\dfrac8{\pi^2}=0-0+c\Rightarrow c=\pi$, so $y=\dfrac{\pi-x\cot x+\ln\sin x}{x^3}$")],
 final=r"$y=\dfrac{\pi-x\cot x+\ln\sin x}{x^3}$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=8, subtopic="SL 4.7", difficulty="Medium", pdf_page=10,
 statement=r"The discrete random variable $X$ has the following probability distribution: $\mathrm P(X=1)=0.6-2a$, $\mathrm P(X=2)=3a$, $\mathrm P(X=3)=0.4-a$.",
 parts=[P("(a)", 2, r"Find the range of possible values of $a$."), P("(b)", 6, r"In the case where $a=0.2$, determine $\mathrm{Var}(2-X)$.")],
 steps=[step("(a)", r"All probabilities non-negative", ["(M1)","A1"], r"$0.6-2a\ge0$, $3a\ge0$, $0.4-a\ge0\Rightarrow0\le a\le0.3$"),
        step("(b)", r"Variance is unaffected by the shift; the sign squares away", ["R1"], r"$\mathrm{Var}(2-X)=\mathrm{Var}(X)$"),
        step("(b)", r"Distribution $0.2,\,0.6,\,0.2$", ["A1"], r"$\mathrm E(X)=2$ by symmetry"),
        step("(b)", r"$\mathrm E(X^2)$", ["(M1)","(A1)"], r"$0.2+2.4+1.8=4.4$"),
        step("(b)", r"Variance", ["(M1)","A1"], r"$\mathrm{Var}(X)=4.4-4=0.4$")],
 final=r"(a) $0\le a\le0.3$ &nbsp; (b) $0.4$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=9, subtopic="SL 5.8", difficulty="Hard", pdf_page=11, diagrams=[D+"11.png"], secondary=["AHL 3.9", "AHL 5.12"],
 statement=r"Astrid and Bronwyn are on vacation at the beach. Astrid is standing on the beach at point R and sees Bronwyn standing on the promenade at point Q. $\mathrm{PR}=400$ m, $\mathrm{PQ}=1000$ m, $\mathrm{P\hat RX}=\theta$ where $0<\tan\theta\le\frac52$. Astrid walks in a straight line from R with speed $0.8\ \mathrm{m\,s^{-1}}$ until reaching point X on the promenade. She then jogs along the promenade with speed $1.2\ \mathrm{m\,s^{-1}}$. It is given that $\mathrm{RX}=400\sec\theta$ and $\mathrm{XQ}=1000-400\tan\theta$. The time, in seconds, for Astrid to reach Bronwyn is given by $T$.",
 parts=[P("(a)", 2, r"Show that $T=500\sec\theta+\dfrac{2500-1000\tan\theta}3$."),
        P("(b)", 3, r"Find $\dfrac{dT}{d\theta}$."),
        P("(c)", 4, r"Astrid chooses the angle $\theta$ of her walk across the beach to point X in order to reach Bronwyn in the shortest time possible. You may assume that $T$ has exactly one minimum value. Show that in this case $\mathrm{PX}=160\sqrt5$ m.")],
 steps=[step("(a)", r"Time = distance / speed", ["(M1)","A1","AG"], r"$T=\dfrac{400\sec\theta}{0.8}+\dfrac{1000-400\tan\theta}{1.2}=500\sec\theta+\dfrac{2500-1000\tan\theta}3$"),
        step("(b)", r"Differentiate", ["M1","A1","A1"], r"$\dfrac{dT}{d\theta}=500\sec\theta\tan\theta-\dfrac{1000}3\sec^2\theta$"),
        step("(c)", r"Set to zero", ["(M1)","A1"], r"$\sec\theta\left(500\tan\theta-\frac{1000}3\sec\theta\right)=0\Rightarrow500\sin\theta=\frac{1000}3\Rightarrow\sin\theta=\frac23$"),
        step("(c)", r"Find $\tan\theta$", ["A1"], r"$\cos\theta=\frac{\sqrt5}3\Rightarrow\tan\theta=\dfrac2{\sqrt5}$"),
        step("(c)", r"PX", ["A1","AG"], r"$\mathrm{PX}=400\tan\theta=\dfrac{800}{\sqrt5}=160\sqrt5$ m")],
 final=r"(b) $500\sec\theta\tan\theta-\frac{1000}3\sec^2\theta$", ms_notes=r"")

Q9 = problem(**B, qnum=9, marks=15, subtopic="SL 2.6", difficulty="Medium", pdf_page=13, diagrams=[D+"13.png"], secondary=["SL 5.4", "SL 5.11", "SL 2.7"],
 statement=r"Consider the function defined by $f(x)=\frac12x^2+kx+13$, where $x\in\mathbb{R}$ and $k\in\mathbb{Z}^+$.",
 parts=[P("(a)", 2, r"Given that the equation $f(x)=0$ has no real roots, show that the greatest possible value of $k$ is $5$."),
        P("(b)", 3, r"For the remainder of this question, consider the case $k=5$. (i) Write down the equation of the axis of symmetry of the graph of $f$. (ii) Hence, or otherwise, determine the coordinates of the minimum point on the graph of $f$."),
        P("(c)", 5, r"The diagram shows the graph of $f$ and a line $L$ which is normal to the curve at $x=-3$. The shaded area shown is bounded by the curve, the line $L$ and the $y$-axis. Show that the equation of $L$ is given by $y=-\frac12x+1$."),
        P("(d)", 5, r"Hence, find the shaded area.")],
 steps=[step("(a)", r"Negative discriminant", ["A1","M1","AG"], r"$k^2-4\cdot\frac12\cdot13=k^2-26<0\Rightarrow k^2<26$, so the greatest $k\in\mathbb{Z}^+$ is $5$"),
        step("(b)(i)", r"Axis of symmetry", ["A1"], r"$x=-5$"),
        step("(b)(ii)", r"Substitute", ["(M1)","A1"], r"$f(-5)=\frac{25}2-25+13=\frac12$, so $\left(-5,\frac12\right)$"),
        step("(c)", r"Point and gradient", ["A1","A1","A1"], r"$f(-3)=\frac52$; $f'(x)=x+5$, $f'(-3)=2$"),
        step("(c)", r"Normal", ["(M1)","A1","AG"], r"Gradient $-\frac12$: $y-\frac52=-\frac12(x+3)\Rightarrow y=-\frac12x+1$"),
        step("(d)", r"Area between curve and line", ["(M1)","(A1)"], r"$\displaystyle\int_{-3}^0\left(\tfrac12x^2+5x+13-\left(-\tfrac12x+1\right)\right)dx=\int_{-3}^0\left(\tfrac12x^2+\tfrac{11}2x+12\right)dx$"),
        step("(d)", r"Integrate", ["A1"], r"$\left[\dfrac{x^3}6+\dfrac{11x^2}4+12x\right]_{-3}^0$"),
        step("(d)", r"Evaluate", ["(M1)","A1"], r"$0-\left(-\frac92+\frac{99}4-36\right)=\dfrac{63}4$")],
 final=r"(b) $x=-5$; $\left(-5,\frac12\right)$ &nbsp; (d) $\frac{63}4$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=19, subtopic="AHL 3.14", difficulty="Hard", pdf_page=14, secondary=["AHL 3.13", "AHL 3.16", "AHL 3.17"],
 statement=r"The point $\mathrm P(-1,1,-13)$ lies on the line $L_1$. The line $L_1$ has a direction vector $\begin{pmatrix}7\\1\\2\end{pmatrix}$.",
 parts=[P("(a)", 1, r"Write down a vector equation for $L_1$ in the form $\boldsymbol r=\boldsymbol a+\lambda\boldsymbol b$."),
        P("(b)", 2, r"Find a vector equation for line $L_2$ in the form $\boldsymbol s=\boldsymbol c+\mu\boldsymbol d$, given that $L_2$ passes through the points $\mathrm A(2,-4,2)$ and $\mathrm B(7,-6,1)$."),
        P("(c)", 5, r"Show that $L_1$ and $L_2$ are skew."),
        P("(d)", 4, r"The point N lies on $L_2$. Find $\overrightarrow{\mathrm{PN}}\cdot\overrightarrow{\mathrm{AB}}$ in terms of $\mu$."),
        P("(e)", 3, r"Given that N is the point on $L_2$ that lies closest to P, find the coordinates of N."),
        P("(f)", 4, r"Point O denotes the origin $(0,0,0)$. Find the equation of the plane containing points O, P and N, giving your answer in the form $\alpha x+\beta y+\gamma z=\delta$, where $\alpha,\beta,\gamma,\delta\in\mathbb{Z}$.")],
 steps=[step("(a)", r"Vector equation", ["A1"], r"$\boldsymbol r=\begin{pmatrix}-1\\1\\-13\end{pmatrix}+\lambda\begin{pmatrix}7\\1\\2\end{pmatrix}$"),
        step("(b)", r"Direction $\overrightarrow{\mathrm{AB}}$", ["(A1)","A1"], r"$\boldsymbol s=\begin{pmatrix}2\\-4\\2\end{pmatrix}+\mu\begin{pmatrix}5\\-2\\-1\end{pmatrix}$"),
        step("(c)", r"Not parallel", ["A1"], r"$(5,-2,-1)\ne k(7,1,2)$"),
        step("(c)", r"Equate two components and solve", ["M1","M1","A1"], r"$7\lambda-5\mu=3$, $\lambda+2\mu=-5\Rightarrow\lambda=-1$, $\mu=-2$"),
        step("(c)", r"Check the third component", ["R1","AG"], r"$-13+2(-1)=-15\ne2-(-2)=4$, so the lines do not intersect: skew"),
        step("(d)", r"$\overrightarrow{\mathrm{PN}}$", ["(M1)","A1"], r"$\overrightarrow{\mathrm{PN}}=(3+5\mu,\,-5-2\mu,\,15-\mu)$"),
        step("(d)", r"Scalar product with $(5,-2,-1)$", ["(M1)","A1"], r"$15+25\mu+10+4\mu-15+\mu=10+30\mu$"),
        step("(e)", r"Perpendicular", ["(M1)","A1","A1"], r"$10+30\mu=0\Rightarrow\mu=-\frac13$, so $\mathrm N\left(\frac13,-\frac{10}3,\frac73\right)$"),
        step("(f)", r"Normal from a cross product", ["(A1)","(M1)","A1"], r"$(-1,1,-13)\times(1,-10,7)=(-123,-6,9)$"),
        step("(f)", r"Plane through O", ["A1"], r"$-123x-6y+9z=0$ (equivalently $41x+2y-3z=0$)")],
 final=r"(d) $10+30\mu$ &nbsp; (e) $\left(\frac13,-\frac{10}3,\frac73\right)$ &nbsp; (f) $41x+2y-3z=0$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="AHL 1.14", difficulty="Hard", pdf_page=15, secondary=["AHL 1.13", "SL 1.9", "AHL 3.10"],
 statement=r"",
 parts=[P("(a)", 6, r"It is given that $w=1+i\sqrt3$. (i) Express $w$ in the form $w=re^{i\alpha}$, where $r>0$ and $-\pi<\alpha\le\pi$. (ii) Show that $\left(1+i\sqrt3\right)^8+\left(1-i\sqrt3\right)^8=-256$."),
        P("(b)", 3, r"It is given that $(1+i\tan\theta)^n\equiv\dfrac{\cos n\theta+i\sin n\theta}{\cos^n\theta}$ for $\cos\theta\ne0$, $n\in\mathbb{Z}^+$. Show that $(1+i\tan\theta)^4+(1-i\tan\theta)^4\equiv\dfrac{2\cos4\theta}{\cos^4\theta}$."),
        P("(c)", 4, r"Hence, determine the four roots of the equation $(1+z)^4+(1-z)^4=0$, giving your answers in the form $z=i\tan\left(\frac{k\pi}8\right)$, where $k\in\mathbb{Z}^+$."),
        P("(d)", 7, r"By considering the binomial expansion of $(1+z)^4+(1-z)^4$, show that $\tan\dfrac\pi8=\sqrt{3-2\sqrt2}$.")],
 steps=[step("(a)(i)", r"Modulus and argument", ["A1","A1"], r"$w=2e^{i\frac\pi3}$"),
        step("(a)(ii)", r"De Moivre", ["M1","A1","A1"], r"$\left(1\pm i\sqrt3\right)^8=2^8e^{\pm i\frac{8\pi}3}=256\left(-\frac12\pm\frac{\sqrt3}2i\right)$"),
        step("(a)(ii)", r"Add", ["A1","AG"], r"$256\left(-\frac12\right)\cdot2=-256$"),
        step("(b)", r"Use $1-i\tan\theta=1+i\tan(-\theta)$", ["(M1)","(A1)"], r"$\dfrac{\cos4\theta+i\sin4\theta}{\cos^4\theta}+\dfrac{\cos(-4\theta)+i\sin(-4\theta)}{\cos^4(-\theta)}$"),
        step("(b)", r"Simplify", ["A1","AG"], r"$=\dfrac{\cos4\theta+i\sin4\theta+\cos4\theta-i\sin4\theta}{\cos^4\theta}=\dfrac{2\cos4\theta}{\cos^4\theta}$"),
        step("(c)", r"Let $z=i\tan\theta$; need $\cos4\theta=0$", ["(M1)","(A1)"], r"$4\theta=\frac\pi2,\frac{3\pi}2,\frac{5\pi}2,\frac{7\pi}2$"),
        step("(c)", r"Roots", ["A1","A1"], r"$z=i\tan\frac{k\pi}8$, $k=1,3,5,7$"),
        step("(d)", r"Binomial expansion", ["(M1)","A1"], r"$(1+z)^4+(1-z)^4=2+12z^2+2z^4$"),
        step("(d)", r"Solve for $z^2$", ["(M1)","A1"], r"$z^4+6z^2+1=0\Rightarrow z^2=-3\pm2\sqrt2$"),
        step("(d)", r"Substitute $z=i\tan\frac\pi8$", ["A1","A1"], r"$-\tan^2\frac\pi8=-3\pm2\sqrt2\Rightarrow\tan\frac\pi8=\pm\sqrt{3\mp2\sqrt2}$"),
        step("(d)", r"Choose the root", ["R1","AG"], r"$\tan\frac\pi8$ is the smallest positive value, so $\tan\frac\pi8=\sqrt{3-2\sqrt2}$")],
 final=r"(a)(i) $2e^{i\pi/3}$ &nbsp; (c) $z=i\tan\frac{k\pi}8$, $k=1,3,5,7$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11]
