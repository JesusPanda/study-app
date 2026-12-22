from common import *
A = dict(year=2025, session="Nov", paper="P2", tz="TZ3", section="A", calculator=True)
B = dict(year=2025, session="Nov", paper="P2", tz="TZ3", section="B", calculator=True)
D = "assets/pages/math-aa/2025-Nov-P2-TZ3_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 3.6", difficulty="Easy", pdf_page=4, secondary=["SL 3.8"],
 statement=r"Consider the expression $3\cos2x+11\sin x$.",
 parts=[P("(a)", 2, r"Show that $3\cos2x+11\sin x=3+11\sin x-6\sin^2x$."),
        P("(b)", 3, r"Hence, or otherwise, solve the equation $3\cos2x+11\sin x-6=0$ for $0^\circ\le x\le180^\circ$.")],
 steps=[
  step("(a)", r"Double angle formula", ["M1", "A1"], r"$3\cos2x=3(1-2\sin^2x)=3-6\sin^2x$, so $3\cos2x+11\sin x=3+11\sin x-6\sin^2x$."),
  step("(b)", r"Quadratic in $\sin x$", ["(M1)"], r"$3+11\sin x-6\sin^2x-6=0\Rightarrow6\sin^2x-11\sin x+3=0\Rightarrow(3\sin x-1)(2\sin x-3)=0$. Since $\sin x\ne\frac32$, $\sin x=\frac13$."),
  step("(b)", r"Solutions", ["A1", "A1"], r"$x=19.4712\ldots^\circ\approx19.5^\circ$ or $x=180^\circ-19.47\ldots^\circ=160.528\ldots^\circ\approx161^\circ$"),
 ],
 final=r"(a) shown; (b) $x=19.5^\circ$, $161^\circ$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 4.3", difficulty="Medium", pdf_page=5, secondary=["SL 4.2"], diagrams=[D + "5.png"],
 statement=r"A teacher sets her class of $30$ pupils a quiz. Aiden and Brett were absent on the day of the quiz. The box and whisker diagram shows the results of the $28$ pupils who took the quiz on the day." "\n\n"
 r"Aiden and Brett take the quiz when they return. Aiden scores less than $6$. Brett scores more than $17$." "\n\n"
 r"The mean score of the $28$ pupils was $10.5$. The mean score for all $30$ pupils is now $10.6$. The range of scores for all $30$ pupils is $14$.",
 parts=[P("(a)", 1, r"Explain, briefly, why the median score for all $30$ pupils would still be $10.5$."),
        P("(b)", 5, r"Determine Aiden's score and Brett's score.")],
 steps=[
  step("(a)", r"One score below, one above", ["R1"], r"One new score is below all the others and one is above all of them, so the middle two scores (now the $15$th and $16$th) are the same two values as before, and the median stays $10.5$."),
  step("(b)", r"Totals", ["(M1)", "(A1)"], r"$30\times10.6-28\times10.5=318-294=24$, so $A+B=24$."),
  step("(b)", r"Range", ["(A1)"], r"Aiden has the lowest score and Brett the highest, so $B-A=14$."),
  step("(b)", r"Solve", ["(M1)", "A1"], r"Aiden scored $5$ and Brett scored $19$."),
 ],
 final=r"(a) the two middle values are unchanged; (b) Aiden $5$, Brett $19$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 3.4", difficulty="Medium", pdf_page=6, diagrams=[D + "6.png"],
 statement=r"Consider a circle and a sector. The radius of the circle is $8$ mm. The radius of the sector is $r$ mm and the acute angle at the centre is $\theta$ radians, as shown in the diagram (not to scale)." "\n\n"
 r"The perimeter of the sector is $1.5$ times the circumference of the circle." "\n\n" r"It is given that the area of the circle is the same as the area of the sector.",
 parts=[P("(a)", 3, r"Show that $r=\dfrac{24\pi}{2+\theta}$."),
        P("(b)", 3, r"Determine the value of $\theta$.")],
 steps=[
  step("(a)", r"Perimeter", ["A1", "(M1)", "A1"], r"$1.5\times16\pi=24\pi$, and the sector perimeter is $r\theta+2r$. So $r(2+\theta)=24\pi$, i.e. $r=\dfrac{24\pi}{2+\theta}$."),
  step("(b)", r"Equal areas", ["(A1)"], r"$64\pi=\tfrac12\theta\left(\dfrac{24\pi}{2+\theta}\right)^2$"),
  step("(b)", r"Solve", ["(M1)", "A1"], r"This is a quadratic in $\theta$; the acute solution is $\theta=0.411273\ldots\approx0.411$.", gdc=r"Solve graphically, choosing $0<\theta<\frac{\pi}{2}$."),
 ],
 final=r"(a) shown; (b) $\theta=0.411$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 4.9", difficulty="Medium", pdf_page=7,
 statement=r"A garden centre sells seeds for two varieties of sunflowers: large and giant." "\n\n"
 r"The heights of large sunflowers are normally distributed with mean $\mu$ and standard deviation $\sigma$. It is known that $25\%$ of large sunflowers have a height of over $180$ cm." "\n\n"
 r"The heights of giant sunflowers are also normally distributed. The giant sunflowers have a mean height that is $35$ cm more than that of the large sunflowers and a standard deviation that is double that of the large sunflowers. It is known that $98\%$ of giant sunflowers have a height greater than $180$ cm.",
 parts=[P("(a)", 3, r"Given that $\mu+A\sigma=180$, where $A\in\mathbb R$, find the value of $A$."),
        P("(b)", 4, r"Determine $\mu$ and $\sigma$.")],
 steps=[
  step("(a)", r"Upper quartile", ["(M1)", "(A1)", "A1"], r"$\mathrm P(H>180)=0.25$, so $\dfrac{180-\mu}{\sigma}=0.674489\ldots$, i.e. $A=0.674$."),
  step("(b)", r"Giant sunflowers", ["(A1)", "(A1)"], r"$G\sim\mathrm N(\mu+35,\,(2\sigma)^2)$, and $\mathrm P(G>180)=0.98$ gives $\dfrac{180-\mu-35}{2\sigma}=-2.05374\ldots$"),
  step("(b)", r"Solve simultaneously", ["(M1)", "A1"], r"$\mu+0.674489\sigma=180$ and $\mu-4.10749\sigma=145$ give $\sigma=7.31913\ldots\approx7.32$ and $\mu=175.063\ldots\approx175$."),
 ],
 final=r"(a) $A=0.674$; (b) $\mu=175$, $\sigma=7.32$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="AHL 5.16", difficulty="Medium", pdf_page=8, secondary=["SL 1.5"], diagrams=[D + "8.png"],
 statement=r"Consider the function $f(x)=\mathrm e^{\frac{3x}{4}}$, where $x\ge0$." "\n\n" r"The region enclosed by the curve $y=f(x)$, the line $y=8$ and the $y$-axis is rotated by $2\pi$ radians about the $y$-axis to form a solid. This is shown in the diagrams.",
 parts=[P("", 5, r"Find the volume of the solid formed.")],
 steps=[
  step("", r"Express $x$ in terms of $y$", ["(M1)", "(A1)"], r"$x=\tfrac43\ln y$"),
  step("", r"Volume integral", ["(M1)", "(A1)"], r"The curve meets the $y$-axis at $y=1$: $V=\pi\displaystyle\int_1^8\left(\tfrac43\ln y\right)^2\mathrm dy$"),
  step("", r"Evaluate", ["A1"], r"$V=85.5716\ldots\approx85.6$ cubic units"),
 ],
 final=r"$85.6$ cubic units", ms_notes=r"The lower limit is $y=f(0)=1$, not $0$.")

