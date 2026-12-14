from common import *
A = dict(year=2023, session="May", paper="P2", tz="TZ2", section="A", calculator=True)
B = dict(year=2023, session="May", paper="P2", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2023-May-P2-TZ2_p"

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 4.4", difficulty="Easy", pdf_page=3,
 statement=r"A botanist is conducting an experiment which studies the growth of plants. The heights of the plants are measured on seven different days. The table shows the number of days, $d$, that the experiment has been running and the average height, $h$ cm, of the plants on each of those days." "\n\n" "| Number of days ($d$) | $2$ | $5$ | $13$ | $24$ | $33$ | $37$ | $42$ |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n| Average height ($h$) | $10$ | $16$ | $30$ | $59$ | $76$ | $79$ | $82$ |" "\n\n" r"The value of Pearson's product-moment correlation coefficient, $r$, for this data is $0.991$, correct to three significant figures.",
 parts=[P("(a)", 2, r"The regression line of $h$ on $d$ for this data can be written in the form $h=ad+b$. Find the value of $a$ and the value of $b$."),
        P("(b)", 2, r"Use your regression line to estimate the average height of the plants when the experiment has been running for $20$ days.")],
 steps=[
  step("(a)", r"Linear regression", ["A1", "A1"], r"$a=1.93258\ldots\approx1.93$ and $b=7.21662\ldots\approx7.22$"),
  step("(b)", r"Substitute $d=20$", ["(M1)", "A1"], r"$h=1.93258\ldots(20)+7.21662\ldots=45.9$ cm"),
 ],
 final=r"(a) $a=1.93,\ b=7.22$; (b) $45.9$ cm", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 3.2", difficulty="Medium", pdf_page=4, secondary=["SL 3.3"], diagrams=[D + "4.png"],
 statement=r"The diagram shows two buildings situated on level ground. From point $\mathrm P$ on the ground directly between the two buildings, the angle of elevation to the top of each building is $\theta$." "\n\n" r"The distance from $\mathrm P$ to point $\mathrm A$ at the top of the taller building is $150$ metres. The distance from $\mathrm P$ to point $\mathrm B$ at the top of the shorter building is $90$ metres. The distance between $\mathrm A$ and $\mathrm B$ is $154$ metres." "\n\n" r"Find the height, $h$, of the taller building.",
 parts=[P("", 6, r"Find the height, $h$, of the taller building.")],
 steps=[
  step("", r"Cosine rule for $\mathrm A\hat{\mathrm P}\mathrm B$", ["(M1)", "(A1)"], r"$\cos\mathrm A\hat{\mathrm P}\mathrm B=\dfrac{150^2+90^2-154^2}{2(150)(90)}$, so $\mathrm A\hat{\mathrm P}\mathrm B=75.2286\ldots^\circ$."),
  step("", r"Find $\theta$", ["(M1)", "(A1)"], r"The angles at $\mathrm P$ on a straight line sum to $180^\circ$: $2\theta+75.2286\ldots=180$, so $\theta=52.3856\ldots^\circ$."),
  step("", r"Right-angled triangle", ["(M1)", "A1"], r"$h=150\sin\theta=118.82\ldots\approx119$ m"),
 ],
 final=r"$h=119$ m", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=8, subtopic="SL 4.9", difficulty="Easy", pdf_page=5, secondary=["SL 4.8"],
 statement=r"The weights, $W$ grams, of bags of rice packaged in a factory can be modelled by a normal distribution with mean $204$ grams and standard deviation $5$ grams." "\n\n" r"According to this model, $80\%$ of the bags of rice weigh between $w$ grams and $210$ grams.",
 parts=[P("(a)", 2, r"A bag of rice is selected at random. Find the probability that it weighs more than $210$ grams."),
        P("(b)", 2, r"Find the probability that a randomly selected bag of rice weighs less than $w$ grams."),
        P("(c)", 2, r"Find the value of $w$."),
        P("(d)", 2, r"Ten bags of rice are selected at random. Find the probability that exactly one of the bags weighs less than $w$ grams.")],
 steps=[
  step("(a)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(W>210)=0.115069\ldots\approx0.115$"),
  step("(b)", r"Complement", ["(M1)", "A1"], r"$\mathrm P(W<w)=1-0.8-0.115069\ldots=0.0849$"),
  step("(c)", r"Inverse normal", ["(M1)", "A1"], r"$w=\text{invNorm}(0.084930\ldots,\,204,\,5)=197$ g"),
  step("(d)", r"Binomial", ["(M1)", "A1"], r"$X\sim\mathrm B(10,\,0.0849302\ldots)$, so $\mathrm P(X=1)=0.382$."),
 ],
 final=r"(a) $0.115$; (b) $0.0849$; (c) $197$ g; (d) $0.382$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 1.9", difficulty="Medium", pdf_page=6, secondary=["SL 1.3"],
 statement=r"The expansion of $(x+h)^8$, where $h\in\mathbb Q^+$, can be written as $x^8+ax^7+bx^6+cx^5+dx^4+\cdots+h^8$, where $a,b,c,d,\ldots\in\mathbb R$." "\n\n" r"Given that the coefficients $a$, $b$ and $d$ are the first three terms of a geometric sequence, find the value of $h$.",
 parts=[P("", 7, r"Find the value of $h$.")],
 steps=[
  step("", r"Coefficients", ["(M1)", "A1", "A1", "A1"], r"$a=\binom81h=8h$, $b=\binom82h^2=28h^2$, $d=\binom84h^4=70h^4$"),
  step("", r"Common ratio", ["(M1)", "(A1)"], r"$\dfrac{28h^2}{8h}=\dfrac{70h^4}{28h^2}$, so $\dfrac{7h}{2}=\dfrac{5h^2}{2}$."),
  step("", r"Solve", ["A1"], r"$h=\dfrac75=1.4$ (since $h>0$)"),
 ],
 final=r"$h=1.4$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 5.9", difficulty="Medium", pdf_page=7, diagrams=[D + "7.png"],
 statement=r"A particle moves in a straight line such that its velocity, $v\text{ m s}^{-1}$, at time $t$ seconds is given by $v(t)=4\mathrm e^{-t/3}\cos\left(\dfrac t2-\dfrac\pi4\right)$, for $0\le t\le4\pi$. The graph of $v$ is shown in the diagram." "\n\n" r"Let $t_1$ be the first time when the particle's acceleration is zero. Let $t_2$ be the second time when the particle is instantaneously at rest.",
 parts=[P("(a)", 2, r"Find the value of $t_1$."),
        P("(b)", 2, r"Find the value of $t_2$."),
        P("(c)", 2, r"Find the distance travelled by the particle between $t=t_1$ and $t=t_2$.")],
 steps=[
  step("(a)", r"Local maximum of $v$", ["(M1)", "A1"], r"$v'(t)=0$ at the first local maximum: $t_1=0.395$ s $\left(=\arctan\frac{5}{12}\right)$.", gdc=r"Graph $v$ and use the maximum function."),
  step("(b)", r"Zeros of $v$", ["(M1)", "A1"], r"$v=0$ when $\dfrac t2-\dfrac\pi4=\dfrac\pi2,\dfrac{3\pi}{2},\ldots$, so $t=\dfrac{3\pi}{2},\dfrac{7\pi}{2}$. Then $t_2=\dfrac{7\pi}{2}\approx11.0$ s."),
  step("(c)", r"Integrate the speed", ["(M1)", "A1"], r"$\displaystyle\int_{t_1}^{t_2}|v(t)|\,\mathrm dt=6.53806\ldots+1.29313\ldots=7.83$ m"),
 ],
 final=r"(a) $0.395$ s; (b) $\frac{7\pi}{2}\approx11.0$ s; (c) $7.83$ m", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=8, subtopic="AHL 3.18", difficulty="Medium", pdf_page=8, secondary=["AHL 3.14", "AHL 3.13"],
 statement=r"Consider the two planes $\Pi_1:\ 2x-y+2z=6$ and $\Pi_2:\ 4x+3y-z=2$. Let $L$ be the line of intersection of $\Pi_1$ and $\Pi_2$.",
 parts=[P("(a)", 3, r"Verify that a vector equation of $L$ is $\boldsymbol r=\begin{pmatrix}0\\2\\4\end{pmatrix}+\lambda\begin{pmatrix}1\\-2\\-2\end{pmatrix}$, where $\lambda\in\mathbb R$."),
        P("(b)", 5, r"Find the coordinates of the point $\mathrm P$ on $L$ that is nearest to the origin.")],
 steps=[
  step("(a)", r"Substitute the general point", ["(M1)", "A1", "A1"], r"The general point is $(\lambda,\,2-2\lambda,\,4-2\lambda)$. $\Pi_1$: $2\lambda-(2-2\lambda)+2(4-2\lambda)=6$ ✓. $\Pi_2$: $4\lambda+3(2-2\lambda)-(4-2\lambda)=2$ ✓. Both hold for all $\lambda$."),
  step("(b)", r"Perpendicular condition", ["(M1)", "(A1)"], r"$\overrightarrow{\mathrm{OP}}\cdot\boldsymbol d=0$: $\lambda-2(2-2\lambda)-2(4-2\lambda)=0$"),
  step("(b)", r"Solve", ["A1", "A1"], r"$9\lambda-12=0$, so $\lambda=\dfrac43$."),
  step("(b)", r"Coordinates", ["A1"], r"$\mathrm P\left(\dfrac43,\,-\dfrac23,\,\dfrac43\right)$"),
 ],
 final=r"(b) $\left(\frac43,-\frac23,\frac43\right)$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 5.16", difficulty="Medium", pdf_page=9, secondary=["AHL 3.9"],
 statement=r"A function $f$ is defined as $f(x)=\arctan(x-2)$, where $2\le x\le2+\sqrt3$." "\n\n" r"The region bounded by the curve, the $y$-axis, the $x$-axis and the line $y=\dfrac\pi3$ is rotated $360^\circ$ about the $y$-axis to form a solid of revolution." "\n\n" r"Find the volume of the solid.",
 parts=[P("", 5, r"Find the volume of the solid.")],
 steps=[
  step("", r"Make $x$ the subject", ["(M1)", "(A1)"], r"$y=\arctan(x-2)$, so $x=\tan y+2$."),
  step("", r"Volume about the $y$-axis", ["(M1)", "(A1)"], r"$V=\pi\displaystyle\int_0^{\pi/3}(\tan y+2)^2\,\mathrm dy$"),
  step("", r"Evaluate", ["A1"], r"$V=24.0$ $\left(=\pi\left(4\ln2+\pi+\sqrt3\right)\right)$"),
 ],
 final=r"$24.0$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="SL 2.8", difficulty="Hard", pdf_page=10, secondary=["SL 2.10", "SL 3.5"],
 statement=r"A function $g$ is defined by $g(x)=\dfrac{2x-5}{x^2-3}$, where $x\in\mathbb R$, $x\neq\pm\sqrt3$." "\n\n" r"A function $h$ is defined by $h(x)=g(|x|)\cos t$, where $x\in\mathbb R$, $x\neq\pm\sqrt3$ and $t$ is a constant with $\dfrac\pi2<t\le\pi$.",
 parts=[P("(a)", 4, r"Determine the range of $g$."),
        P("(b)", 3, r"Find the set of values of $x$ such that $h(x)\le0$.")],
 steps=[
  step("(a)", r"Turning points", ["(M1)", "A1", "A1"], r"The local maximum is $y=0.232408\ldots$ and the local minimum is $y=1.43425\ldots$, that is $\dfrac{5\mp\sqrt{13}}{6}$.", gdc=r"Graph $g$ and use the maximum and minimum functions on the outer branches."),
  step("(a)", r"Range", ["A1"], r"$g(x)\le\dfrac{5-\sqrt{13}}{6}\ (0.232)$ or $g(x)\ge\dfrac{5+\sqrt{13}}{6}\ (1.43)$"),
  step("(b)", r"Sign of $\cos t$", ["(M1)"], r"$\cos t<0$ for $\frac\pi2<t\le\pi$, so $h(x)\le0\iff g(|x|)\ge0$, that is $\dfrac{2|x|-5}{x^2-3}\ge0$."),
  step("(b)", r"Solve", ["(M1)", "A1"], r"$x\le-\dfrac52$ or $-\sqrt3<x<\sqrt3$ or $x\ge\dfrac52$"),
 ],
 final=r"(a) $g\le\frac{5-\sqrt{13}}{6}$ or $g\ge\frac{5+\sqrt{13}}{6}$; (b) $x\le-\frac52,\ -\sqrt3<x<\sqrt3,\ x\ge\frac52$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=5, subtopic="AHL 1.10", difficulty="Hard", pdf_page=12,
 statement=r"Let $S$ be the set of $30$ positive integers $\{1,2,3,\ldots,28,29,30\}$. Raghu randomly selects three integers from $S$ without replacement. He then adds them together and determines whether the sum is divisible by $3$. Order is not important." "\n\n" r"Determine the total number of selections Raghu can make to obtain a sum that is divisible by $3$.",
 parts=[P("", 5, r"Determine the number of selections whose sum is divisible by $3$.")],
 steps=[
  step("", r"Residue classes", ["(A1)"], r"$10$ numbers are $\equiv0$, $10$ are $\equiv1$ and $10$ are $\equiv2\pmod3$."),
  step("", r"Case 1: all from one class", ["(M1)", "A1"], r"$3\times\binom{10}{3}=3\times120=360$"),
  step("", r"Case 2: one from each class", ["A1"], r"$10\times10\times10=1000$"),
  step("", r"Total", ["A1"], r"$360+1000=1360$"),
 ],
 final=r"$1360$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=13, subtopic="SL 3.7", difficulty="Medium", pdf_page=13, secondary=["SL 3.8"], diagrams=[D + "13.png", D + "14.png"],
 statement=r"A weight suspended on a spring is pulled down and released, so that it moves up and down vertically. The height, $H$ metres, of the base of the weight above the ground can be modelled by $H(t)=a\cos(7.8t)+b$, for $a,b\in\mathbb R$ and $0\le t\le10$, where $t$ is the time in seconds after the weight is released." "\n\n" r"The weight is released when its base is at a minimum height of $1$ metre above the ground, and it reaches a maximum height of $1.8$ metres above the ground. The graph of $H$ is shown in the second diagram." "\n\n" r"A camera is set to take a picture of the weight at a random time during the first five seconds of its motion.",
 parts=[P("(a)", 2, r"Find the period of the function."),
        P("(b)", 3, r"Find the value of (i) $a$; (ii) $b$."),
        P("(c)", 2, r"Find the number of times that the weight reaches its maximum height in the first five seconds of its motion."),
        P("(d)", 2, r"Find the first time that the base of the weight reaches a height of $1.5$ metres."),
        P("(e)", 4, r"Find the probability that the height of the base of the weight is greater than $1.5$ metres at the time the picture is taken.")],
 steps=[
  step("(a)", r"Period", ["(M1)", "A1"], r"$\text{period}=\dfrac{2\pi}{7.8}=\dfrac{20\pi}{78}=0.806$ s"),
  step("(b)", r"Amplitude and axis", ["(M1)", "A1", "A1"], r"$|a|=\dfrac{1.8-1}{2}=0.4$. The weight starts at a minimum, so $a=-0.4$. Then $b=\dfrac{1.8+1}{2}=1.4$."),
  step("(c)", r"Count the maxima", ["(A1)", "A1"], r"$\dfrac{5}{0.8055\ldots}=6.207\ldots$ periods. Each maximum occurs halfway through a period, and $6.5$ periods have not been completed. So $6$ times."),
  step("(d)", r"Solve $H=1.5$", ["(M1)", "A1"], r"$-0.4\cos(7.8t)+1.4=1.5$ gives $t=0.234$ s."),
  step("(e)", r"Time above $1.5$ m per period", ["(M1)", "(A1)"], r"The second crossing is at $t=0.571757\ldots$, so $H>1.5$ for $0.571757\ldots-0.233779\ldots=0.337978\ldots$ s in each period."),
  step("(e)", r"Probability", ["(M1)", "A1"], r"There are $6$ full periods in the first $5$ s; the remaining $0.167$ s stays below $1.5$ m. So $\mathrm P=\dfrac{6\times0.337978\ldots}{5}=0.406$."),
 ],
 final=r"(a) $0.806$ s; (b) $a=-0.4,\ b=1.4$; (c) $6$; (d) $0.234$ s; (e) $0.406$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="SL 4.6", difficulty="Hard", pdf_page=15, secondary=["SL 2.7", "SL 4.5"],
 statement=r"A game of chance involves drawing two balls at random out of a box without replacement. The box initially contains $r$ red balls and $y$ yellow balls. Let $\mathrm P(YY)$ represent the probability of drawing two yellow balls from the box without replacement." "\n\n" r"Consider a version of this game where it is known that $\mathrm P(YY)=\dfrac13$." "\n\n" r"Now consider a similar game that involves drawing three balls out of a box without replacement. The box initially contains $10$ red balls and $y$ yellow balls. Let $\mathrm P(YYY)$ represent the probability of drawing three yellow balls from the box without replacement." "\n\n" r"A yellow ball is added so that the box now contains $10$ red balls and $(y+1)$ yellow balls. The probability of drawing three yellow balls without replacement is now twice the probability found in part (d).",
 parts=[P("(a)", 4, r"Show that $2y^2-2(r+1)y+r-r^2=0$."),
        P("(b)", 4, r"By solving the equation in part (a), show that $y=\dfrac{(r+1)+\sqrt{3r^2+1}}{2}$."),
        P("(c)", 4, r"Find two pairs of values for $r$ and $y$ that satisfy the condition $\mathrm P(YY)=\dfrac13$."),
        P("(d)", 3, r"Find an expression for $\mathrm P(YYY)$ in terms of $y$."),
        P("(e)", 5, r"Find the initial number of yellow balls in the box.")],
 steps=[
  step("(a)", r"Probability of two yellows", ["(M1)", "A1"], r"$\dfrac{y(y-1)}{(r+y)(r+y-1)}=\dfrac13$"),
  step("(a)", r"Expand", ["(M1)", "A1"], r"$3y^2-3y=y^2+2ry-y+r^2-r$, so $2y^2-2(r+1)y+r-r^2=0$."),
  step("(b)", r"Quadratic formula", ["(M1)", "A1", "A1"], r"$y=\dfrac{2(r+1)\pm\sqrt{4(r+1)^2-8(r-r^2)}}{4}=\dfrac{2(r+1)\pm\sqrt{12r^2+4}}{4}=\dfrac{(r+1)\pm\sqrt{3r^2+1}}{2}$"),
  step("(b)", r"Reject the negative root", ["R1"], r"$\sqrt{3r^2+1}>r+1$ for $r>1$, so the minus sign gives $y<0$. Hence $y=\dfrac{(r+1)+\sqrt{3r^2+1}}{2}$."),
  step("(c)", r"Integer solutions", ["(M1)", "A1", "A1", "A1"], r"We need $3r^2+1$ to be a perfect square: $r=1\Rightarrow y=2$, and $r=4\Rightarrow y=\frac{5+7}{2}=6$. (The next is $r=15$, $y=21$.)", gdc=r"Use a table of $y$ against $r=1,2,3,\ldots$ and look for integer values."),
  step("(d)", r"Three yellows", ["(M1)", "A1", "A1"], r"$\mathrm P(YYY)=\dfrac{y(y-1)(y-2)}{(y+10)(y+9)(y+8)}$"),
  step("(e)", r"New probability", ["(A1)"], r"$\dfrac{(y+1)y(y-1)}{(y+11)(y+10)(y+9)}$"),
  step("(e)", r"Equate to twice (d)", ["(M1)", "(M1)"], r"$\dfrac{(y+1)y(y-1)}{(y+11)(y+10)(y+9)}=\dfrac{2y(y-1)(y-2)}{(y+10)(y+9)(y+8)}$, which simplifies to $\dfrac{y+1}{y+11}=\dfrac{2(y-2)}{y+8}$."),
  step("(e)", r"Solve", ["(A1)", "A1"], r"$(y+1)(y+8)=2(y-2)(y+11)$, so $y^2+9y+8=2y^2+18y-44$. Then $y^2+9y-52=0$, which gives $(y+13)(y-4)=0$ and $y=4$."),
 ],
 final=r"(c) $(r,y)=(1,2),(4,6)$; (d) $\frac{y(y-1)(y-2)}{(y+10)(y+9)(y+8)}$; (e) $4$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 5.18", difficulty="Hard", pdf_page=16, secondary=["AHL 5.17", "SL 5.7"],
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{x^2+3y^2}{xy}$, where $x>0$, $y>0$. It is given that $y=2$ when $x=1$." "\n\n" r"The graph of $y=x\sqrt{\dfrac{9x^4-1}{2}}$ for $\dfrac{\sqrt3}{3}<x<1$ has a point of inflexion at the point $\mathrm P$." "\n\n" r"It can be shown that $\dfrac{\mathrm d^2y}{\mathrm dx^2}=\dfrac{-x^4+x^2y^2+6y^4}{x^2y^3}$, where $x>0$, $y>0$.",
 parts=[P("(a)", 2, r"Use Euler's method with step length $0.1$ to find an approximate value of $y$ when $x=1.1$."),
        P("(b)", 8, r"By solving the differential equation, show that $y=x\sqrt{\dfrac{9x^4-1}{2}}$."),
        P("(c)", 1, r"Find the value of $y$ when $x=1.1$."),
        P("(d)", 2, r"With reference to the concavity of the graph of $y=x\sqrt{\dfrac{9x^4-1}{2}}$ for $1\le x\le1.1$, explain why the value of $y$ found in part (c) is greater than the approximate value of $y$ found in part (a)."),
        P("(e)", 2, r"By sketching the graph of an appropriate derivative of $y$, determine the $x$-coordinate of $\mathrm P$."),
        P("(f)", 6, r"Use the given expression for $\dfrac{\mathrm d^2y}{\mathrm dx^2}$ to show that the point $\mathrm P$ lies on the straight line $y=mx$, where the exact value of $m$ is to be determined.")],
 steps=[
  step("(a)", r"One Euler step", ["(M1)", "A1"], r"$y_1=2+0.1\times\dfrac{1+3(4)}{2}=2.65$"),
  step("(b)", r"Substitute $y=vx$", ["M1", "(A1)", "(M1)"], r"$v+x\dfrac{\mathrm dv}{\mathrm dx}=\dfrac{x^2+3v^2x^2}{vx^2}=\dfrac{1+3v^2}{v}$"),
  step("(b)", r"Simplify", ["A1"], r"$x\dfrac{\mathrm dv}{\mathrm dx}=\dfrac{1+2v^2}{v}$"),
  step("(b)", r"Separate and integrate", ["M1", "A1"], r"$\displaystyle\int\frac{v}{2v^2+1}\,\mathrm dv=\int\frac1x\,\mathrm dx$, so $\tfrac14\ln(2v^2+1)=\ln x+C$."),
  step("(b)", r"Initial condition and rearrange", ["M1", "A1"], r"At $x=1$, $v=2$, so $C=\tfrac14\ln9$. Then $2v^2+1=9x^4$, so $\dfrac{2y^2}{x^2}=9x^4-1$ and $y=x\sqrt{\dfrac{9x^4-1}{2}}$."),
  step("(c)", r"Evaluate", ["A1"], r"$y(1.1)=2.71$"),
  step("(d)", r"Concavity", ["R1", "R1"], r"The curve is concave up for $1\le x\le1.1$, so the tangent used by Euler's method lies below the curve. Euler's method therefore underestimates, so $2.71>2.65$."),
  step("(e)", r"Minimum of $\frac{\mathrm dy}{\mathrm dx}$", ["A1", "A1"], r"Graph $\dfrac{\mathrm dy}{\mathrm dx}$ for $\frac{\sqrt3}{3}<x<1$. Its local minimum is at $x=0.656$.", gdc=r"Graph the numerical derivative of $y$ and use the minimum function."),
  step("(f)", r"Set $y''=0$", ["(A1)", "(M1)"], r"$-x^4+x^2y^2+6y^4=0$. Dividing by $y^4$ gives $-\dfrac{x^4}{y^4}+\dfrac{x^2}{y^2}+6=0$."),
  step("(f)", r"Let $m=\frac yx$", ["(M1)", "A1"], r"$-\dfrac{1}{m^4}+\dfrac{1}{m^2}+6=0$, so $6m^4+m^2-1=0$ and $(3m^2-1)(2m^2+1)=0$."),
  step("(f)", r"Choose $m$", ["A1", "R1"], r"$m^2=\dfrac13$, and $m>0$ because $x,y>0$. So $m=\dfrac{1}{\sqrt3}$ and $\mathrm P$ lies on $y=\dfrac{1}{\sqrt3}x$."),
 ],
 final=r"(a) $2.65$; (c) $2.71$; (e) $0.656$; (f) $m=\frac{1}{\sqrt3}$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
