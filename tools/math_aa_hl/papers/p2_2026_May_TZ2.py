from common import *
A = dict(year=2026, session="May", paper="P2", tz="TZ2", section="A", calculator=True)
B = dict(year=2026, session="May", paper="P2", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2026-May-P2-TZ2_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 4.3", difficulty="Easy", pdf_page=3, secondary=["SL 4.2"], diagrams=[D + "4.png"],
 statement=r"The following table shows the number of books read by a group of students at a certain school in a month." "\n\n"
 r"| Books read | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |" "\n" r"|---|---|---|---|---|---|---|---|---|" "\n" r"| Frequency | $3$ | $8$ | $12$ | $15$ | $10$ | $7$ | $4$ | $1$ |",
 parts=[P("(a)", 1, r"Write down the mode."),
        P("(b)(i)", 1, r"Find the mean."),
        P("(b)(ii)", 1, r"Find the median."),
        P("(b)(iii)", 1, r"Find the standard deviation."),
        P("(c)", 2, r"Draw a box and whisker diagram that represents the number of books read on the scale shown.")],
 steps=[
  step("(a)", r"Highest frequency", ["A1"], r"Mode $=3$"),
  step("(b)(i)", r"Mean", ["A1"], r"$\dfrac{183}{60}=3.05$"),
  step("(b)(ii)", r"Median", ["A1"], r"The $30$th and $31$st values are both $3$, so the median is $3$."),
  step("(b)(iii)", r"Standard deviation", ["A1"], r"$\sigma=1.63732\ldots\approx1.64$", gdc=r"Use one-variable statistics with the frequency list."),
  step("(c)", r"Five-number summary", ["A1", "A1"], r"Minimum $0$, $Q_1=2$, median $3$, $Q_3=4$, maximum $7$: draw the box from $2$ to $4$ with the median line at $3$, and whiskers to $0$ and $7$."),
 ],
 final=r"(a) $3$; (b) mean $3.05$, median $3$, s.d. $1.64$; (c) box plot $0,2,3,4,7$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 5.8", difficulty="Easy", pdf_page=5, secondary=["SL 3.1"],
 statement=r"A closed cylindrical container has base radius $r$ cm and height $h$ cm. The container has a volume of $500\text{ cm}^3$." "\n\n" r"Let the total external surface area of the cylinder be $A\text{ cm}^2$.",
 parts=[P("(a)", 1, r"Show that $h=\dfrac{500}{\pi r^2}$."),
        P("(b)", 2, r"Show that $A=2\pi r^2+\dfrac{1000}{r}$."),
        P("(c)(i)", 2, r"By using a graph, or otherwise, find the minimum value of $A$."),
        P("(c)(ii)", 1, r"Write down the corresponding value of $r$.")],
 steps=[
  step("(a)", r"Volume", ["A1"], r"$\pi r^2h=500\Rightarrow h=\dfrac{500}{\pi r^2}$"),
  step("(b)", r"Surface area", ["A1", "A1"], r"$A=2\pi r^2+2\pi rh=2\pi r^2+2\pi r\cdot\dfrac{500}{\pi r^2}=2\pi r^2+\dfrac{1000}{r}$"),
  step("(c)(i)", r"Minimum", ["(M1)", "A1"], r"$A'(r)=4\pi r-\dfrac{1000}{r^2}=0\Rightarrow r^3=\dfrac{250}{\pi}$, giving $A_{\min}=348.734\ldots\approx349\text{ cm}^2$."),
  step("(c)(ii)", r"Radius", ["A1"], r"$r=4.30127\ldots\approx4.30$ cm"),
 ],
 final=r"(c)(i) $349\text{ cm}^2$; (c)(ii) $r=4.30$ cm", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 5.9", difficulty="Easy", pdf_page=6,
 statement=r"The velocity, $v\text{ m s}^{-1}$, of a particle at time $t$ seconds is given by $v=10\left(\dfrac{t^2}{5}-\mathrm e^{-0.2t}\right)$ for $t\ge0$.",
 parts=[P("(a)", 1, r"Find the initial velocity of the particle."),
        P("(b)", 2, r"Find the distance travelled by the particle in the first five seconds."),
        P("(c)", 2, r"Find the time when the acceleration of the particle is $19.3\text{ m s}^{-2}$.")],
 steps=[
  step("(a)", r"At $t=0$", ["A1"], r"$v(0)=-10\text{ m s}^{-1}$"),
  step("(b)", r"Integrate the speed", ["(M1)", "A1"], r"$\displaystyle\int_0^5|v(t)|\,\mathrm dt=74.2121\ldots\approx74.2$ m"),
  step("(c)", r"Acceleration", ["(M1)", "A1"], r"$\dfrac{\mathrm dv}{\mathrm dt}=10\left(\dfrac{2t}{5}+0.2\mathrm e^{-0.2t}\right)=19.3\Rightarrow t=4.62680\ldots\approx4.63$ s"),
 ],
 final=r"(a) $-10\text{ m s}^{-1}$; (b) $74.2$ m; (c) $4.63$ s", ms_notes=r"The velocity changes sign, so integrate $|v|$ for distance.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 4.8", difficulty="Medium", pdf_page=7, secondary=["SL 4.6"],
 statement=r"Consider a binomial random variable, $X$, such that $X\sim\mathrm B(15,\,p)$, where $p\ne0$." "\n\n" r"The mean of the distribution is three times as large as the standard deviation.",
 parts=[P("(a)", 3, r"Find $p$."),
        P("(b)", 3, r"Find $\mathrm P(X=9\mid X>6)$.")],
 steps=[
  step("(a)", r"Equation", ["(A1)", "(M1)"], r"$15p=3\sqrt{15p(1-p)}\Rightarrow225p^2=135p(1-p)\Rightarrow225p=135-135p$"),
  step("(a)", r"Solve", ["A1"], r"$p=\dfrac{135}{360}=\dfrac38=0.375$"),
  step("(b)", r"Conditional probability", ["(M1)", "(A1)", "A1"], r"$\dfrac{\mathrm P(X=9)}{\mathrm P(X\ge7)}=\dfrac{0.0437487\ldots}{0.314775\ldots}=0.138984\ldots\approx0.139$"),
 ],
 final=r"(a) $p=\frac38$; (b) $0.139$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="AHL 5.16", difficulty="Medium", pdf_page=8,
 statement=r"Part of the curve of $y=\dfrac{20}{x+1}$ between point $\mathrm A(1,\,10)$ and point $\mathrm B(4,\,4)$ is rotated $360^\circ$ about the $y$-axis to form a solid of revolution.",
 parts=[P("", 5, r"Find the volume of the solid formed.")],
 steps=[
  step("", r"Express $x$ in terms of $y$", ["(M1)", "(A1)"], r"$x=\dfrac{20}{y}-1$"),
  step("", r"Volume integral", ["(M1)", "(A1)"], r"$V=\pi\displaystyle\int_4^{10}\left(\frac{20}{y}-1\right)^2\mathrm dy=\pi\int_4^{10}\left(\frac{400}{y^2}-\frac{40}{y}+1\right)\mathrm dy$"),
  step("", r"Evaluate", ["A1"], r"$V=92.2006\ldots\approx92.2$ $\left(=2\pi\left(33-20\ln\frac52\right)\right)$"),
 ],
 final=r"$92.2$ cubic units", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="AHL 4.14", difficulty="Medium", pdf_page=9,
 statement=r"A continuous random variable $X$ has a probability density function given by" "\n\n" r"$$f(x)=\begin{cases}\dfrac{1-\cos2x}{a}, & 0\le x\le\pi\\ 0, & \text{otherwise}\end{cases}\quad\text{where }a>0.$$",
 parts=[P("(a)", 2, r"Find the exact value of $a$."),
        P("(b)", 3, r"Find $\mathrm{Var}(X)$.")],
 steps=[
  step("(a)", r"Total probability", ["(M1)", "A1"], r"$\displaystyle\int_0^\pi(1-\cos2x)\,\mathrm dx=\Big[x-\tfrac12\sin2x\Big]_0^\pi=\pi=a$"),
  step("(b)", r"Mean by symmetry", ["(A1)"], r"$f$ is symmetric about $x=\frac{\pi}{2}$, so $\mathrm E(X)=\dfrac{\pi}{2}$."),
  step("(b)", r"Variance", ["(M1)", "A1"], r"$\mathrm{Var}(X)=\displaystyle\int_0^\pi x^2\cdot\frac{1-\cos2x}{\pi}\,\mathrm dx-\left(\frac{\pi}{2}\right)^2=0.322467\ldots\approx0.322$"),
 ],
 final=r"(a) $a=\pi$; (b) $0.322$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 1.16", difficulty="Medium", pdf_page=10, secondary=["AHL 3.18"],
 statement=r"Consider the following system of linear equations" "\n\n" r"$$2x-y+z=1,\qquad2x-3y-z=3,\qquad4x-3y+z=k.$$",
 parts=[P("(a)", 3, r"Find the value of $k$ for which the system of equations has an infinite number of solutions."),
        P("(b)(i)", 1, r"For the value of $k$ found in part (a), interpret this result geometrically."),
        P("(b)(ii)", 2, r"For the value of $k$ found in part (a), express the solution to the system of equations in parametric form.")],
 steps=[
  step("(a)", r"Eliminate $z$", ["(M1)", "(A1)"], r"Adding the first two: $4x-4y=4\Rightarrow x-y=1$. Adding the second and third: $6x-6y=3+k$."),
  step("(a)", r"Consistency", ["A1"], r"$\dfrac{3+k}{6}=1\Rightarrow k=3$"),
  step("(b)(i)", r"Geometry", ["A1"], r"The three planes intersect in a line."),
  step("(b)(ii)", r"Parametric form", ["(M1)", "A1"], r"$x=-\lambda$, $y=-\lambda-1$, $z=\lambda$ (or equivalent)"),
 ],
 final=r"(a) $k=3$; (b)(i) the planes meet in a line; (b)(ii) $x=-\lambda$, $y=-1-\lambda$, $z=\lambda$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=8, subtopic="SL 5.6", difficulty="Medium", pdf_page=11, secondary=["SL 2.2", "SL 5.7"], diagrams=[D + "11.png"],
 statement=r"Consider the function defined by $f(x)=\dfrac{ax}{bx^2+c}$ for $x\in\mathbb R$, where $a,b,c>0$." "\n\n" r"The graph of $y=f(x)$ is shown. Point $(1,\,2)$ is a local maximum and point $(-1,\,-2)$ is a local minimum.",
 parts=[P("(a)", 2, r"Show algebraically that $f(x)$ is an odd function."),
        P("(b)(i)", 5, r"Show that $b=c$ and $a=4b$."),
        P("(b)(ii)", 1, r"Hence, deduce that $f(x)=\dfrac{4x}{x^2+1}$.")],
 steps=[
  step("(a)", r"Substitute $-x$", ["M1", "A1"], r"$f(-x)=\dfrac{a(-x)}{b(-x)^2+c}=-\dfrac{ax}{bx^2+c}=-f(x)$, so $f$ is odd."),
  step("(b)(i)", r"Derivative", ["M1", "A1"], r"$f'(x)=\dfrac{a(bx^2+c)-2abx^2}{(bx^2+c)^2}=\dfrac{a(c-bx^2)}{(bx^2+c)^2}$"),
  step("(b)(i)", r"Stationary at $x=1$", ["M1", "A1"], r"$f'(1)=0\Rightarrow a(c-b)=0$, and $a\ne0$, so $c=b$."),
  step("(b)(i)", r"Point $(1,2)$", ["A1"], r"$2=\dfrac{a}{b+b}\Rightarrow a=4b$"),
  step("(b)(ii)", r"Substitute", ["A1"], r"$f(x)=\dfrac{4bx}{bx^2+b}=\dfrac{4x}{x^2+1}$"),
 ],
 final=r"(a), (b) shown", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 5.15", difficulty="Hard", pdf_page=12, secondary=["AHL 3.9", "AHL 1.11"],
 statement=r"Consider $\sec x$, where $x\ne(2n+1)\dfrac{\pi}{2}$, $n\in\mathbb Z$.",
 parts=[P("(a)", 2, r"Show that $\dfrac{\cos x}{(1-\sin x)(1+\sin x)}=\sec x$, where $x\ne(2n+1)\dfrac{\pi}{2}$, $n\in\mathbb Z$."),
        P("(b)", 6, r"Use the result from part (a) and the substitution $u=\sin x$ to find $\displaystyle\int\sec x\,\mathrm dx$.")],
 steps=[
  step("(a)", r"Difference of squares", ["A1", "A1"], r"$\dfrac{\cos x}{1-\sin^2x}=\dfrac{\cos x}{\cos^2x}=\dfrac{1}{\cos x}=\sec x$"),
  step("(b)", r"Substitute", ["A1"], r"$u=\sin x$, $\mathrm du=\cos x\,\mathrm dx$: $\displaystyle\int\sec x\,\mathrm dx=\int\frac{\mathrm du}{(1-u)(1+u)}$"),
  step("(b)", r"Partial fractions", ["(M1)", "A1"], r"$\dfrac{1}{(1-u)(1+u)}=\dfrac{1}{2(1+u)}+\dfrac{1}{2(1-u)}$"),
  step("(b)", r"Integrate", ["M1", "A1"], r"$\tfrac12\ln|1+u|-\tfrac12\ln|1-u|+c=\tfrac12\ln\left|\dfrac{1+u}{1-u}\right|+c$"),
  step("(b)", r"Back-substitute", ["A1"], r"$\displaystyle\int\sec x\,\mathrm dx=\frac12\ln\left|\frac{1+\sin x}{1-\sin x}\right|+c$"),
 ],
 final=r"(b) $\frac12\ln\left|\frac{1+\sin x}{1-\sin x}\right|+c$", ms_notes=r"Equivalent forms such as $\ln|\sec x+\tan x|+c$ are also correct.")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 4.9", difficulty="Medium", pdf_page=14, secondary=["SL 4.6", "SL 4.5"],
 statement=r"The weights of red potatoes are normally distributed with mean $173$ grams and standard deviation $21$ grams." "\n\n"
 r"The weights of purple potatoes are normally distributed with mean $\mu$ grams and standard deviation $\sigma$ grams. The probability that a purple potato weighs less than $170$ grams is $0.62102$. The probability that a purple potato weighs between $170$ grams and $180$ grams is $0.23799$." "\n\n"
 r"Joli has one bag of red potatoes and one bag of purple potatoes. Joli randomly selects one potato from each bag.",
 parts=[P("(a)(i)", 2, r"Find the probability that a randomly selected red potato weighs less than $180$ grams."),
        P("(a)(ii)", 1, r"Find the probability that a randomly selected red potato weighs between $180$ grams and $200$ grams."),
        P("(a)(iii)", 3, r"Find the probability that a randomly selected red potato weighs between $180$ grams and $200$ grams given it weighs more than $180$ grams."),
        P("(b)", 6, r"Find the mean, $\mu$, and standard deviation, $\sigma$, of purple potatoes."),
        P("(c)", 3, r"Find the probability that at least one of these potatoes weighs more than $180$ grams.")],
 steps=[
  step("(a)(i)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(X<180)=0.630558\ldots\approx0.631$"),
  step("(a)(ii)", r"Interval", ["A1"], r"$\mathrm P(180<X<200)=0.270169\ldots\approx0.270$"),
  step("(a)(iii)", r"Conditional", ["(M1)", "(A1)", "A1"], r"$\dfrac{0.270169\ldots}{1-0.630558\ldots}=0.731293\ldots\approx0.731$"),
  step("(b)", r"Cumulative probabilities", ["(A1)", "(M1)"], r"$\mathrm P(Y<180)=0.62102+0.23799=0.85901$; inverse normal gives $z=0.308160\ldots$ and $z=1.07588\ldots$"),
  step("(b)", r"Two equations", ["(A1)", "(A1)"], r"$\dfrac{170-\mu}{\sigma}=0.308160\ldots$ and $\dfrac{180-\mu}{\sigma}=1.07588\ldots$"),
  step("(b)", r"Solve", ["(M1)", "A1"], r"$\sigma=13.0255\ldots\approx13.0$ g, $\mu=165.986\ldots\approx166$ g"),
  step("(c)", r"Complement", ["(M1)", "(A1)", "A1"], r"$1-0.630558\ldots\times0.85901=0.458343\ldots\approx0.458$"),
 ],
 final=r"(a) $0.631$, $0.270$, $0.731$; (b) $\mu=166$ g, $\sigma=13.0$ g; (c) $0.458$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=21, subtopic="AHL 3.17", difficulty="Hard", pdf_page=15, secondary=["AHL 3.14", "AHL 3.16", "AHL 3.15"], diagrams=[D + "15.png"],
 statement=r"Consider the points $\mathrm A(1,\,2,\,3)$, $\mathrm B(2,\,-1,\,5)$ and $\mathrm C(4,\,1,\,3)$." "\n\n"
 r"The points $\mathrm A$, $\mathrm B$ and $\mathrm C$ form the triangular base of a right pyramid with vertex $\mathrm H$, as shown in the diagram (not to scale). $\mathrm M$ is the midpoint of $[\mathrm{BC}]$ and point $\mathrm K$ lies on $[\mathrm{AM}]$ such that $\overrightarrow{\mathrm{AK}}=\frac23\overrightarrow{\mathrm{AM}}$." "\n\n"
 r"The plane $\Pi$ contains the points $\mathrm A$, $\mathrm B$ and $\mathrm C$. The Cartesian equation of $\Pi$ is $x+3y+4z=19$. The line $L_1$ is perpendicular to $\Pi$ and passes through $\mathrm K$." "\n\n"
 r"The point $\mathrm H\left(2,\,-\frac13,\,\frac73\right)$ lies on $L_1$." "\n\n"
 r"The line $L_2$ has vector equation $\boldsymbol r=\begin{pmatrix}1\\2\\3\end{pmatrix}+t\begin{pmatrix}1\\-3\\-2\end{pmatrix}$ where $t\in\mathbb R$. Let $\alpha$ be the acute angle that $L_2$ makes with $\Pi$.",
 parts=[P("(a)(i)", 2, r"Find $\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AC}}$."),
        P("(a)(ii)", 3, r"Hence, or otherwise, find the area of triangle $\mathrm{ABC}$."),
        P("(b)", 3, r"Show that $\mathrm K$ has coordinates $\left(\frac73,\,\frac23,\,\frac{11}{3}\right)$."),
        P("(c)", 1, r"Write down a vector equation of $L_1$ in the form $\boldsymbol r=\boldsymbol p+s\boldsymbol d$, where $s\in\mathbb R$."),
        P("(d)", 3, r"Find the volume of the pyramid $\mathrm{ABCH}$."),
        P("(e)", 3, r"Find $\alpha$, correct to the nearest degree."),
        P("(f)", 6, r"Show that the lines $L_1$ and $L_2$ are skew.")],
 steps=[
  step("(a)(i)", r"Cross product", ["(M1)", "A1"], r"$\overrightarrow{\mathrm{AB}}=(1,-3,2)$, $\overrightarrow{\mathrm{AC}}=(3,-1,0)$: $\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AC}}=\begin{pmatrix}2\\6\\8\end{pmatrix}$"),
  step("(a)(ii)", r"Area", ["(M1)", "(A1)", "A1"], r"$\tfrac12\sqrt{4+36+64}=\tfrac12\sqrt{104}=\sqrt{26}\approx5.10$"),
  step("(b)", r"Midpoint and ratio", ["(A1)", "(M1)", "A1"], r"$\mathrm M(3,0,4)$, $\overrightarrow{\mathrm{AM}}=(2,-2,1)$, so $\mathrm K=(1,2,3)+\tfrac23(2,-2,1)=\left(\tfrac73,\tfrac23,\tfrac{11}{3}\right)$."),
  step("(c)", r"Normal line", ["A1"], r"$\boldsymbol r=\begin{pmatrix}7/3\\2/3\\11/3\end{pmatrix}+s\begin{pmatrix}1\\3\\4\end{pmatrix}$"),
  step("(d)", r"Height", ["(A1)"], r"$\overrightarrow{\mathrm{KH}}=\left(-\tfrac13,-1,-\tfrac43\right)$, so $|\mathrm{KH}|=\dfrac{\sqrt{26}}{3}=1.69967\ldots$"),
  step("(d)", r"Volume", ["(M1)", "A1"], r"$V=\tfrac13\times\sqrt{26}\times\dfrac{\sqrt{26}}{3}=\dfrac{26}{9}\approx2.89$"),
  step("(e)", r"Angle between line and plane", ["(M1)", "(A1)", "A1"], r"$\sin\alpha=\dfrac{|(1,3,4)\cdot(1,-3,-2)|}{\sqrt{26}\sqrt{14}}=\dfrac{16}{\sqrt{364}}$, so $\alpha=56.995\ldots^\circ\approx57^\circ$."),
  step("(f)", r"Equate components", ["A1", "(M1)"], r"$\tfrac73+s=1+t$, $\tfrac23+3s=2-3t$, $\tfrac{11}{3}+4s=3-2t$. The first two give $s=-\tfrac49$, $t=\tfrac89$."),
  step("(f)", r"Contradiction", ["M1", "A1"], r"Third equation: $\tfrac{11}{3}+4\left(-\tfrac49\right)=\tfrac{17}{9}$, but $3-2\left(\tfrac89\right)=\tfrac{11}{9}$, so the lines do not intersect."),
  step("(f)", r"Not parallel", ["R1", "A1"], r"$(1,3,4)$ is not a multiple of $(1,-3,-2)$, so the lines are not parallel. Hence they are skew."),
 ],
 final=r"(a) $(2,6,8)$, area $\sqrt{26}$; (c) $\boldsymbol r=\left(\frac73,\frac23,\frac{11}{3}\right)+s(1,3,4)$; (d) $\frac{26}{9}$; (e) $57^\circ$; (f) shown", ms_notes=r"In (f), both conditions are required: no intersection and not parallel.")