Q6 = problem(**A, qnum=6, marks=7, subtopic="SL 2.7", difficulty="Hard", pdf_page=9, secondary=["SL 2.10"],
 statement=r"Consider the quadratic polynomial given by $P(x)=2x^2+qx+r$ where $q,r\in\mathbb R$. The equation $P(x)=0$ has roots $\alpha$ and $\beta$, where $\alpha,\beta\in\mathbb R$." "\n\n" r"When $P(x)$ is divided by $(x+1)$, the remainder is $12$.",
 parts=[P("", 7, r"Given that $\alpha^2+\beta^2=\dfrac{37}{4}$, find the value of $q$ and the value of $r$.")],
 steps=[
  step("", r"Remainder theorem", ["(M1)", "A1"], r"$P(-1)=2-q+r=12\Rightarrow r-q=10$"),
  step("", r"Sum and product of roots", ["A1", "(M1)"], r"$\alpha+\beta=-\frac q2$, $\alpha\beta=\frac r2$, and $\alpha^2+\beta^2=(\alpha+\beta)^2-2\alpha\beta=\dfrac{q^2}{4}-r$."),
  step("", r"Equation in $q$ and $r$", ["A1"], r"$\dfrac{q^2}{4}-r=\dfrac{37}{4}\Rightarrow q^2-4r=37$"),
  step("", r"Solve", ["(M1)", "A1"], r"$q^2-4(q+10)=37\Rightarrow q^2-4q-77=0\Rightarrow q=-7$ or $q=11$. If $q=11$, $r=21$ and $q^2-8r<0$ (no real roots), so this is rejected. Hence $q=-7$, $r=3$."),
 ],
 final=r"$q=-7$, $r=3$", ms_notes=r"$q=11$, $r=21$ must be rejected because the roots must be real.")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 1.16", difficulty="Medium", pdf_page=10,
 statement=r"Consider the following two equations." "\n\n" r"$$2x+6y-8z=13,\qquad3x-y+3z=12.$$" "\n\n" r"Consider a third equation $ax+12y-16z=k$, where $a,k\in\mathbb R$.",
 parts=[P("(a)", 2, r"Determine the general solution giving the answer in parametric form."),
        P("(b)", 2, r"In the case where $a=3$ and $k=-3$, determine the unique solution to the system of three equations."),
        P("(c)(i)", 1, r"Write down the value of $a$ for which there is no unique solution to the system of three equations."),
        P("(c)(ii)", 1, r"Hence, write down the corresponding value of $k$ for which there is an infinite number of solutions to the system of three equations.")],
 steps=[
  step("(a)", r"Row reduce", ["(M1)", "A1"], r"With $z=t$: $x=\dfrac{17}{4}-\dfrac12t$, $y=\dfrac34+\dfrac32t$, $z=t$ (or equivalent)."),
  step("(b)", r"Solve the $3\times3$ system", ["(M1)", "A1"], r"$x=29$, $y=-73.5$, $z=-49.5$", gdc=r"Use the simultaneous equation solver."),
  step("(c)(i)", r"Dependent rows", ["A1"], r"$12y-16z=2(6y-8z)$, so the third equation is a multiple of the first when $a=4$."),
  step("(c)(ii)", r"Consistent", ["A1"], r"$k=2\times13=26$"),
 ],
 final=r"(a) $x=\frac{17}{4}-\frac t2$, $y=\frac34+\frac{3t}{2}$, $z=t$; (b) $(29,\,-73.5,\,-49.5)$; (c)(i) $a=4$; (c)(ii) $k=26$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 1.10", difficulty="Easy", pdf_page=11,
 statement=r"Malik owns $15$ recipe books which he bought while travelling." "\n\n" r"Malik's books were bought in three continents. Six books are from Asia, five from Europe and four from Africa." "\n\n" r"Malik decides to arrange the books on the shelf so that the books from each of the continents are grouped together." "\n\n" r"Malik chooses four books, all from the same continent.",
 parts=[P("(a)", 1, r"Find the number of different ways of arranging the books in a line on a shelf."),
        P("(b)", 3, r"Determine the number of different ways that Malik can arrange the books with each continent grouped together."),
        P("(c)", 3, r"Determine the number of different choices of four books, all from the same continent, Malik could make.")],
 steps=[
  step("(a)", r"All arrangements", ["A1"], r"$15!=1.30767\ldots\times10^{12}\approx1.31\times10^{12}$"),
  step("(b)", r"Within and between groups", ["(M1)", "(M1)", "A1"], r"$6!\times5!\times4!\times3!=12\,441\,600$"),
  step("(c)", r"Three separate cases", ["(M1)", "(M1)", "A1"], r"${}^6C_4+{}^5C_4+{}^4C_4=15+5+1=21$"),
 ],
 final=r"(a) $15!\approx1.31\times10^{12}$; (b) $12\,441\,600$; (c) $21$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=5, subtopic="AHL 1.15", difficulty="Medium", pdf_page=12,
 statement=r"Consider positive real numbers $x$ and $y$.",
 parts=[P("", 5, r"Prove by contradiction that $\sqrt{2xy}\le\dfrac12(2x+y)$ for all $x,y\in\mathbb R^+$.")],
 steps=[
  step("", r"Assume the opposite", ["M1"], r"Assume that $\sqrt{2xy}>\tfrac12(2x+y)$ for some $x,y\in\mathbb R^+$."),
  step("", r"Square both sides", ["M1"], r"Both sides are positive, so squaring is valid: $2xy>\tfrac14(2x+y)^2$."),
  step("", r"Rearrange", ["A1", "A1"], r"$8xy>4x^2+4xy+y^2\Rightarrow0>4x^2-4xy+y^2=(2x-y)^2$"),
  step("", r"Contradiction", ["R1"], r"A square cannot be negative, so this is a contradiction. Therefore $\sqrt{2xy}\le\tfrac12(2x+y)$ for all $x,y\in\mathbb R^+$."),
 ],
 final=r"Proof by contradiction: the assumption leads to $(2x-y)^2<0$", ms_notes=r"State the assumption explicitly, and justify squaring by positivity.")

