from common import *
A = dict(year=2023, session="Nov", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2023, session="Nov", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2023-Nov-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.1", difficulty="Easy", pdf_page=4, secondary=["SL 3.2"], diagrams=[D + "4.png"],
 statement=r"The diagram shows a pyramid with vertex $\mathrm V$ and rectangular base $\mathrm{OABC}$. Point $\mathrm B$ has coordinates $(6,8,0)$, point $\mathrm C$ has coordinates $(6,0,0)$ and point $\mathrm V$ has coordinates $(3,4,9)$.",
 parts=[P("(a)", 2, r"Find $\mathrm{BV}$."), P("(b)", 4, r"Find the size of $\mathrm B\hat{\mathrm V}\mathrm C$.")],
 steps=[
  step("(a)", r"Distance formula", ["(M1)", "A1"], r"$\mathrm{BV}=\sqrt{(6-3)^2+(8-4)^2+(0-9)^2}=\sqrt{106}=10.3$"),
  step("(b)", r"Side lengths", ["(A1)"], r"By symmetry $\mathrm{VC}=\sqrt{106}$, and $\mathrm{BC}=8$."),
  step("(b)", r"Cosine rule", ["(M1)", "(A1)", "A1"], r"$\cos\mathrm B\hat{\mathrm V}\mathrm C=\dfrac{106+106-64}{2(106)}=\dfrac{148}{212}$, so $\mathrm B\hat{\mathrm V}\mathrm C=0.798$ rad $(45.7^\circ)$."),
 ],
 final=r"(a) $10.3$; (b) $0.798$ rad ($45.7^\circ$)", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 2.11", difficulty="Easy", pdf_page=5, secondary=["SL 2.9"], diagrams=[D + "5.png"],
 statement=r"Consider the function $f(x)=\mathrm e^x-3x-4$." "\n\n" r"The function $g$ is defined by $g(x)=\mathrm e^{2x}-6x-7$.",
 parts=[P("(a)", 3, r"On the axes provided, sketch the graph of $f$ for $-4\le x\le3$."),
        P("(b)", 2, r"The graph of $g$ is obtained from the graph of $f$ by a horizontal stretch with scale factor $k$, followed by a vertical translation of $c$ units. Find the value of $k$ and the value of $c$.")],
 steps=[
  step("(a)", r"Sketch", ["A1", "A1", "A1"], r"The roots are at $x\approx-1.24$ and $x\approx2.42$, and the $y$-intercept is $-3$. The local minimum is at $(\ln3,\,-1-3\ln3)\approx(1.10,\,-4.30)$. The endpoints are $(-4,\,8.02)$ and $(3,\,7.09)$."),
  step("(b)", r"Horizontal stretch then translation", ["A1", "A1"], r"$f(2x)=\mathrm e^{2x}-6x-4$, so $k=\dfrac12$. Then $g(x)=f(2x)-3$, so $c=-3$."),
 ],
 final=r"(b) $k=\frac12,\ c=-3$", ms_notes=r"A horizontal stretch with scale factor $\frac12$ replaces $x$ with $2x$.")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 3.4", difficulty="Medium", pdf_page=7, diagrams=[D + "7.png"],
 statement=r"A company is designing a new logo in the shape of a letter \"C\". The letter \"C\" is formed between two circles with centre $\mathrm O$. The point $\mathrm A$ lies on the circumference of the inner circle with radius $r$ cm, where $r<10$. The point $\mathrm B$ lies on the circumference of the outer circle with radius $10$ cm. The reflex angle $\mathrm A\hat{\mathrm O}\mathrm B$ is $5.2$ radians. The letter \"C\" is the shaded area in the diagram.",
 parts=[P("(a)", 2, r"Show that the area of the \"C\" is given by $260-2.6r^2$."),
        P("(b)", 5, r"The area of the \"C\" is $64\text{ cm}^2$. (i) Find the value of $r$. (ii) Find the perimeter of the \"C\".")],
 steps=[
  step("(a)", r"Difference of sectors", ["M1", "A1"], r"$\text{area}=\tfrac12(5.2)(10^2)-\tfrac12(5.2)r^2=260-2.6r^2$"),
  step("(b)", r"(i) Solve", ["(M1)", "A1"], r"$260-2.6r^2=64$, so $r^2=\dfrac{196}{2.6}$ and $r=8.68$ cm."),
  step("(b)", r"(ii) Perimeter", ["(A1)", "(M1)", "A1"], r"Two arcs plus two straight ends: $10(5.2)+8.68\ldots(5.2)+2(10-8.68\ldots)=99.8$ cm"),
 ],
 final=r"(b)(i) $8.68$ cm; (ii) $99.8$ cm", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 5.9", difficulty="Medium", pdf_page=9,
 statement=r"A particle moves along a straight line. Its displacement, $s$ metres, from a fixed point $\mathrm O$ after time $t$ seconds is given by $s(t)=4.3\sin\left(\sqrt{3t+5}\right)$, where $0\le t\le10$. The particle first comes to rest after $q$ seconds.",
 parts=[P("(a)", 2, r"Find the value of $q$."),
        P("(b)", 3, r"Find the total distance that the particle travels in the first $q$ seconds.")],
 steps=[
  step("(a)", r"Velocity zero", ["(M1)", "A1"], r"The particle is at rest when $s'(t)=0$, which is the first turning point of $s$: $q=5.74$ s.", gdc=r"Graph $s$ and use the minimum function."),
  step("(b)", r"Distance", ["(M1)", "(A1)", "A1"], r"The particle does not change direction on $0<t<q$, so the distance is $|s(q)-s(0)|=\displaystyle\int_0^{q}|s'(t)|\,\mathrm dt=7.68$ m."),
 ],
 final=r"(a) $5.74$ s; (b) $7.68$ m", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 4.7", difficulty="Medium", pdf_page=10,
 statement=r"The following table shows the probability distribution of a discrete random variable $X$, where $a,k\in\mathbb R^+$." "\n\n" "| $x$ | $1$ | $2$ | $3$ | $4$ |\n|:-:|:-:|:-:|:-:|:-:|\n| $\\mathrm P(X=x)$ | $k$ | $k^2$ | $a$ | $k^3$ |" "\n\n" r"Given that $\mathrm E(X)=2.3$, find the value of $a$.",
 parts=[P("", 5, r"Find the value of $a$.")],
 steps=[
  step("", r"Two equations", ["(A1)", "(A1)"], r"$k+2k^2+3a+4k^3=2.3$ and $k+k^2+a+k^3=1$"),
  step("", r"Eliminate $a$", ["(M1)", "(M1)"], r"$a=1-k-k^2-k^3$, which leads to $k^3-k^2-2k+0.7=0$.", gdc=r"Solve the cubic with the polynomial solver and choose the root with $0<k<1$."),
  step("", r"Solve", ["A1"], r"$k=0.315870\ldots$, so $a=0.553$."),
 ],
 final=r"$a=0.553$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="SL 4.8", difficulty="Easy", pdf_page=11, secondary=["SL 4.7"],
 statement=r"The random variable $X$ is such that $X\sim\mathrm B(25,p)$ and $\mathrm{Var}(X)=5.75$." "\n\n" r"The random variable $Y$ is such that $Y=1-2X$.",
 parts=[P("(a)", 3, r"Find the possible values of $p$."), P("(b)", 2, r"Find $\mathrm{Var}(Y)$.")],
 steps=[
  step("(a)", r"Binomial variance", ["(A1)", "A1", "A1"], r"$25p(1-p)=5.75$, so $p=0.641$ or $p=0.359$ $\left(=\frac{5\pm\sqrt2}{10}\right)$."),
  step("(b)", r"Linear transformation", ["(A1)", "A1"], r"$\mathrm{Var}(Y)=(-2)^2\,\mathrm{Var}(X)=4(5.75)=23$"),
 ],
 final=r"(a) $0.641$ or $0.359$; (b) $23$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 1.10", difficulty="Easy", pdf_page=12,
 statement=r"A junior baseball team consists of six boys and three girls. The team members are to be placed in a line to have their photograph taken.",
 parts=[P("(a)", 3, r"In how many ways can the team members be placed if (i) there are no restrictions; (ii) the girls must be placed next to each other?"),
        P("(b)", 3, r"Five members of the team are selected to attend a baseball summer camp. Find the number of possible selections that contain at least two girls.")],
 steps=[
  step("(a)", r"(i) All arrangements", ["A1"], r"$9!=362\,880$"),
  step("(a)", r"(ii) Girls as a block", ["(M1)", "A1"], r"$7!\times3!=30\,240$"),
  step("(b)", r"Two cases", ["(M1)", "(A1)", "A1"], r"Exactly $2$ girls: $\binom32\binom63=60$. Exactly $3$ girls: $\binom33\binom62=15$. Total $75$."),
 ],
 final=r"(a) $362\,880$; $30\,240$; (b) $75$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=9, subtopic="AHL 3.16", difficulty="Medium", pdf_page=13, secondary=["SL 5.8"],
 statement=r"Three points are given by $\mathrm A(0,p,2)$, $\mathrm B(1,1,1)$ and $\mathrm C(p,0,4)$, where $p$ is a positive constant.",
 parts=[P("(a)", 4, r"Show that $\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AC}}=\begin{pmatrix}2-3p\\-2-p\\p^2-2p\end{pmatrix}$."),
        P("(b)", 3, r"Hence, find the smallest possible value of $\left|\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AC}}\right|^2$."),
        P("(c)", 2, r"Hence, find the smallest possible area of triangle $\mathrm{ABC}$.")],
 steps=[
  step("(a)", r"Vectors", ["A1", "A1"], r"$\overrightarrow{\mathrm{AB}}=\begin{pmatrix}1\\1-p\\-1\end{pmatrix}$ and $\overrightarrow{\mathrm{AC}}=\begin{pmatrix}p\\-p\\2\end{pmatrix}$"),
  step("(a)", r"Cross product", ["M1", "A1"], r"$\begin{pmatrix}2(1-p)-p\\-(2+p)\\-p-p(1-p)\end{pmatrix}=\begin{pmatrix}2-3p\\-2-p\\p^2-2p\end{pmatrix}$"),
  step("(b)", r"Square of the magnitude", ["(A1)", "(M1)", "A1"], r"$(2-3p)^2+(2+p)^2+(p^2-2p)^2=p^4-4p^3+14p^2-8p+8$. Its minimum is $6.75$ (at $p=0.326$).", gdc=r"Graph the quartic for $p>0$ and use the minimum function."),
  step("(c)", r"Area", ["(M1)", "A1"], r"$\text{area}=\tfrac12\sqrt{6.75257\ldots}=1.30$"),
 ],
 final=r"(b) $6.75$; (c) $1.30$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=9, subtopic="AHL 5.17", difficulty="Medium", pdf_page=14,
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{4-y}{10}$, where $y=2$ when $x=0$.",
 parts=[P("(a)", 3, r"Use Euler's method with a step size of $0.1$ to find an approximation for $y$ when $x=0.5$. Give your answer correct to four significant figures."),
        P("(b)", 5, r"By solving the differential equation, show that $y=4-2\mathrm e^{-x/10}$."),
        P("(c)", 1, r"Find the absolute value of the error in your approximation in part (a).")],
 steps=[
  step("(a)", r"Euler iteration", ["(M1)", "(A1)", "A1"], r"$y_{n+1}=y_n+0.1\cdot\dfrac{4-y_n}{10}$: $2.02,\ 2.0398,\ 2.05940,\ 2.07880,\ 2.09801$. So $y(0.5)\approx2.098$."),
  step("(b)", r"Separate variables", ["M1", "A1"], r"$\displaystyle\int\frac{\mathrm dy}{4-y}=\int\frac{\mathrm dx}{10}$, so $-\ln|4-y|=\dfrac{x}{10}+c$."),
  step("(b)", r"Initial condition", ["M1", "A1", "A1"], r"At $x=0$, $y=2$, so $c=-\ln2$. Then $\ln\dfrac{4-y}{2}=-\dfrac{x}{10}$, so $4-y=2\mathrm e^{-x/10}$ and $y=4-2\mathrm e^{-x/10}$."),
  step("(c)", r"Error", ["A1"], r"$\left|2.09801\ldots-\left(4-2\mathrm e^{-0.05}\right)\right|=0.000479$"),
 ],
 final=r"(a) $2.098$; (c) $4.79\times10^{-4}$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 4.12", difficulty="Medium", pdf_page=15, secondary=["SL 4.9", "SL 4.8", "SL 4.11"],
 statement=r"A farmer is growing a field of wheat plants. The height, $H$ cm, of each plant can be modelled by a normal distribution with mean $\mu$ and standard deviation $\sigma$. It is known that $\mathrm P(H<94.6)=0.288$ and $\mathrm P(H>98.1)=0.434$." "\n\n" r"The farmer measures $100$ randomly selected plants. Any plant with a height greater than $98.1$ cm is considered ready to harvest. Heights of plants are independent of each other." "\n\n" r"In another field, the farmer is growing the same variety of wheat, but is using a different fertilizer. The heights of these plants, $F$ cm, are normally distributed with mean $98.6$ and standard deviation $d$. The farmer finds the interquartile range to be $4.82$ cm.",
 parts=[P("(a)", 2, r"Find the probability that the height of a randomly selected plant is between $94.6$ cm and $98.1$ cm."),
        P("(b)", 5, r"Find the value of $\mu$ and the value of $\sigma$."),
        P("(c)", 6, r"(i) Find the probability that exactly $34$ plants are ready to harvest. (ii) Given that fewer than $49$ plants are ready to harvest, find the probability that exactly $34$ plants are ready to harvest."),
        P("(d)", 3, r"Find the value of $d$.")],
 steps=[
  step("(a)", r"Complement", ["(M1)", "A1"], r"$1-0.288-0.434=0.278$"),
  step("(b)", r"Two $z$-equations", ["(M1)", "(A1)", "(M1)"], r"$\mu+\sigma\,\Phi^{-1}(0.288)=94.6$ and $\mu+\sigma\,\Phi^{-1}(0.566)=98.1$"),
  step("(b)", r"Solve", ["A1", "A1"], r"$\mu=97.3$ and $\sigma=4.82$"),
  step("(c)", r"(i) Binomial", ["(M1)", "A1"], r"$X\sim\mathrm B(100,\,0.434)$, so $\mathrm P(X=34)=0.0133$."),
  step("(c)", r"(ii) Conditional probability", ["(A1)", "(M1)", "(A1)", "A1"], r"$\mathrm P(X=34\mid X<49)=\dfrac{\mathrm P(X=34)}{\mathrm P(X\le48)}=\dfrac{0.0133198\ldots}{0.848218\ldots}=0.0157$"),
  step("(d)", r"Quartiles", ["(A1)", "(M1)", "A1"], r"$Q_3=98.6+2.41=101.01$, with $\mathrm P(F<101.01)=0.75$. So $d=\dfrac{2.41}{\Phi^{-1}(0.75)}=3.57$."),
 ],
 final=r"(a) $0.278$; (b) $\mu=97.3,\ \sigma=4.82$; (c) $0.0133$, $0.0157$; (d) $3.57$", ms_notes=r"\"Fewer than $49$\" means $X\le48$.")

