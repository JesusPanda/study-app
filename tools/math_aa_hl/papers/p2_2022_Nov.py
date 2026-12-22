from common import *
A = dict(year=2022, session="Nov", paper="P2", tz="", section="A", calculator=True)
B = dict(year=2022, session="Nov", paper="P2", tz="", section="B", calculator=True)
D = "assets/pages/math-aa/2022-Nov-P2_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 4.4", difficulty="Easy", pdf_page=3,
 statement=r"The following table shows the Mathematics test scores ($x$) and the Science test scores ($y$) for a group of eight students." "\n\n" "| Mathematics scores ($x$) | $64$ | $68$ | $72$ | $75$ | $80$ | $82$ | $85$ | $86$ |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n| Science scores ($y$) | $67$ | $72$ | $77$ | $76$ | $84$ | $83$ | $89$ | $91$ |" "\n\n" r"The regression line of $y$ on $x$ for this data can be written in the form $y=ax+b$.",
 parts=[P("(a)", 2, r"Find the value of $a$ and the value of $b$."),
        P("(b)", 1, r"Write down the value of Pearson's product-moment correlation coefficient, $r$."),
        P("(c)", 2, r"Use the equation of your regression line to predict the Science test score for a student who has a score of $78$ on the Mathematics test. Express your answer to the nearest integer.")],
 steps=[
  step("(a)", r"Linear regression", ["A1", "A1"], r"$a=1.01206\ldots\approx1.01$ and $b=2.45230\ldots\approx2.45$", gdc=r"Make sure $x$ is the Mathematics list. Swapping the lists gives the $x$-on-$y$ line, which is wrong here."),
  step("(b)", r"Correlation", ["A1"], r"$r=0.981$"),
  step("(c)", r"Predict", ["(M1)", "A1"], r"$y=1.01206\ldots(78)+2.45230\ldots=81.39\ldots\approx81$"),
 ],
 final=r"(a) $a=1.01,\ b=2.45$; (b) $0.981$; (c) $81$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 5.11", difficulty="Easy", pdf_page=4, secondary=["SL 5.8"], diagrams=[D + "4.png"],
 statement=r"The function $f$ is defined as $f(x)=\ln(x\mathrm e^x+1)-x^4$, for $0\le x\le2$. The graph of $f$ is shown in the diagram." "\n\n" r"The graph of $f$ has a local maximum at point $\mathrm A$. The graph intersects the $x$-axis at the origin and at point $\mathrm B$.",
 parts=[P("(a)", 2, r"Find the coordinates of $\mathrm A$."),
        P("(b)", 1, r"Find the $x$-coordinate of $\mathrm B$."),
        P("(c)", 3, r"Find the total area enclosed by the graph of $f$, the $x$-axis and the line $x=2$.")],
 steps=[
  step("(a)", r"Local maximum", ["A1", "A1"], r"$\mathrm A(0.709,\,0.640)$", gdc=r"Graph $f$ on $0\le x\le2$ and use the maximum function."),
  step("(b)", r"Root", ["A1"], r"$x=1.10$"),
  step("(c)", r"Total area", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int_0^2|f(x)|\,\mathrm dx=4.61$", gdc=r"Integrate $|f|$, or split the integral at $x=1.0988\ldots$ and add the absolute values."),
 ],
 final=r"(a) $(0.709,\,0.640)$; (b) $1.10$; (c) $4.61$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 1.3", difficulty="Easy", pdf_page=5,
 statement=r"A geometric sequence has a first term of $50$ and a fourth term of $86.4$. The sum of the first $n$ terms of the sequence is $S_n$." "\n\n" r"Find the smallest value of $n$ such that $S_n>33\,500$.",
 parts=[P("", 5, r"Find the smallest value of $n$ such that $S_n>33\,500$.")],
 steps=[
  step("", r"Common ratio", ["(A1)", "(A1)"], r"$50r^3=86.4$, so $r=\sqrt[3]{1.728}=1.2$."),
  step("", r"Set up the inequality", ["(A1)"], r"$\dfrac{50(1.2^n-1)}{0.2}>33\,500$"),
  step("", r"Solve", ["(M1)", "A1"], r"$n>26.9$, so the smallest value is $n=27$ (check: $S_{26}=28\,368.8$, $S_{27}=34\,092.6$).", gdc=r"Use a table of $S_n$ or the solver."),
 ],
 final=r"$n=27$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 2.9", difficulty="Medium", pdf_page=6, secondary=["SL 1.5"],
 statement=r"The population of a town $t$ years after 1 January 2014 can be modelled by the function $P(t)=15\,000\mathrm e^{kt}$, where $k<0$ and $t\ge0$." "\n\n" r"It is known that between 1 January 2014 and 1 January 2022 the population decreased by $11\%$." "\n\n" r"Use this model to estimate the population of this town on 1 January 2041.",
 parts=[P("", 7, r"Estimate the population on 1 January 2041.")],
 steps=[
  step("", r"Use the $11\%$ decrease", ["(A1)", "(A1)", "(A1)"], r"$P(0)=15\,000$. After $8$ years the population is $15\,000\times0.89=13\,350$."),
  step("", r"Find $k$", ["(M1)", "A1"], r"$13\,350=15\,000\mathrm e^{8k}$, so $k=\dfrac{\ln0.89}{8}=-0.014566\ldots$"),
  step("", r"Predict at $t=27$", ["(M1)", "A1"], r"$P(27)=15\,000\mathrm e^{27k}=10\,122.3\ldots\approx10\,100$"),
 ],
 final=r"About $10\,100$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 1.9", difficulty="Medium", pdf_page=7,
 statement=r"Consider the expansion of $\dfrac{(ax+1)^9}{21x^2}$, where $a\neq0$. The coefficient of the term in $x^4$ is $\dfrac87a^5$." "\n\n" r"Find the value of $a$.",
 parts=[P("", 6, r"Find the value of $a$.")],
 steps=[
  step("", r"Term needed", ["(M1)", "(A1)"], r"Dividing by $x^2$ means we need the $x^6$ term of $(ax+1)^9$: $\binom96(ax)^6=84a^6x^6$."),
  step("", r"Coefficient of $x^4$", ["(A1)", "(A1)"], r"$\dfrac{84a^6}{21}=4a^6$"),
  step("", r"Solve", ["(M1)", "A1"], r"$4a^6=\dfrac87a^5$, so $a=\dfrac27\approx0.286$ (since $a\neq0$)."),
 ],
 final=r"$a=\frac27$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=8, subtopic="AHL 4.14", difficulty="Medium", pdf_page=8, secondary=["AHL 5.15"],
 statement=r"The continuous random variable $X$ has a probability density function given by" "\n\n" r"$$f(x)=\begin{cases}ax\mathrm e^x, & 0\le x\le b\\ 0, & \text{otherwise}\end{cases}$$" "\n\n" r"where $a,b\in\mathbb R^+$.",
 parts=[P("(a)", 5, r"Find an expression for $a$ in terms of $b$."),
        P("(b)", 3, r"In the case where $a=b=1$, find the median of $X$.")],
 steps=[
  step("(a)", r"Total probability", ["M1"], r"$\displaystyle\int_0^b ax\mathrm e^x\,\mathrm dx=1$"),
  step("(a)", r"Integration by parts", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int x\mathrm e^x\mathrm dx=x\mathrm e^x-\mathrm e^x$, so $a\left[x\mathrm e^x-\mathrm e^x\right]_0^b=a\left(b\mathrm e^b-\mathrm e^b+1\right)=1$."),
  step("(a)", r"Rearrange", ["A1"], r"$a=\dfrac{1}{b\mathrm e^b-\mathrm e^b+1}$"),
  step("(b)", r"Median equation", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int_0^m x\mathrm e^x\,\mathrm dx=\frac12$, so $m\mathrm e^m-\mathrm e^m+1=\dfrac12$. This gives $m=0.768$."),
 ],
 final=r"(a) $a=\frac{1}{b\mathrm e^b-\mathrm e^b+1}$; (b) $0.768$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 3.13", difficulty="Medium", pdf_page=9, secondary=["SL 3.5"],
 statement=r"Consider the vectors $\boldsymbol u=\boldsymbol i+\boldsymbol j$ and $\boldsymbol v=\left(\cos\dfrac1n\right)\boldsymbol i+\left(\sin\dfrac1n\right)\boldsymbol j$, where $n\in\mathbb Z^+$. Let $\theta$ be the angle between $\boldsymbol u$ and $\boldsymbol v$.",
 parts=[P("(a)", 3, r"Find an expression for $\cos\theta$ in terms of $n$."),
        P("(b)", 3, r"Find the exact value of the limit approached by $\theta$ as $n\to\infty$.")],
 steps=[
  step("(a)", r"Scalar product", ["(M1)", "(A1)", "A1"], r"$\boldsymbol u\cdot\boldsymbol v=\cos\frac1n+\sin\frac1n$, $|\boldsymbol u|=\sqrt2$ and $|\boldsymbol v|=1$. So $\cos\theta=\dfrac{\cos\frac1n+\sin\frac1n}{\sqrt2}$."),
  step("(b)", r"Limit", ["(M1)", "(A1)", "A1"], r"As $n\to\infty$, $\frac1n\to0$, so $\cos\theta\to\dfrac{1+0}{\sqrt2}=\dfrac{1}{\sqrt2}$ and $\theta\to\dfrac{\pi}{4}$."),
 ],
 final=r"(a) $\frac{\cos\frac1n+\sin\frac1n}{\sqrt2}$; (b) $\frac{\pi}{4}$", ms_notes=r"Geometrically, $\boldsymbol v$ approaches $\boldsymbol i$, and the angle between $\boldsymbol i$ and $\boldsymbol i+\boldsymbol j$ is $45^\circ$.")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 5.14", difficulty="Medium", pdf_page=10, diagrams=[D + "10.png"],
 statement=r"The diagram shows liquid in a round-bottomed glass flask, which is made of a sphere and a cylindrical neck. Initially, the flask is empty. Liquid is poured into the flask at a rate of $2\text{ cm}^3\text{ s}^{-1}$. You may assume that the liquid does not reach the cylindrical neck." "\n\n" r"The volume $V\text{ cm}^3$ and the height $h$ cm of the liquid in the flask satisfy the equation $V=5\pi h^2-\dfrac13\pi h^3$." "\n\n" r"Find the rate of change of the height of the liquid in the flask at the instant when the volume of the liquid is $200\text{ cm}^3$.",
 parts=[P("", 6, r"Find $\dfrac{\mathrm dh}{\mathrm dt}$ when $V=200$.")],
 steps=[
  step("", r"Differentiate", ["(A1)"], r"$\dfrac{\mathrm dV}{\mathrm dh}=10\pi h-\pi h^2$"),
  step("", r"Chain rule", ["(M1)", "(A1)"], r"$\dfrac{\mathrm dh}{\mathrm dt}=\dfrac{1}{10\pi h-\pi h^2}\cdot2$"),
  step("", r"Height when $V=200$", ["(M1)", "(A1)"], r"$5\pi h^2-\frac13\pi h^3=200$ gives $h=4.20648\ldots$ (reject $-3.24$ and $14.0$).", gdc=r"Use the polynomial solver or graph intersect. Only $0<h<10$ is physically meaningful."),
  step("", r"Evaluate", ["A1"], r"$\dfrac{\mathrm dh}{\mathrm dt}=\dfrac{2}{76.5616\ldots}=0.0261\text{ cm s}^{-1}$"),
 ],
 final=r"$0.0261\text{ cm s}^{-1}$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="SL 3.2", difficulty="Hard", pdf_page=11, secondary=["SL 5.8"], diagrams=[D + "11.png"],
 statement=r"Consider a quadrilateral $\mathrm{ABCD}$ such that $\mathrm{AB}=2$, $\mathrm{BC}=4$, $\mathrm{CD}=6$ and $\mathrm{DA}=8$, as shown in the diagram. Let $\alpha=\mathrm A\hat{\mathrm B}\mathrm C$ and $\beta=\mathrm A\hat{\mathrm D}\mathrm C$.",
 parts=[P("(a)", 4, r"(i) Find $\mathrm{AC}$ in terms of $\alpha$. (ii) Find $\mathrm{AC}$ in terms of $\beta$. (iii) Hence or otherwise, find an expression for $\alpha$ in terms of $\beta$."),
        P("(b)", 4, r"Find the maximum area of the quadrilateral $\mathrm{ABCD}$.")],
 steps=[
  step("(a)", r"(i) Cosine rule in triangle $\mathrm{ABC}$", ["M1", "A1"], r"$\mathrm{AC}=\sqrt{2^2+4^2-2(2)(4)\cos\alpha}=\sqrt{20-16\cos\alpha}$"),
  step("(a)", r"(ii) Cosine rule in triangle $\mathrm{ADC}$", ["A1"], r"$\mathrm{AC}=\sqrt{6^2+8^2-2(6)(8)\cos\beta}=\sqrt{100-96\cos\beta}$"),
  step("(a)", r"(iii) Equate", ["A1"], r"$20-16\cos\alpha=100-96\cos\beta$, so $\cos\alpha=6\cos\beta-5$ and $\alpha=\arccos(6\cos\beta-5)$."),
  step("(b)", r"Sum of the two triangle areas", ["(M1)", "(A1)"], r"$\text{Area}=\tfrac12(2)(4)\sin\alpha+\tfrac12(6)(8)\sin\beta=4\sin\alpha+24\sin\beta$"),
  step("(b)", r"One variable", ["(M1)", "A1"], r"$\text{Area}=4\sin\big(\arccos(6\cos\beta-5)\big)+24\sin\beta$. Its maximum is $19.6$.", gdc=r"Graph the area as a function of $\beta$ for $0<\beta\le\arccos\frac23$ and find the maximum."),
 ],
 final=r"(a)(iii) $\alpha=\arccos(6\cos\beta-5)$; (b) $19.6$", ms_notes=r"The maximum area occurs when $\mathrm{ABCD}$ is cyclic ($\alpha+\beta=\pi$). By Brahmagupta's formula this gives $\sqrt{(10-2)(10-4)(10-6)(10-8)}=\sqrt{384}=19.6$.")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 4.9", difficulty="Medium", pdf_page=12, secondary=["SL 4.8", "SL 4.11"],
 statement=r"The time worked, $T$, in hours per week by employees of a large company is normally distributed with a mean of $42$ and standard deviation $10.7$." "\n\n" r"It is known that $\mathrm P(a\le T\le b)=0.904$ and that $\mathrm P(T>b)=2\,\mathrm P(T<a)$, where $a$ and $b$ are numbers of hours worked per week. An employee who works fewer than $a$ hours per week is considered to be a part-time employee.",
 parts=[P("(a)", 2, r"Find the probability that an employee selected at random works more than $40$ hours per week."),
        P("(b)", 3, r"A group of four employees is selected at random. Each employee is asked in turn whether they work more than $40$ hours per week. Find the probability that the fourth employee is the only one in the group who works more than $40$ hours per week."),
        P("(c)", 7, r"A large group of employees work more than $40$ hours per week. (i) An employee is selected at random from this large group. Find the probability that this employee works less than $55$ hours per week. (ii) Ten employees are selected at random from this large group. Find the probability that exactly five of them work less than $55$ hours per week."),
        P("(d)", 4, r"Find the maximum time, in hours per week, that an employee can work and still be considered part-time.")],
 steps=[
  step("(a)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(T>40)=0.574136\ldots\approx0.574$"),
  step("(b)", r"First three no, fourth yes", ["(M1)", "(A1)", "A1"], r"$(1-0.574136\ldots)^3\times0.574136\ldots=0.0443$"),
  step("(c)", r"(i) Conditional probability", ["(M1)", "(A1)", "(A1)", "A1"], r"$\mathrm P(T<55\mid T>40)=\dfrac{\mathrm P(40<T<55)}{\mathrm P(T>40)}=\dfrac{0.461944\ldots}{0.574136\ldots}=0.805$"),
  step("(c)", r"(ii) Binomial", ["(M1)", "(A1)", "A1"], r"$X\sim\mathrm B(10,\,0.804590\ldots)$, so $\mathrm P(X=5)=0.0242$."),
  step("(d)", r"Set up the tails", ["(M1)", "(M1)", "(A1)"], r"Let $\mathrm P(T<a)=x$. Then $x+0.904+2x=1$, so $x=0.032$."),
  step("(d)", r"Inverse normal", ["A1"], r"$a=\text{invNorm}(0.032,\,42,\,10.7)=22.2$ hours"),
 ],
 final=r"(a) $0.574$; (b) $0.0443$; (c)(i) $0.805$, (ii) $0.0242$; (d) $22.2$ h", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=15, subtopic="SL 5.6", difficulty="Medium", pdf_page=13, secondary=["AHL 5.16", "SL 5.4", "SL 2.5"],
 statement=r"The function $f$ is defined by $f(x)=\mathrm e^{2x}(3x-4)$, where $x\in\mathbb R$." "\n\n" r"The region enclosed by the curve $y=f(x)$, the $x$-axis and the $y$-axis is rotated through $2\pi$ radians about the $x$-axis to form a solid of revolution." "\n\n" r"Consider a function $g$ such that $g(0)=1$ and $g'(0)=2$.",
 parts=[P("(a)", 3, r"Find $f'(x)$."),
        P("(b)", 3, r"Hence or otherwise, find the coordinates of the point on the graph of $y=f(x)$ where the tangent is parallel to the line $y=x$."),
        P("(c)", 4, r"Find the volume of this solid."),
        P("(d)", 5, r"Find the value of (i) $(f\circ g)(0)$; (ii) $(f\circ g)'(0)$.")],
 steps=[
  step("(a)", r"Product rule", ["(M1)", "A1", "A1"], r"$f'(x)=3\mathrm e^{2x}+2\mathrm e^{2x}(3x-4)=\mathrm e^{2x}(6x-5)$"),
  step("(b)", r"Gradient $1$", ["(M1)", "A1", "A1"], r"$\mathrm e^{2x}(6x-5)=1$ gives $x=0.863$, and then $y=f(0.863)=-7.93$. The point is $(0.863,\,-7.93)$."),
  step("(c)", r"Limits and volume", ["(A1)", "(M1)", "(A1)", "A1"], r"The $x$-intercept is $x=\frac43$. $V=\pi\displaystyle\int_0^{4/3}\left(\mathrm e^{2x}(3x-4)\right)^2\mathrm dx=165$"),
  step("(d)", r"(i) Composite", ["(M1)", "A1"], r"$(f\circ g)(0)=f(g(0))=f(1)=\mathrm e^2(-1)=-\mathrm e^2\approx-7.39$"),
  step("(d)", r"(ii) Chain rule", ["(M1)", "(A1)", "A1"], r"$(f\circ g)'(0)=f'(g(0))\,g'(0)=f'(1)\times2=\mathrm e^2(1)\times2=2\mathrm e^2\approx14.8$"),
 ],
 final=r"(a) $\mathrm e^{2x}(6x-5)$; (b) $(0.863,-7.93)$; (c) $165$; (d) $-\mathrm e^2$, $2\mathrm e^2$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=22, subtopic="AHL 3.15", difficulty="Hard", pdf_page=13, secondary=["AHL 3.14", "AHL 3.17", "AHL 3.16"],
 statement=r"Consider the points $\mathrm A(1,2,3)$, $\mathrm B(k,-2,1)$ and $\mathrm C(5,0,2)$, where $k\in\mathbb R$.",
 parts=[P("(a)", 2, r"Write down $\overrightarrow{\mathrm{AB}}$ and $\overrightarrow{\mathrm{AC}}$."),
        P("(b)", 1, r"Given that the points $\mathrm A$, $\mathrm B$ and $\mathrm C$ lie on a straight line, show that $k=9$."),
        P("(c)", 10, r"For $k=9$, let $L_1$ be the line passing through $\mathrm A$, $\mathrm B$ and $\mathrm C$. (i) Find a vector equation of the line $L_1$. (ii) Line $L_2$ has the equation $\dfrac{x-1}{2}=\dfrac y3=1-z$. Show that the lines $L_1$ and $L_2$ are skew."),
        P("(d)", 9, r"For $k\neq9$, let $\Pi$ be the plane containing $\mathrm A$, $\mathrm B$ and $\mathrm C$. (i) Find the Cartesian equation of the plane $\Pi$. (ii) Find the coordinates of the point on the plane $\Pi$ which is closest to the origin $(0,0,0)$.")],
 steps=[
  step("(a)", r"Vectors", ["A1", "A1"], r"$\overrightarrow{\mathrm{AB}}=\begin{pmatrix}k-1\\-4\\-2\end{pmatrix}$ and $\overrightarrow{\mathrm{AC}}=\begin{pmatrix}4\\-2\\-1\end{pmatrix}$"),
  step("(b)", r"Parallel vectors", ["A1"], r"Collinear means $\overrightarrow{\mathrm{AB}}=2\overrightarrow{\mathrm{AC}}$ (compare the $y$- and $z$-components). So $k-1=8$ and $k=9$."),
  step("(c)", r"(i) Line $L_1$", ["(M1)", "A1"], r"$\boldsymbol r=\begin{pmatrix}1\\2\\3\end{pmatrix}+\lambda\begin{pmatrix}4\\-2\\-1\end{pmatrix}$"),
  step("(c)", r"(ii) Line $L_2$ in vector form", ["(M1)", "A1"], r"Set each part equal to $\mu$: $\boldsymbol r=\begin{pmatrix}1\\0\\1\end{pmatrix}+\mu\begin{pmatrix}2\\3\\-1\end{pmatrix}$"),
  step("(c)", r"(ii) Equate the components", ["(M1)", "A1"], r"$1+4\lambda=1+2\mu$, $2-2\lambda=3\mu$, $3-\lambda=1-\mu$"),
  step("(c)", r"(ii) Solve two equations and test the third", ["(M1)", "A1", "R1"], r"The first two give $\lambda=\frac14$ and $\mu=\frac12$. In the third, $3-\frac14=2.75\neq0.5=1-\frac12$. This is a contradiction, so the lines do not intersect."),
  step("(c)", r"(ii) Not parallel", ["R1"], r"$\begin{pmatrix}4\\-2\\-1\end{pmatrix}$ is not a multiple of $\begin{pmatrix}2\\3\\-1\end{pmatrix}$, so the lines are not parallel. Hence the lines are skew."),
  step("(d)", r"(i) Normal vector", ["(M1)", "A1"], r"$\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AC}}=\begin{pmatrix}0\\k-9\\18-2k\end{pmatrix}=(k-9)\begin{pmatrix}0\\1\\-2\end{pmatrix}$"),
  step("(d)", r"(i) Equation", ["(M1)", "A1", "A1"], r"Since $k\neq9$, use the normal $\begin{pmatrix}0\\1\\-2\end{pmatrix}$ through $\mathrm A$: $y-2z=2-6=-4$. So $\Pi:\ y-2z=-4$."),
  step("(d)", r"(ii) Line from $O$ along the normal", ["(M1)", "A1"], r"$\boldsymbol r=t\begin{pmatrix}0\\1\\-2\end{pmatrix}$ meets $\Pi$ when $t+4t=-4$, so $t=-0.8$."),
  step("(d)", r"(ii) Closest point", ["(M1)", "A1"], r"$(0,\,-0.8,\,1.6)$"),
 ],
 final=r"(c)(i) $\boldsymbol r=(1,2,3)+\lambda(4,-2,-1)$; (d)(i) $y-2z=-4$; (ii) $(0,-0.8,1.6)$", ms_notes=r"In (d), the plane does not depend on $k$: every $\mathrm B$ with $k\neq9$ lies on the line $y=-2,\ z=1$, which lies in the plane $y-2z=-4$.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