Q10 = problem(**B, qnum=10, marks=17, subtopic="SL 5.9", difficulty="Hard", pdf_page=13, secondary=["SL 1.8", "SL 2.10"], diagrams=[D + "13.png"],
 statement=r"A particle $P$ moves in a straight line so that its displacement, $s$ cm, from a fixed point $\mathrm O$ at time $t$ seconds is given by $s(t)=2^{\left(1-\frac t5\right)}\sin\left(\dfrac{2\pi t}{3}\right)$, where $t\ge0$. The diagram shows part of the graph of $y=s(t)$." "\n\n"
 r"The first time that $P$ returns and passes through $\mathrm O$ is when $t=T$. The particle passes through $\mathrm O$ every $T$ seconds." "\n\n"
 r"A sequence $u_1,u_2,u_3,\ldots$ is formed where $u_1,u_2,u_3,\ldots$ are the largest **distances** from $\mathrm O$ in each of the intervals $0<t<T$, $T<t<2T$, $2T<t<3T,\ldots$ respectively. It is known that $u_1,u_2,u_3,\ldots$ form a geometric sequence.",
 parts=[P("(a)(i)", 2, r"Find the maximum displacement of $P$ from $\mathrm O$."),
        P("(a)(ii)", 3, r"Find the maximum velocity of $P$."),
        P("(b)(i)", 2, r"Find the minimum value of the displacement function $s(t)$."),
        P("(b)(ii)", 1, r"Find the displacement of $P$ from $\mathrm O$ when $t=3.5$."),
        P("(c)", 3, r"Hence, determine the **total distance** travelled by $P$ in the first $3.5$ seconds."),
        P("(d)", 1, r"Write down the value of $T$."),
        P("(e)(i)", 2, r"Determine the value of the common ratio $r$ of this geometric sequence."),
        P("(e)(ii)", 3, r"Calculate the **total distance** travelled by the particle if it were to continue to move in this way indefinitely.")],
 steps=[
  step("(a)(i)", r"First maximum", ["(M1)", "A1"], r"The maximum is at $t=0.718442\ldots$, where $s=1.80645\ldots\approx1.81$ cm."),
  step("(a)(ii)", r"Largest gradient", ["(M1)", "(M1)", "A1"], r"$v=\frac{\mathrm ds}{\mathrm dt}$ is greatest at $t=0$ (the steepest point of the graph): $v(0)=2\cdot\frac{2\pi}{3}=\dfrac{4\pi}{3}\approx4.19\text{ cm s}^{-1}$."),
  step("(b)(i)", r"First minimum", ["(M1)", "A1"], r"At $t=2.21844\ldots$, $s=-1.46729\ldots\approx-1.47$."),
  step("(b)(ii)", r"Evaluate", ["A1"], r"$s(3.5)=1.06620\ldots\approx1.07$ cm"),
  step("(c)", r"Sum the legs of the motion", ["(M1)", "(A1)", "A1"], r"Out to $1.806$ and back to $\mathrm O$, out to $-1.467$ and back, then out to $1.066$ (the next maximum is after $t=3.5$): $2(1.80645\ldots)+2(1.46729\ldots)+1.06620\ldots=7.61369\ldots\approx7.61$ cm."),
  step("(d)", r"Zero of $\sin$", ["A1"], r"$T=1.5$"),
  step("(e)(i)", r"Ratio of successive extremes", ["(M1)", "A1"], r"$r=\dfrac{u_2}{u_1}=\dfrac{1.46729\ldots}{1.80645\ldots}=0.812252\ldots\approx0.812$ (that is, $2^{-0.3}$)."),
  step("(e)(ii)", r"Sum to infinity, doubled", ["(M1)", "(M1)", "A1"], r"In each interval the particle goes out and back, so the total is $2S_\infty=2\times\dfrac{1.80645\ldots}{1-0.812252\ldots}=19.2433\ldots\approx19.2$ cm."),
 ],
 final=r"(a)(i) $1.81$ cm; (a)(ii) $\frac{4\pi}{3}\approx4.19\text{ cm s}^{-1}$; (b)(i) $-1.47$; (b)(ii) $1.07$ cm; (c) $7.61$ cm; (d) $T=1.5$; (e)(i) $0.812$; (e)(ii) $19.2$ cm", ms_notes=r"In (e)(ii), each $u_n$ is travelled twice (out and back).")

