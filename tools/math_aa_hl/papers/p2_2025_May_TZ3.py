from common import *
A = dict(year=2025, session="May", paper="P2", tz="TZ3", section="A", calculator=True)
B = dict(year=2025, session="May", paper="P2", tz="TZ3", section="B", calculator=True)
D = "assets/pages/math-aa/2025-May-P2-TZ3_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.2", difficulty="Easy", pdf_page=3, diagrams=[D + "3.png"],
 statement=r"The diagram shows a triangle $\mathrm{ABC}$, with $\mathrm{AB}=7$, $\mathrm{AC}=12$ and $\mathrm B\hat{\mathrm A}\mathrm C=116^\circ$ (diagram not to scale).",
 parts=[P("(a)", 3, r"Find $\mathrm{BC}$."),
        P("(b)", 3, r"Find $\mathrm A\hat{\mathrm C}\mathrm B$.")],
 steps=[
  step("(a)", r"Cosine rule", ["(M1)", "(A1)", "A1"], r"$\mathrm{BC}^2=12^2+7^2-2(12)(7)\cos116^\circ=266.646\ldots$, so $\mathrm{BC}=16.3293\ldots\approx16.3$"),
  step("(b)", r"Sine rule", ["(M1)", "(A1)"], r"$\dfrac{\sin\mathrm A\hat{\mathrm C}\mathrm B}{7}=\dfrac{\sin116^\circ}{16.3293\ldots}$"),
  step("(b)", r"Angle", ["A1"], r"$\mathrm A\hat{\mathrm C}\mathrm B=22.6618\ldots^\circ\approx22.7^\circ$"),
 ],
 final=r"(a) $16.3$; (b) $22.7^\circ$", ms_notes=r"$22.8^\circ$ is accepted if the 3 s.f. value of $\mathrm{BC}$ is used with the cosine rule.")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 2.10", difficulty="Easy", pdf_page=4, secondary=["AHL 1.16"],
 statement=r"Consider the function $f(x)=2x^4-6x^3+px^2+qx-2$, where $p,q\in\mathbb R$." "\n\n" r"A factor of $f(x)$ is $(x-1)$, and when $f(x)$ is divided by $(x-3)$ the remainder is $-2$.",
 parts=[P("", 5, r"Find the value of $p$ and of $q$.")],
 steps=[
  step("", r"Factor and remainder theorems", ["(M1)"], r"$f(1)=0$ and $f(3)=-2$."),
  step("", r"Two equations", ["(A1)", "(A1)"], r"$f(1)=2-6+p+q-2=0\Rightarrow p+q=6$; $f(3)=162-162+9p+3q-2=-2\Rightarrow3p+q=0$."),
  step("", r"Solve", ["(M1)", "A1"], r"$p=-3$, $q=9$"),
 ],
 final=r"$p=-3$, $q=9$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 4.7", difficulty="Easy", pdf_page=5, secondary=["SL 4.1"],
 statement=r"A supermarket analyses the shopping habits of its customers. The number of times, $X$, each customer visits the supermarket in a week is given by the following probability distribution." "\n\n"
 r"| $x$ | $1$ | $2$ | $3$ | $4$ | $5$ | $\ge6$ |" "\n" r"|---|---|---|---|---|---|---|" "\n" r"| $\mathrm P(X=x)$ | $1.5a$ | $2a$ | $0.281$ | $a$ | $0.026$ | $0$ |" "\n\n"
 r"The manager wants to know why customers come to their supermarket. They survey the first $50$ customers to arrive at the supermarket on a particular day.",
 parts=[P("(a)(i)", 2, r"Find the value of $a$."),
        P("(a)(ii)", 1, r"Write down the mode of $X$."),
        P("(b)", 2, r"Find the mean of $X$."),
        P("(c)", 1, r"Identify which one of the following best describes the manager's sampling method: simple random / systematic / convenience / quota / stratified.")],
 steps=[
  step("(a)(i)", r"Probabilities sum to $1$", ["(M1)", "A1"], r"$4.5a+0.307=1\Rightarrow a=0.154$"),
  step("(a)(ii)", r"Largest probability", ["A1"], r"$\mathrm P(X=2)=0.308$ is the largest, so the mode is $2$."),
  step("(b)", r"Expected value", ["(M1)", "A1"], r"$\mathrm E(X)=1(0.231)+2(0.308)+3(0.281)+4(0.154)+5(0.026)=2.436\approx2.44$"),
  step("(c)", r"Sampling method", ["A1"], r"Convenience sampling"),
 ],
 final=r"(a)(i) $0.154$; (a)(ii) $2$; (b) $2.44$; (c) convenience", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 3.4", difficulty="Medium", pdf_page=6, secondary=["SL 3.2"], diagrams=[D + "6.png"],
 statement=r"The diagram shows a circle with centre $\mathrm O$. Points $\mathrm A$, $\mathrm B$ and $\mathrm C$ lie on the circle (diagram not to scale)." "\n\n" r"The area of triangle $\mathrm{AOB}$ is $26\text{ cm}^2$ and $\mathrm A\hat{\mathrm O}\mathrm B=2.51$ radians.",
 parts=[P("", 5, r"Find the length of arc $\mathrm{ACB}$.")],
 steps=[
  step("", r"Area of the triangle", ["(M1)", "(A1)"], r"$\tfrac12r^2\sin2.51=26$"),
  step("", r"Radius", ["(A1)"], r"$r=9.38462\ldots$"),
  step("", r"Major arc", ["(M1)", "A1"], r"Arc $\mathrm{ACB}$ is the major arc, with angle $2\pi-2.51$: $9.38462\ldots\times(2\pi-2.51)=35.4099\ldots\approx35.4$ cm"),
 ],
 final=r"$35.4$ cm", ms_notes=r"$\mathrm C$ lies on the major arc, so use $2\pi-2.51$, not $2.51$.")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 5.6", difficulty="Medium", pdf_page=7, secondary=["SL 5.4", "SL 3.5"],
 statement=r"Consider the function $f(x)=\dfrac{(2x+a)^3}{(x+5)^2}$, where $x\ne-5$ and $a\in\mathbb R^+$." "\n\n" r"When $x=1$, the tangent to the graph of $f$ makes an angle of $70^\circ$ to the horizontal.",
 parts=[P("(a)", 3, r"Find an expression for $f'(x)$, in terms of $a$."),
        P("(b)", 4, r"Find the two possible values of $a$.")],
 steps=[
  step("(a)", r"Quotient rule", ["(M1)", "A1"], r"$f'(x)=\dfrac{6(2x+a)^2(x+5)^2-2(2x+a)^3(x+5)}{(x+5)^4}$"),
  step("(a)", r"Simplify", ["A1"], r"$f'(x)=\dfrac{6(2x+a)^2(x+5)-2(2x+a)^3}{(x+5)^3}=\dfrac{2(x-a+15)(2x+a)^2}{(x+5)^3}$"),
  step("(b)", r"Gradient from the angle", ["(M1)", "(A1)"], r"$f'(1)=\tan70^\circ=2.74747\ldots$, i.e. $\dfrac{2(16-a)(2+a)^2}{216}=\tan70^\circ$."),
  step("(b)", r"Solve", ["A1", "A1"], r"$a=2.72844\ldots\approx2.73$ or $a=14.9696\ldots\approx15.0$", gdc=r"Graph both sides as functions of $a$ and find the intersections with $a>0$."),
 ],
 final=r"(a) $f'(x)=\frac{2(x-a+15)(2x+a)^2}{(x+5)^3}$; (b) $a=2.73$ or $a=15.0$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=8, subtopic="AHL 3.13", difficulty="Medium", pdf_page=8,
 statement=r"Consider the vectors $\boldsymbol a=\begin{pmatrix}-5\\7\end{pmatrix}$, $\boldsymbol b=\begin{pmatrix}-8\\9\end{pmatrix}$ and $\boldsymbol c=\begin{pmatrix}p\\-6\end{pmatrix}$, where $p\in\mathbb R$." "\n\n" r"The angle between $\boldsymbol a$ and $\boldsymbol c$ is equal to the angle between $\boldsymbol b$ and $\boldsymbol c$.",
 parts=[P("(a)(i)", 1, r"Find an expression, in terms of $p$, for $\boldsymbol a\cdot\boldsymbol c$."),
        P("(a)(ii)", 2, r"Find an expression, in terms of $p$, for $\boldsymbol b\cdot\boldsymbol c$."),
        P("(b)", 5, r"Find the value of $p$.")],
 steps=[
  step("(a)(i)", r"Scalar product", ["A1"], r"$\boldsymbol a\cdot\boldsymbol c=-5p-42$"),
  step("(a)(ii)", r"Scalar product", ["(M1)", "A1"], r"$\boldsymbol b\cdot\boldsymbol c=-8p-54$"),
  step("(b)", r"Cosine of each angle", ["(M1)", "(A1)"], r"$\cos\theta=\dfrac{-5p-42}{\sqrt{74}\sqrt{p^2+36}}$ and $\cos\theta=\dfrac{-8p-54}{\sqrt{145}\sqrt{p^2+36}}$"),
  step("(b)", r"Equate", ["(M1)", "(A1)"], r"$\dfrac{-5p-42}{\sqrt{74}}=\dfrac{-8p-54}{\sqrt{145}}$ (the factor $\sqrt{p^2+36}$ cancels)."),
  step("(b)", r"Solve", ["A1"], r"$p=4.78727\ldots\approx4.79$"),
 ],
 final=r"(a)(i) $-5p-42$; (a)(ii) $-8p-54$; (b) $p=4.79$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 1.10", difficulty="Hard", pdf_page=9, secondary=["SL 1.9"],
 statement=r"In the expansion of $\dfrac{1}{\sqrt{q-x^2}}$, where $q\in\mathbb Q^+$, the coefficient of $x^6$ is $5120$.",
 parts=[P("", 6, r"Find the value of $q$.")],
 steps=[
  step("", r"Rewrite", ["(M1)", "(A1)"], r"$\dfrac{1}{\sqrt{q-x^2}}=q^{-\frac12}\left(1-\dfrac{x^2}{q}\right)^{-\frac12}$"),
  step("", r"Term in $x^6$", ["(M1)", "(A1)"], r"The $x^6$ term uses $\left(-\frac{x^2}{q}\right)^3$: $q^{-\frac12}\cdot\dfrac{\left(-\frac12\right)\left(-\frac32\right)\left(-\frac52\right)}{3!}\left(-\dfrac{x^2}{q}\right)^3=\dfrac{5}{16}q^{-\frac72}x^6$."),
  step("", r"Equate and solve", ["(M1)", "A1"], r"$\dfrac{5}{16}q^{-\frac72}=5120\Rightarrow q^{-\frac72}=16\,384=2^{14}\Rightarrow q=2^{-4}=\dfrac{1}{16}$"),
 ],
 final=r"$q=\frac{1}{16}=0.0625$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=5, subtopic="AHL 1.10", difficulty="Medium", pdf_page=10, secondary=["SL 2.7"],
 statement=r"A class of students plays a tic-tac-toe competition among themselves. Each individual game in the competition involves only two students." "\n\n"
 r"Every student in the class is to play every other student twice. However, Stephen left the class after he had played only seven games. All other games, not involving Stephen, were played." "\n\n" r"By the end of the competition a total of $513$ games had been played.",
 parts=[P("", 5, r"Determine the number of students that were originally in the class.")],
 steps=[
  step("", r"Games without Stephen", ["(M1)", "(A1)"], r"With $n$ students originally, the other $n-1$ play ${}^{n-1}C_2\times2=(n-1)(n-2)$ games."),
  step("", r"Total", ["(M1)", "(A1)"], r"$(n-1)(n-2)+7=513\Rightarrow n^2-3n-504=0\Rightarrow(n-24)(n+21)=0$"),
  step("", r"Answer", ["A1"], r"$n=24$ students"),
 ],
 final=r"$24$ students", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=9, subtopic="AHL 5.14", difficulty="Hard", pdf_page=11, secondary=["AHL 3.9"], diagrams=[D + "11.png"],
 statement=r"An airplane, $\mathrm P$, is flying over horizontal ground at a constant height of $6$ km and travelling at a constant speed. It is approaching a runway, $[\mathrm{AB}]$, which is $2$ km in length." "\n\n"
 r"Let $\mathrm G$ be the point on the ground directly below the airplane. When $\mathrm{GA}=x$ km, the pilot's viewing angle of the runway, $\mathrm A\hat{\mathrm P}\mathrm B$, is $\theta$. This is shown in the diagram (not to scale)." "\n\n"
 r"When the viewing angle is $0.178$ radians, the rate at which the viewing angle is changing is $12.5$ radians per hour.",
 parts=[P("(a)", 2, r"Show that $\theta=\arctan\left(\dfrac{x+2}{6}\right)-\arctan\left(\dfrac{x}{6}\right)$."),
        P("(b)", 7, r"Find the speed of the airplane.")],
 steps=[
  step("(a)", r"Two right-angled triangles", ["M1", "A1"], r"Let $\alpha=\mathrm A\hat{\mathrm P}\mathrm G$. Then $\tan\alpha=\frac x6$ and $\tan(\theta+\alpha)=\frac{x+2}{6}$, so $\theta=\arctan\left(\frac{x+2}{6}\right)-\arctan\left(\frac x6\right)$."),
  step("(b)", r"Find $x$", ["(M1)", "(A1)"], r"$\arctan\left(\frac{x+2}{6}\right)-\arctan\left(\frac x6\right)=0.178\Rightarrow x=4.63047\ldots$", gdc=r"Solve graphically, taking the positive root."),
  step("(b)", r"Differentiate", ["(A1)", "(M1)"], r"$\dfrac{\mathrm d\theta}{\mathrm dt}=\left(\dfrac{6}{(x+2)^2+36}-\dfrac{6}{x^2+36}\right)\dfrac{\mathrm dx}{\mathrm dt}=-0.0294199\ldots\dfrac{\mathrm dx}{\mathrm dt}$"),
  step("(b)", r"Substitute", ["(A1)", "(M1)"], r"$12.5=-0.0294199\ldots\dfrac{\mathrm dx}{\mathrm dt}\Rightarrow\dfrac{\mathrm dx}{\mathrm dt}=-424.881\ldots$"),
  step("(b)", r"Speed", ["A1"], r"Speed $=425\text{ km h}^{-1}$ ($x$ decreases as the plane approaches)."),
 ],
 final=r"(a) shown; (b) $425\text{ km h}^{-1}$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=14, subtopic="SL 5.9", difficulty="Medium", pdf_page=12, secondary=["SL 5.1", "SL 5.5"],
 statement=r"Two athletes, Fiona and Lucy, compete in a $200$ metres race along a straight track." "\n\n"
 r"Fiona's velocity, in $\text{m s}^{-1}$, during the race can be modelled by $v(t)=\dfrac{8.14t}{\sqrt{t^2+0.2}}$, where $t\ge0$. Time, $t$, is measured in seconds from when the race starts." "\n\n"
 r"Lucy's velocity, in $\text{m s}^{-1}$, during the race can be modelled by $w(t)=\dfrac{8t}{\sqrt{t^2+0.3}}$, where $t\ge0$." "\n\n" r"Fiona completes the race and crosses the finishing line in front of Lucy.",
 parts=[P("(a)(i)", 1, r"Write down the value of $v(1)$."),
        P("(a)(ii)", 2, r"Find the time when Fiona's velocity is $5\text{ m s}^{-1}$."),
        P("(b)", 2, r"Find the time when Fiona's acceleration is $4\text{ m s}^{-2}$."),
        P("(c)(i)", 2, r"Write down the limit of $v(t)$ as $t$ approaches infinity."),
        P("(c)(ii)", 1, r"State a reason why the value in part (c)(i) is not valid in the context of this question."),
        P("(d)", 6, r"Find the distance Lucy is from the finishing line when Fiona completes the $200$ metres.")],
 steps=[
  step("(a)(i)", r"Evaluate", ["A1"], r"$v(1)=7.43076\ldots\approx7.43\text{ m s}^{-1}$"),
  step("(a)(ii)", r"Solve $v(t)=5$", ["(M1)", "A1"], r"$t=0.348114\ldots\approx0.348$ s"),
  step("(b)", r"Acceleration", ["(M1)", "A1"], r"$v'(t)=4\Rightarrow t=0.590930\ldots\approx0.591$ s", gdc=r"Graph the numerical derivative of $v$ and intersect it with $y=4$."),
  step("(c)(i)", r"Large $t$", ["(M1)", "A1"], r"$\displaystyle\lim_{t\to\infty}v(t)=8.14\text{ m s}^{-1}$"),
  step("(c)(ii)", r"Context", ["R1"], r"The race lasts only a finite time (it ends when Fiona crosses the line), so $t$ never approaches infinity."),
  step("(d)", r"Fiona's finishing time", ["(M1)", "(M1)", "(A1)"], r"$\displaystyle\int_0^{t_f}v(t)\,\mathrm dt=200\Rightarrow t_f=25.0132\ldots$ s"),
  step("(d)", r"Lucy's distance", ["(M1)", "(M1)"], r"$\displaystyle\int_0^{25.0132\ldots}w(t)\,\mathrm dt=195.772\ldots$ m"),
  step("(d)", r"Gap", ["A1"], r"$200-195.772\ldots=4.22788\ldots\approx4.23$ m"),
 ],
 final=r"(a)(i) $7.43\text{ m s}^{-1}$; (a)(ii) $0.348$ s; (b) $0.591$ s; (c)(i) $8.14$; (c)(ii) the race lasts a finite time; (d) $4.23$ m", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=18, subtopic="SL 4.8", difficulty="Medium", pdf_page=13, secondary=["SL 4.6", "SL 4.5"],
 statement=r"Amanda enters data from surveys into a database. It can be assumed that the accuracy of any survey entered is independent of all other surveys entered. From previous records, it is known that Amanda enters $8\%$ of the surveys inaccurately." "\n\n"
 r"On a different day Amanda enters data from $n$ surveys. On this day, the probability that at most six surveys were entered inaccurately is approximately $0.367$." "\n\n"
 r"Bryce and Carmen also enter data from surveys into the same database. It is known that surveys entered by Bryce and Carmen are inaccurate $6\%$ and $11\%$ of the time respectively. It can again be assumed that the accuracy of any survey entered is independent of all other surveys entered." "\n\n"
 r"From the surveys assigned to the three of them, Amanda enters $55\%$, Bryce $25\%$ and Carmen $20\%$." "\n\n"
 r"The following year, the accuracy of Amanda's and Bryce's work remained the same, as did the percentage of surveys entered by each of the three employees. However, Carmen's accuracy had improved and the probability that she entered a survey inaccurately was now $x\%$. The probability that a randomly selected survey had been entered inaccurately was now the same as the probability that Carmen made an error when entering a survey.",
 parts=[P("(a)(i)", 2, r"On a particular day Amanda enters data from $50$ surveys. Find the probability that Amanda entered at most six surveys inaccurately."),
        P("(a)(ii)", 3, r"Given that at most six surveys were entered inaccurately, find the probability that exactly four surveys were entered inaccurately."),
        P("(b)", 3, r"Find the value of $n$."),
        P("(c)(i)", 3, r"Find the probability that a randomly selected survey was entered inaccurately."),
        P("(c)(ii)", 3, r"Find the probability that a randomly selected survey was entered by Amanda, given that the survey was entered inaccurately."),
        P("(d)", 4, r"Find the value of $x$.")],
 steps=[
  step("(a)(i)", r"Binomial", ["(M1)", "A1"], r"$E\sim\mathrm B(50,0.08)$: $\mathrm P(E\le6)=0.898128\ldots\approx0.898$"),
  step("(a)(ii)", r"Conditional probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(E=4\mid E\le6)=\dfrac{\mathrm P(E=4)}{\mathrm P(E\le6)}=\dfrac{0.203654\ldots}{0.898128\ldots}=0.227$"),
  step("(b)", r"Table of values", ["(M1)", "(A1)", "A1"], r"For $E\sim\mathrm B(n,0.08)$: $n=93$ gives $0.378$, $n=94$ gives $0.366746\ldots$, $n=95$ gives $0.356$. So $n=94$.", gdc=r"Tabulate binomcdf$(n,0.08,6)$ for several values of $n$."),
  step("(c)(i)", r"Total probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(I)=0.55(0.08)+0.25(0.06)+0.2(0.11)=0.081$"),
  step("(c)(ii)", r"Bayes", ["(M1)", "(A1)", "A1"], r"$\mathrm P(A\mid I)=\dfrac{0.55\times0.08}{0.081}=0.543209\ldots\approx0.543$"),
  step("(d)", r"New total probability", ["(M1)", "(A1)"], r"$\mathrm P(I)=0.044+0.015+0.2\cdot\dfrac{x}{100}$"),
  step("(d)", r"Equate to Carmen's error rate", ["(M1)", "A1"], r"$\dfrac{x}{100}=0.059+0.2\cdot\dfrac{x}{100}\Rightarrow0.8\cdot\dfrac{x}{100}=0.059\Rightarrow x=7.375\approx7.38$"),
 ],
 final=r"(a)(i) $0.898$; (a)(ii) $0.227$; (b) $n=94$; (c)(i) $0.081$; (c)(ii) $0.543$; (d) $x=7.38$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 5.18", difficulty="Hard", pdf_page=14, secondary=["AHL 5.15", "SL 5.4"],
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=x^2-y-5$." "\n\n" r"Consider the family of curves that are solutions of the differential equation. The tangent at $x=-3$ is drawn for each of these curves.",
 parts=[P("(a)", 6, r"Find $\displaystyle\int(x^2-5)\mathrm e^x\,\mathrm dx$."),
        P("(b)", 4, r"By solving the differential equation, show that its solution can be expressed in the form $y=x^2-2x-3+C\mathrm e^{-x}$, where $C$ is a constant."),
        P("(c)", 5, r"Sketch the curve of the particular solution which passes through the point $(-3,\,2)$, for $-4\le x\le4$, clearly labelling the coordinates of any local maximum and minimum points."),
        P("(d)", 6, r"By considering the curve which passes through the point $(-3,\,p)$ and the curve which passes through the point $(-3,\,q)$, where $p,q\in\mathbb R$, $p\ne q$, show that all these tangents intersect at a common point, and state its coordinates.")],
 steps=[
  step("(a)", r"Integration by parts once", ["(M1)", "A1"], r"$\displaystyle\int(x^2-5)\mathrm e^x\,\mathrm dx=(x^2-5)\mathrm e^x-\int2x\mathrm e^x\,\mathrm dx$"),
  step("(a)", r"Integration by parts again", ["(M1)", "A1"], r"$\displaystyle\int2x\mathrm e^x\,\mathrm dx=2\left(x\mathrm e^x-\int\mathrm e^x\,\mathrm dx\right)=2(x\mathrm e^x-\mathrm e^x)$"),
  step("(a)", r"Simplify", ["(A1)", "A1"], r"$(x^2-5)\mathrm e^x-2x\mathrm e^x+2\mathrm e^x+c=(x^2-2x-3)\mathrm e^x+c$"),
  step("(b)", r"Integrating factor", ["(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}+y=x^2-5$, so the integrating factor is $\mathrm e^{\int1\,\mathrm dx}=\mathrm e^x$."),
  step("(b)", r"Integrate", ["M1", "A1"], r"$\dfrac{\mathrm d}{\mathrm dx}\left(\mathrm e^xy\right)=(x^2-5)\mathrm e^x\Rightarrow\mathrm e^xy=(x^2-2x-3)\mathrm e^x+C\Rightarrow y=x^2-2x-3+C\mathrm e^{-x}$"),
  step("(c)", r"Particular solution", ["(M1)", "(A1)"], r"$2=9+6-3+C\mathrm e^3\Rightarrow C=-10\mathrm e^{-3}=-0.497870\ldots$, so $y=x^2-2x-3-10\mathrm e^{-x-3}$."),
  step("(c)", r"Sketch", ["A1", "A1", "A1"], r"On $-4\le x\le4$ (from $(-4,-6.18)$ to $(4,4.99)$), the curve has two negative $x$-intercepts and one positive one, a local maximum at $(-2.70,\,2.28)$ and a local minimum at $(0.899,\,-4.19)$.", gdc=r"Graph the particular solution and use the maximum and minimum tools."),
  step("(d)", r"Gradients at $x=-3$", ["(M1)"], r"From the differential equation, $\frac{\mathrm dy}{\mathrm dx}=9-p-5=4-p$ at $(-3,p)$ and $4-q$ at $(-3,q)$."),
  step("(d)", r"Tangent equations", ["(M1)", "A1"], r"$y-p=(4-p)(x+3)$ and $y-q=(4-q)(x+3)$"),
  step("(d)", r"Solve simultaneously", ["(M1)", "A1"], r"Subtracting: $q-p=(x+3)(q-p)$, and since $p\ne q$, $x+3=1$, so $x=-2$."),
  step("(d)", r"Common point", ["A1"], r"Then $y=p+(4-p)=4$, which is independent of $p$, so every tangent passes through $(-2,\,4)$."),
 ],
 final=r"(a) $(x^2-2x-3)\mathrm e^x+c$; (b) shown; (c) maximum $(-2.70,\,2.28)$, minimum $(0.899,\,-4.19)$; (d) $(-2,\,4)$", ms_notes=r"In (c), marks are for: the approximate shape with correct $x$-intercepts, the labelled maximum and minimum, and the domain $-4\le x\le4$.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