Q12 = problem(**B, qnum=12, marks=19, subtopic="SL 2.11", difficulty="Hard", pdf_page=17, secondary=["AHL 3.9", "SL 2.5", "SL 5.11"],
 statement=r"Consider the function $f(x)=2\arctan(x-1)+\dfrac{\pi}{2}$ where $x\in\mathbb R$." "\n\n" r"The tangent to the graph of $y=f(x)$ at $x=3$ intersects the graph of $y=f(x)$ at the point $\mathrm P$.",
 parts=[P("(a)", 3, r"Sketch the graph of $y=f(x)$, clearly indicating any asymptotes with their equations."),
        P("(b)(i)", 3, r"Describe a sequence of transformations that transform the graph of $y=\arctan x$ to the graph of $y=2\arctan(x-1)+\dfrac{\pi}{2}$ for $x\in\mathbb R$."),
        P("(b)(ii)", 1, r"Write down the coordinates of the point of inflexion on the graph of $y=f(x)$."),
        P("(c)(i)", 4, r"Find $f^{-1}(x)$ and state its domain."),
        P("(c)(ii)", 2, r"Find the coordinates of the point of intersection of the graphs $y=f(x)$ and $y=f^{-1}(x)$ for $x>0$."),
        P("(d)", 2, r"Find the equation of the tangent to the graph of $y=f(x)$ at $x=3$."),
        P("(e)(i)", 1, r"Find the coordinates of $\mathrm P$."),
        P("(e)(ii)", 3, r"Find the area enclosed by the tangent and the graph of $y=f(x)$.")],
 steps=[
  step("(a)", r"Sketch", ["A1", "A1", "A1"], r"An increasing S-shaped curve through $\left(1,\frac{\pi}{2}\right)$, with horizontal asymptotes $y=-\dfrac{\pi}{2}$ and $y=\dfrac{3\pi}{2}$."),
  step("(b)(i)", r"Transformations", ["A1", "A1", "A1"], r"Vertical stretch (from the $x$-axis) by scale factor $2$; translation $1$ unit to the right; then translation $\frac{\pi}{2}$ units up (if done after the stretch)."),
  step("(b)(ii)", r"Inflexion", ["A1"], r"$\left(1,\,\dfrac{\pi}{2}\right)$"),
  step("(c)(i)", r"Swap and rearrange", ["M1", "A1", "A1"], r"$x=2\arctan(y-1)+\frac{\pi}{2}\Rightarrow y-1=\tan\left(\dfrac{2x-\pi}{4}\right)$, so $f^{-1}(x)=\tan\left(\dfrac{2x-\pi}{4}\right)+1$."),
  step("(c)(i)", r"Domain", ["A1"], r"Domain of $f^{-1}$ = range of $f$: $-\dfrac{\pi}{2}<x<\dfrac{3\pi}{2}$"),
  step("(c)(ii)", r"Intersection on $y=x$", ["(M1)", "A1"], r"$f(x)=x\Rightarrow(4.08557\ldots,\,4.08557\ldots)\approx(4.09,\,4.09)$"),
  step("(d)", r"Tangent", ["(M1)", "A1"], r"$f'(x)=\dfrac{2}{1+(x-1)^2}$, so $f'(3)=0.4$ and $f(3)=3.78509\ldots$: $y=0.4x+2.59$ (i.e. $y-3.79=0.4(x-3)$)."),
  step("(e)(i)", r"Second intersection", ["A1"], r"$\mathrm P(-9.93,\,-1.39)$"),
  step("(e)(ii)", r"Area", ["(M1)", "A1", "A1"], r"$\displaystyle\int_{-9.93368\ldots}^{3}\left|f(x)-(0.4x+2.58509\ldots)\right|\mathrm dx=19.9$"),
 ],
 final=r"(a) asymptotes $y=-\frac{\pi}{2}$, $y=\frac{3\pi}{2}$; (b)(ii) $\left(1,\frac{\pi}{2}\right)$; (c)(i) $f^{-1}(x)=\tan\frac{2x-\pi}{4}+1$, $-\frac{\pi}{2}<x<\frac{3\pi}{2}$; (c)(ii) $(4.09,4.09)$; (d) $y=0.4x+2.59$; (e)(i) $(-9.93,-1.39)$; (e)(ii) $19.9$", ms_notes=r"In (b)(i), the vertical translation is $\frac{\pi}{4}$ units if it is done before the stretch.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