Q11 = problem(**B, qnum=11, marks=17, subtopic="AHL 4.14", difficulty="Medium", pdf_page=15, secondary=["SL 4.6", "SL 5.5"],
 statement=r"The lengths, in metres, of jumps in a long jump competition can be modelled by a continuous random variable $X$ with probability density function $f$ defined by" "\n\n"
 r"$$f(x)=\begin{cases}0, & x<3\\ a(x-3)^3+b(x-3)^2, & 3\le x\le9\\ 0, & x>9\end{cases}$$" "\n\n" r"where $a,b\in\mathbb R$, $a,b\ne0$." "\n\n"
 r"It is given that $f(9)=0$." "\n\n" r"Matt has the final jump in the competition. He needs to jump at least $8.52$ m to win the competition.",
 parts=[P("(a)", 4, r"Show that $324a+72b=1$."),
        P("(b)(i)", 2, r"Show that $6a+b=0$."),
        P("(b)(ii)", 2, r"Determine the value of $a$ and the value of $b$."),
        P("(c)", 5, r"Show that the median of $X$ is less than the mode of $X$."),
        P("(d)", 4, r"Given that he jumps over $8$ m, use the model to find the probability that he wins the competition.")],
 steps=[
  step("(a)", r"Total probability", ["M1", "M1"], r"$\displaystyle\int_3^9\left(a(x-3)^3+b(x-3)^2\right)\mathrm dx=1$"),
  step("(a)", r"Integrate", ["A1", "A1"], r"$\left[\dfrac a4(x-3)^4+\dfrac b3(x-3)^3\right]_3^9=\dfrac a4(1296)+\dfrac b3(216)=324a+72b=1$"),
  step("(b)(i)", r"Use $f(9)=0$", ["M1", "A1"], r"$216a+36b=0\Rightarrow6a+b=0$"),
  step("(b)(ii)", r"Solve", ["(M1)", "A1"], r"$b=-6a$: $324a-432a=1\Rightarrow a=-\dfrac{1}{108}$, $b=\dfrac{1}{18}$"),
  step("(c)", r"Mode", ["(M1)", "A1"], r"The maximum of $f$ is at $(7,\,0.296\ldots)$, so the mode is $7$."),
  step("(c)", r"Compare the median", ["(M1)", "A1", "R1"], r"$\displaystyle\int_3^7f(x)\,\mathrm dx=0.592592\ldots>0.5$, so half the probability is reached before $x=7$. Hence median $<$ mode."),
  step("(d)", r"Conditional probability", ["(M1)", "(M1)"], r"$\mathrm P(X>8.52\mid X>8)=\dfrac{\mathrm P(X>8.52)}{\mathrm P(X>8)}$"),
  step("(d)", r"Evaluate", ["(A1)", "A1"], r"$=\dfrac{0.0344268\ldots}{0.131944\ldots}=0.260919\ldots\approx0.261$"),
 ],
 final=r"(a), (b)(i) shown; (b)(ii) $a=-\frac{1}{108}$, $b=\frac{1}{18}$; (c) mode $7$, $\mathrm P(X<7)\approx0.593>0.5$; (d) $0.261$", ms_notes=r"In (d), $0.263$ results from using 3 s.f. values of $a$ and $b$.")