Q11 = problem(**B, qnum=11, marks=19, subtopic="SL 2.8", difficulty="Medium", pdf_page=16, secondary=["SL 2.10", "SL 5.8"],
 statement=r"Consider the function defined by $f(x)=\dfrac{x^2-14x+24}{2x+6}$, where $x\in\mathbb R$, $x\neq-3$." "\n\n" r"The graph of $f$ also has an oblique asymptote of the form $y=ax+b$, where $a,b\in\mathbb Q$.",
 parts=[P("(a)", 1, r"State the equation of the vertical asymptote on the graph of $f$."),
        P("(b)", 2, r"Find the coordinates of the points where the graph of $f$ crosses the $x$-axis."),
        P("(c)", 4, r"Find the value of $a$ and the value of $b$."),
        P("(d)", 4, r"Sketch the graph of $f$ for $-50\le x\le50$, showing clearly the asymptotes and any intersections with the axes."),
        P("(e)", 4, r"Find the range of $f$."),
        P("(f)", 4, r"Solve the inequality $f(x)>x$.")],
 steps=[
  step("(a)", r"Vertical asymptote", ["A1"], r"$x=-3$"),
  step("(b)", r"Roots", ["A1", "A1"], r"$x^2-14x+24=(x-2)(x-12)$, giving $(2,0)$ and $(12,0)$."),
  step("(c)", r"Polynomial division", ["A1", "(M1)", "(A1)", "A1"], r"$\dfrac{x^2-14x+24}{2x+6}=\dfrac12x-\dfrac{17}{2}+\dfrac{75}{2x+6}$, so $a=\dfrac12$ and $b=-\dfrac{17}{2}$."),
  step("(d)", r"Sketch", ["A1", "A1", "A1", "A1"], r"Two branches with asymptotes $x=-3$ and $y=\frac12x-\frac{17}{2}$. The right branch passes through $(0,4)$, $(2,0)$ and $(12,0)$, with a local minimum near $(5.66,-1.34)$. The left branch has a local maximum near $(-11.66,-18.66)$."),
  step("(e)", r"Turning values", ["(A1)", "(M1)", "A1", "A1"], r"The stationary values are $-10\pm5\sqrt3$, that is $-18.66$ and $-1.34$. So the range is $y\le-18.7$ or $y\ge-1.34$.", gdc=r"Use the maximum and minimum functions on the two branches."),
  step("(f)", r"Critical values", ["(A1)", "(M1)", "A1", "A1"], r"$f(x)=x$ at $x=-10\pm2\sqrt{31}$, that is $-21.1$ and $1.14$. With the asymptote at $x=-3$, the solution is $x<-21.1$ or $-3<x<1.14$."),
 ],
 final=r"(a) $x=-3$; (b) $(2,0),(12,0)$; (c) $a=\frac12,\ b=-\frac{17}{2}$; (e) $y\le-18.7$ or $y\ge-1.34$; (f) $x<-21.1$ or $-3<x<1.14$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=18, subtopic="AHL 3.18", difficulty="Medium", pdf_page=17, secondary=["AHL 3.15", "AHL 3.17"],
 statement=r"Line $L$ is given by the vector equation $\boldsymbol r_1=\begin{pmatrix}1\\2\\-3\end{pmatrix}+s\begin{pmatrix}2\\3\\6\end{pmatrix}$, where $s\in\mathbb R$." "\n\n" r"Line $M$ is given by the vector equation $\boldsymbol r_2=\begin{pmatrix}9\\9\\11\end{pmatrix}+t\begin{pmatrix}4\\1\\2\end{pmatrix}$, where $t\in\mathbb R$." "\n\n" r"Point $\mathrm B$ has position vector $\begin{pmatrix}-3\\12\\2\end{pmatrix}$. A line through $\mathrm B$ perpendicular to the plane $\Pi$ (given in part (b)) intersects $\Pi$ at point $\mathrm C$.",
 parts=[P("(a)", 5, r"Show that lines $L$ and $M$ intersect at a point $\mathrm A$ and find the position vector of $\mathrm A$."),
        P("(b)", 3, r"Verify that the lines $L$ and $M$ both lie in the plane $\Pi$ given by $\boldsymbol r\cdot\begin{pmatrix}0\\2\\-1\end{pmatrix}=7$."),
        P("(c)", 7, r"(i) Find the position vector of $\mathrm C$. (ii) Hence, find $\left|\overrightarrow{\mathrm{BC}}\right|$."),
        P("(d)", 3, r"Find the reflection of the point $\mathrm B$ in the plane $\Pi$.")],
 steps=[
  step("(a)", r"Equate components", ["(M1)"], r"$1+2s=9+4t$, $2+3s=9+t$, $-3+6s=11+2t$"),
  step("(a)", r"Solve and check", ["(M1)", "A1", "R1"], r"The first two give $s=2$ and $t=-1$. Check the third: $-3+12=9=11-2$ ✓, so the lines intersect."),
  step("(a)", r"Point", ["A1"], r"$\overrightarrow{\mathrm{OA}}=\begin{pmatrix}5\\8\\9\end{pmatrix}$"),
  step("(b)", r"Substitute both lines", ["(M1)", "A1", "A1"], r"$L$: $2(2+3s)-(-3+6s)=7$ ✓ for all $s$. $M$: $2(9+t)-(11+2t)=7$ ✓ for all $t$."),
  step("(c)", r"(i) Normal line through $\mathrm B$", ["(A1)", "(M1)"], r"$\boldsymbol r=\begin{pmatrix}-3\\12\\2\end{pmatrix}+\lambda\begin{pmatrix}0\\2\\-1\end{pmatrix}$"),
  step("(c)", r"(i) Intersect $\Pi$", ["(M1)", "A1", "A1"], r"$2(12+2\lambda)-(2-\lambda)=7$, so $22+5\lambda=7$ and $\lambda=-3$. Then $\overrightarrow{\mathrm{OC}}=\begin{pmatrix}-3\\6\\5\end{pmatrix}$."),
  step("(c)", r"(ii) Length", ["(M1)", "A1"], r"$\overrightarrow{\mathrm{BC}}=\begin{pmatrix}0\\-6\\3\end{pmatrix}$, so $\left|\overrightarrow{\mathrm{BC}}\right|=\sqrt{45}=3\sqrt5\approx6.71$."),
  step("(d)", r"Double the parameter", ["(M1)", "(A1)", "A1"], r"Use $\lambda=-6$: $\mathrm B'=\begin{pmatrix}-3\\12\\2\end{pmatrix}-6\begin{pmatrix}0\\2\\-1\end{pmatrix}=\begin{pmatrix}-3\\0\\8\end{pmatrix}$, so $\mathrm B'(-3,0,8)$."),
 ],
 final=r"(a) $(5,8,9)$; (c) $(-3,6,5)$, $3\sqrt5$; (d) $(-3,0,8)$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