Q12 = problem(**B, qnum=12, marks=22, subtopic="AHL 5.18", difficulty="Hard", pdf_page=16, secondary=["AHL 5.17", "AHL 1.11", "AHL 5.14"],
 statement=r"Consider the following homogeneous differential equation" "\n\n" r"$$\left(x^2+xy\right)\frac{\mathrm dy}{\mathrm dx}=x^2+xy-3y^2\quad\text{where }x>0\text{ and }y>\frac x2.$$" "\n\n" r"It is given that $y=\dfrac32$ when $x=1$.",
 parts=[P("(a)(i)", 1, r"Find the value of $\dfrac{\mathrm dy}{\mathrm dx}$ when $x=1$."),
        P("(a)(ii)", 3, r"Use Euler's method with two equal steps to estimate the value of $y$ when $x=1.4$."),
        P("(a)(iii)", 2, r"Hence, state the concavity of the solution curve for $1\le x\le1.4$. You may assume that the concavity does not change in this interval. Give a reason for your answer."),
        P("(b)(i)", 4, r"Show that $\left(x^2+xy\right)\dfrac{\mathrm d^2y}{\mathrm dx^2}=2x+y-x\left(\dfrac{\mathrm dy}{\mathrm dx}\right)^2-(x+7y)\dfrac{\mathrm dy}{\mathrm dx}$."),
        P("(b)(ii)", 2, r"Find the value of $\dfrac{\mathrm d^2y}{\mathrm dx^2}$ when $x=1$."),
        P("(c)", 2, r"Determine constants $A,B\in\mathbb R$ such that $\dfrac{1+v}{1-4v^2}=\dfrac{A}{1-2v}+\dfrac{B}{1+2v}$."),
        P("(d)", 8, r"By solving the differential equation, show that $x^6(2y-x)^3=2(x+2y)$.")],
 steps=[
  step("(a)(i)", r"Substitute $(1,\,1.5)$", ["A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{1+1.5-6.75}{1+1.5}=-1.7$"),
  step("(a)(ii)", r"Euler with $h=0.2$", ["(M1)", "(A1)", "A1"], r"$y_1=1.5+0.2(-1.7)=1.16$ at $x=1.2$; $y_2=1.16+0.2(-0.425423\ldots)=1.07491\ldots\approx1.07$ at $x=1.4$."),
  step("(a)(iii)", r"Concavity", ["R1", "A1"], r"The gradient increases (from $-1.7$ to $-0.425$), so the curve is concave up."),
  step("(b)(i)", r"Differentiate implicitly", ["M1", "M1"], r"$\left(x^2+xy\right)\dfrac{\mathrm d^2y}{\mathrm dx^2}+\left(2x+y+x\dfrac{\mathrm dy}{\mathrm dx}\right)\dfrac{\mathrm dy}{\mathrm dx}=2x+y+x\dfrac{\mathrm dy}{\mathrm dx}-6y\dfrac{\mathrm dy}{\mathrm dx}$"),
  step("(b)(i)", r"Rearrange", ["A1", "A1"], r"$\left(x^2+xy\right)\dfrac{\mathrm d^2y}{\mathrm dx^2}=2x+y-x\left(\dfrac{\mathrm dy}{\mathrm dx}\right)^2-(x+7y)\dfrac{\mathrm dy}{\mathrm dx}$"),
  step("(b)(ii)", r"Substitute", ["(M1)", "A1"], r"$2.5\dfrac{\mathrm d^2y}{\mathrm dx^2}=2+1.5-2.89+11.5(1.7)=20.16\Rightarrow\dfrac{\mathrm d^2y}{\mathrm dx^2}=8.064$"),
  step("(c)", r"Partial fractions", ["(M1)", "A1"], r"$1+v=A(1+2v)+B(1-2v)$: $v=\frac12$ gives $A=\frac34$; $v=-\frac12$ gives $B=\frac14$."),
  step("(d)", r"Substitute $y=vx$", ["M1", "A1"], r"$(1+v)\left(v+x\dfrac{\mathrm dv}{\mathrm dx}\right)=1+v-3v^2\Rightarrow(1+v)x\dfrac{\mathrm dv}{\mathrm dx}=1-4v^2$"),
  step("(d)", r"Separate and integrate", ["A1", "M1", "A1"], r"$\displaystyle\int\frac{1+v}{1-4v^2}\,\mathrm dv=\int\frac{\mathrm dx}{x}$, so $-\tfrac38\ln(2v-1)+\tfrac18\ln(2v+1)=\ln x+c$ (using $2v>1$)."),
  step("(d)", r"Initial condition", ["M1", "A1"], r"At $x=1$, $v=1.5$: $c=-\tfrac38\ln2+\tfrac18\ln4=-\tfrac18\ln2$."),
  step("(d)", r"Simplify", ["A1"], r"Multiplying by $8$: $\ln\dfrac{2(2v+1)}{(2v-1)^3}=8\ln x$, so $2(2v+1)=x^8(2v-1)^3$. With $v=\frac yx$: $\dfrac{2(x+2y)}{x}=\dfrac{x^8(2y-x)^3}{x^3}$, giving $x^6(2y-x)^3=2(x+2y)$."),
 ],
 final=r"(a)(i) $-1.7$; (a)(ii) $1.07$; (a)(iii) concave up; (b)(ii) $8.064$; (c) $A=\frac34$, $B=\frac14$; (d) shown", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
