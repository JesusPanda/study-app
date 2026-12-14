from common import *
A = dict(year=2023, session="May", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2023, session="May", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2023-May-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 3.2", difficulty="Easy", pdf_page=4, secondary=["SL 3.3"], diagrams=[D + "4.png"],
 statement=r"The cities Lucknow ($\mathrm L$), Jaipur ($\mathrm J$) and Delhi ($\mathrm D$) are represented in the diagram. Lucknow lies $500$ km directly east of Jaipur, and $\mathrm J\hat{\mathrm L}\mathrm D=25^\circ$. The bearing of $\mathrm D$ from $\mathrm J$ is $034^\circ$.",
 parts=[P("(a)", 2, r"Find $\mathrm J\hat{\mathrm D}\mathrm L$."),
        P("(b)", 3, r"Find the distance between Lucknow and Delhi.")],
 steps=[
  step("(a)", r"Angle at $\mathrm J$", ["(A1)", "A1"], r"$\mathrm D\hat{\mathrm J}\mathrm L=90^\circ-34^\circ=56^\circ$, so $\mathrm J\hat{\mathrm D}\mathrm L=180^\circ-56^\circ-25^\circ=99^\circ$."),
  step("(b)", r"Sine rule", ["(M1)", "(A1)", "A1"], r"$\dfrac{\mathrm{DL}}{\sin56^\circ}=\dfrac{500}{\sin99^\circ}$, so $\mathrm{DL}=419.685\ldots\approx420$ km."),
 ],
 final=r"(a) $99^\circ$; (b) $420$ km", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 2.5", difficulty="Easy", pdf_page=5, secondary=["SL 5.8"], diagrams=[D + "5.png"],
 statement=r"The functions $f$ and $g$ are defined by $f(x)=2x-x^3$ and $g(x)=\tan x$.",
 parts=[P("(a)", 2, r"Find $(f\circ g)(x)$."),
        P("(b)", 3, r"On the grid provided, sketch the graph of $y=(f\circ g)(x)$ for $-1\le x\le1$. Write down and clearly label the coordinates of any local maximum or minimum points.")],
 steps=[
  step("(a)", r"Substitute", ["(M1)", "A1"], r"$(f\circ g)(x)=2\tan x-\tan^3x$"),
  step("(b)", r"Sketch", ["A1", "A1", "A1"], r"An odd function through the origin. It has a local maximum at $(0.685,\,1.09)$ and a local minimum at $(-0.685,\,-1.09)$. The endpoints are $(-1,\,0.663)$ and $(1,\,-0.663)$.", gdc=r"Graph in radian mode on $-1\le x\le1$ and use the maximum and minimum functions."),
 ],
 final=r"(a) $2\tan x-\tan^3x$; (b) max $(0.685,1.09)$, min $(-0.685,-1.09)$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 4.10", difficulty="Medium", pdf_page=6, secondary=["SL 4.4", "SL 2.6"],
 statement=r"The total number of children, $y$, visiting a park depends on the highest temperature, $T$, in degrees Celsius ($^\circ$C). A park official predicts the total number of children visiting the park on any given day using the model $y=-0.6T^2+23T+110$, where $10\le T\le35$." "\n\n" r"An ice cream vendor investigates the relationship between the total number of children visiting the park and the number of ice creams sold, $x$. The table shows the data collected on five different days." "\n\n" "| Total number of children ($y$) | $81$ | $175$ | $202$ | $346$ | $360$ |\n|:-:|:-:|:-:|:-:|:-:|:-:|\n| Ice creams sold ($x$) | $15$ | $27$ | $23$ | $35$ | $46$ |",
 parts=[P("(a)", 2, r"Use the model to estimate the number of children in the park on a day when the highest temperature is $25\,^\circ$C."),
        P("(b)", 3, r"Find an appropriate regression equation that will allow the vendor to predict the number of ice creams sold on a day when there are $y$ children in the park."),
        P("(c)", 2, r"Hence, use your regression equation to predict the number of ice creams that the vendor sells on a day when the highest temperature is $25\,^\circ$C.")],
 steps=[
  step("(a)", r"Substitute", ["(M1)", "A1"], r"$y(25)=-0.6(625)+23(25)+110=310$ children"),
  step("(b)", r"Regression of $x$ on $y$", ["(M1)", "A1", "A1"], r"We predict $x$ from $y$, so we need the regression line of $x$ on $y$: $x=0.0935y+7.43$.", gdc=r"Run linear regression with the children list as the independent variable and ice creams as the dependent variable."),
  step("(c)", r"Substitute $y=310$", ["(M1)", "A1"], r"$x=0.0935114\ldots(310)+7.43053\ldots=36.4\ldots\approx36$ ice creams"),
 ],
 final=r"(a) $310$; (b) $x=0.0935y+7.43$; (c) $36$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 4.12", difficulty="Medium", pdf_page=7,
 statement=r"A company manufactures metal tubes for bicycle frames. The diameters of the tubes, $D$ mm, are normally distributed with mean $32$ and standard deviation $\sigma$. The interquartile range of the diameters is $0.28$." "\n\n" r"Find the value of $\sigma$.",
 parts=[P("", 5, r"Find the value of $\sigma$.")],
 steps=[
  step("", r"Quartiles by symmetry", ["(A1)", "(M1)"], r"$Q_1=31.86$ and $Q_3=32.14$, with $\mathrm P(D<32.14)=0.75$."),
  step("", r"Standardise", ["(A2)"], r"$\dfrac{32.14-32}{\sigma}=\Phi^{-1}(0.75)=0.67448\ldots$"),
  step("", r"Solve", ["A1"], r"$\sigma=\dfrac{0.14}{0.67448\ldots}=0.208$ mm"),
 ],
 final=r"$\sigma=0.208$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 1.9", difficulty="Medium", pdf_page=8,
 statement=r"The coefficient of $x^6$ in the expansion of $(ax^3+b)^8$ is $448$. The coefficient of $x^6$ in the expansion of $(ax^3+b)^{10}$ is $2880$." "\n\n" r"Find the value of $a$ and the value of $b$, where $a,b>0$.",
 parts=[P("", 7, r"Find $a$ and $b$.")],
 steps=[
  step("", r"Identify the terms", ["(M1)", "(A1)"], r"$x^6=(x^3)^2$, so we need the term with $(ax^3)^2$: $\binom82a^2b^6$ and $\binom{10}{2}a^2b^8$."),
  step("", r"Equations", ["(A1)", "(A1)"], r"$28a^2b^6=448\Rightarrow a^2b^6=16$ and $45a^2b^8=2880\Rightarrow a^2b^8=64$."),
  step("", r"Solve", ["(M1)", "A1", "A1"], r"Dividing, $b^2=4$, so $b=2$. Then $a^2=\dfrac{16}{64}=\dfrac14$, so $a=\dfrac12$."),
 ],
 final=r"$a=\frac12,\ b=2$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="AHL 1.14", difficulty="Medium", pdf_page=9, secondary=["AHL 1.13"],
 statement=r"Consider $z=\cos\dfrac{11\pi}{18}+\mathrm i\sin\dfrac{11\pi}{18}$.",
 parts=[P("(a)", 4, r"Find the smallest value of $n$ that satisfies $z^n=-\mathrm i$, where $n\in\mathbb Z^+$."),
        P("(b)", 3, r"Hence or otherwise, describe a single geometric transformation applied to $z$ on the Argand diagram that results in $z^{10}$.")],
 steps=[
  step("(a)", r"De Moivre", ["(M1)", "(M1)"], r"$z^n=\cos\dfrac{11\pi n}{18}+\mathrm i\sin\dfrac{11\pi n}{18}$. For $z^n=-\mathrm i$ we need $\dfrac{11\pi n}{18}=\dfrac{3\pi}{2}+2\pi k$."),
  step("(a)", r"Solve in integers", ["(A1)", "A1"], r"$11n=27+36k$, which means $11n\in\{27,63,99,\ldots\}$. The first multiple of $11$ is $99$, so $n=9$."),
  step("(b)", r"Argument of $z^{10}$", ["(M1)", "(M1)"], r"$z^{10}=z^9\cdot z=-\mathrm i\,z$. Multiplying by $-\mathrm i$ rotates through $-\dfrac{\pi}{2}$."),
  step("(b)", r"Describe", ["A1"], r"A rotation about the origin through $\dfrac{\pi}{2}$ clockwise (equivalently $\dfrac{3\pi}{2}$ anticlockwise)."),
 ],
 final=r"(a) $n=9$; (b) rotation by $\frac{\pi}{2}$ clockwise about the origin", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="SL 4.13", difficulty="Medium", pdf_page=10, secondary=["SL 4.6"], diagrams=[D + "10.png"],
 statement=r"A new test has been developed to identify whether a particular gene, $G$, is present in a population of parrots. The test returns a correct positive result $95\%$ of the time for parrots with the gene, and a false positive result $2\%$ of the time for parrots without the gene. The proportion of the population with the gene is $p$.",
 parts=[P("(a)", 2, r"Complete the tree diagram."),
        P("(b)", 4, r"A random sample of the population was tested. It was found that $150$ tests returned a positive result. Out of the $150$ parrots with a positive test result, $18$ did not actually have the gene. Find an estimate for $p$.")],
 steps=[
  step("(a)", r"Branch probabilities", ["A1", "A1"], r"$\mathrm P(G')=1-p$. On the $G$ branches: positive $0.95$, negative $0.05$."),
  step("(b)", r"Conditional probability", ["(M1)", "(A1)", "(A1)"], r"$\mathrm P(G'\mid\text{pos})=\dfrac{0.02(1-p)}{0.95p+0.02(1-p)}=\dfrac{18}{150}=0.12$"),
  step("(b)", r"Solve", ["A1"], r"$0.02-0.02p=0.1116p+0.0024$, so $p=\dfrac{0.0176}{0.1316}=0.134$."),
 ],
 final=r"(b) $p=0.134$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 3.18", difficulty="Hard", pdf_page=11, secondary=["AHL 3.13", "AHL 3.17"],
 statement=r"The angle between a line and a plane is $\alpha$, where $\alpha\in\mathbb R$, $0<\alpha<\dfrac{\pi}{2}$." "\n\n" r"The equation of the line is $\dfrac{x-1}{3}=\dfrac{y+2}{2}=5-z$, and the equation of the plane is $4x+(\cos\alpha)y+(\sin\alpha)z=1$." "\n\n" r"Find the value of $\alpha$.",
 parts=[P("", 7, r"Find the value of $\alpha$.")],
 steps=[
  step("", r"Direction and normal", ["(A1)", "(A1)"], r"$\boldsymbol d=\begin{pmatrix}3\\2\\-1\end{pmatrix}$ and $\boldsymbol n=\begin{pmatrix}4\\\cos\alpha\\\sin\alpha\end{pmatrix}$"),
  step("", r"Scalar product and magnitudes", ["(A1)", "(A1)"], r"$\boldsymbol d\cdot\boldsymbol n=12+2\cos\alpha-\sin\alpha$, $|\boldsymbol d|=\sqrt{14}$ and $|\boldsymbol n|=\sqrt{16+1}=\sqrt{17}$."),
  step("", r"Angle with the normal is $\frac{\pi}{2}-\alpha$", ["(M1)", "(M1)"], r"$12+2\cos\alpha-\sin\alpha=\sqrt{14}\sqrt{17}\cos\left(\dfrac{\pi}{2}-\alpha\right)=\sqrt{238}\sin\alpha$"),
  step("", r"Solve", ["A1"], r"$\alpha=0.932$ (about $54.4^\circ$)", gdc=r"Graph both sides for $0<\alpha<\frac{\pi}{2}$ and find the intersection."),
 ],
 final=r"$\alpha=0.932$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 1.15", difficulty="Medium", pdf_page=12,
 statement=r"Prove by contradiction that $p^2-8q-11\neq0$, for any $p,q\in\mathbb Z$.",
 parts=[P("", 6, r"Prove the result by contradiction.")],
 steps=[
  step("", r"Assumption", ["M1"], r"Assume that $p^2-8q-11=0$ for some $p,q\in\mathbb Z$."),
  step("", r"$p$ is odd", ["(A1)", "A1"], r"$p^2=8q+11=2(4q+5)+1$ is odd, so $p$ is odd: $p=2k+1$ with $k\in\mathbb Z$."),
  step("", r"Substitute", ["(A1)", "A1"], r"$(2k+1)^2=8q+11$, so $4k^2+4k=8q+10$ and $2k^2+2k=4q+5$."),
  step("", r"Contradiction", ["R1"], r"The left side is even and the right side is odd. This is a contradiction, so $p^2-8q-11\neq0$ for all $p,q\in\mathbb Z$."),
 ],
 final=r"Proof by contradiction", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 3.4", difficulty="Medium", pdf_page=13, secondary=["SL 3.2", "SL 5.5"], diagrams=[D + "13a.png", D + "13b.png"],
 statement=r"An engineer is designing a gutter to catch rainwater from the roof of a house. The gutter will be open at the top and is made by folding a piece of sheet metal $45$ cm wide and $600$ cm long." "\n\n" r"The cross-section of the gutter is shaded in the second diagram. The height of both vertical sides is $10$ cm. The width of the gutter is $w$ cm. Arc $\mathrm{AB}$ lies on the circumference of a circle with centre $\mathrm O$ and radius $12$ cm. Let $\mathrm A\hat{\mathrm O}\mathrm B=\theta$ radians, where $0<\theta<\pi$." "\n\n" r"In a storm, the total volume, in $\text{cm}^3$, of rainwater that enters the gutter can be modelled by a function $R(t)$, where $t$ is the time, in seconds, since the start of the storm. The rate at which rainwater entered the gutter could be modelled by $R'(t)=50\cos\left(\dfrac{2\pi t}{5}\right)+3000$, $t\ge0$." "\n\n" r"During any $60$-second period, if the volume of rainwater entering the gutter is greater than the volume of the gutter, it will overflow.",
 parts=[P("(a)", 3, r"Show that $\theta=2.08$, correct to three significant figures."),
        P("(b)", 7, r"Find the area of the cross-section of the gutter."),
        P("(c)", 5, r"Determine whether the gutter overflowed in this storm. Justify your answer.")],
 steps=[
  step("(a)", r"Arc length", ["(M1)", "(A1)", "A1"], r"$45=10+10+\text{arc}$, so the arc is $25$ cm. Then $12\theta=25$, which gives $\theta=\dfrac{25}{12}=2.08$ (3 s.f.)."),
  step("(b)", r"Width", ["(M1)", "(A1)", "A1"], r"$w^2=12^2+12^2-2(12)(12)\cos\frac{25}{12}$, so $w=20.7$ cm."),
  step("(b)", r"Segment", ["(M1)", "(A1)"], r"$\text{segment}=\tfrac12(12^2)\theta-\tfrac12(12^2)\sin\theta=87.25\ldots$"),
  step("(b)", r"Total area", ["(M1)", "A1"], r"$\text{area}=\text{segment}+10w=87.25\ldots+207.18\ldots=294\text{ cm}^2$"),
  step("(c)", r"Gutter volume", ["A1"], r"$V=600\times294.43\ldots\approx176\,658\text{ cm}^3$"),
  step("(c)", r"Rain in $60$ s", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int_0^{60}R'(t)\,\mathrm dt=\left[\frac{250}{2\pi}\sin\frac{2\pi t}{5}+3000t\right]_0^{60}=180\,000\text{ cm}^3$. The cosine has period $5$ s, so any $60$-second window gives the same total."),
  step("(c)", r"Conclusion", ["R1"], r"$180\,000>176\,658$, so the gutter overflows."),
 ],
 final=r"(b) $294\text{ cm}^2$; (c) yes, it overflows ($180\,000>176\,658$)", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 4.14", difficulty="Hard", pdf_page=15, secondary=["SL 4.8", "AHL 1.10", "SL 5.10"],
 statement=r"A continuous random variable, $X$, has a probability density function defined by" "\n\n" r"$$f(x)=\begin{cases}\dfrac{6}{\pi\sqrt{16-x^2}}, & 0\le x\le2\\[2mm] 0, & \text{otherwise}\end{cases}$$" "\n\n" r"A laboratory trial may require up to $2$ millilitres of reagent. The amount of reagent used can be modelled by $f(x)$, where $X$ is the amount of reagent in millilitres. Each laboratory trial is independent. A trial is considered a success when $X<0.5$.",
 parts=[P("(a)", 5, r"Find the exact value of $\mathrm E(X)$."),
        P("(b)", 2, r"Find $\mathrm P(X<0.5)$."),
        P("(c)", 3, r"Determine the least number of trials required to be $99\%$ sure of at least one success."),
        P("(d)", 2, r"Ten trials were conducted. Find the probability that exactly three trials were successful."),
        P("(e)", 1, r"Write down the number of ways these three successful trials could have occurred consecutively."),
        P("(f)", 6, r"Now consider $n$ trials where it is given that exactly three successes have occurred. (i) Write down an expression for the number of ways these three successful trials could have occurred consecutively. (ii) Find the greatest value of $n$ such that the probability of three consecutive successful trials is more than $0.05$.")],
 steps=[
  step("(a)", r"Set up", ["M1"], r"$\mathrm E(X)=\displaystyle\int_0^2\frac{6x}{\pi\sqrt{16-x^2}}\,\mathrm dx$"),
  step("(a)", r"Integrate by inspection", ["M1", "A1"], r"$\displaystyle\int\frac{x}{\sqrt{16-x^2}}\,\mathrm dx=-\sqrt{16-x^2}$, so $\mathrm E(X)=\dfrac6\pi\left[-\sqrt{16-x^2}\right]_0^2$."),
  step("(a)", r"Evaluate", ["M1", "A1"], r"$=\dfrac6\pi\left(4-\sqrt{12}\right)=\dfrac{12}{\pi}\left(2-\sqrt3\right)$"),
  step("(b)", r"Integrate", ["(M1)", "A1"], r"$\mathrm P(X<0.5)=\displaystyle\int_0^{0.5}f(x)\,\mathrm dx=0.239$"),
  step("(c)", r"At least one success", ["(M1)", "(A1)", "A1"], r"$1-(1-0.239358\ldots)^n>0.99$ gives $n>16.83$, so $17$ trials."),
  step("(d)", r"Binomial", ["(M1)", "A1"], r"$Y\sim\mathrm B(10,\,0.239358\ldots)$, so $\mathrm P(Y=3)=0.242$."),
  step("(e)", r"Consecutive blocks", ["A1"], r"The block of $3$ can start at positions $1$ to $8$: $8$ ways."),
  step("(f)", r"(i) General case", ["A1"], r"$n-2$"),
  step("(f)", r"(ii) Probability of consecutive", ["(M1)", "(A1)", "(M1)"], r"All $\binom n3$ arrangements of the three successes are equally likely, so $\mathrm P=\dfrac{n-2}{\binom n3}=\dfrac{6}{n(n-1)}>0.05$."),
  step("(f)", r"(ii) Solve", ["(A1)", "A1"], r"$n(n-1)<120$, so $n<11.47$. Check: $n=11$ gives $0.0545$; $n=12$ gives $0.0455$. The greatest value is $n=11$."),
 ],
 final=r"(a) $\frac{12}{\pi}(2-\sqrt3)$; (b) $0.239$; (c) $17$; (d) $0.242$; (e) $8$; (f) $n-2$; $n=11$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 5.19", difficulty="Hard", pdf_page=16, secondary=["AHL 5.17", "AHL 3.9"],
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{x^2y-y}{x^2+1}$, where $y>0$ and $y=3$ when $x=0$.",
 parts=[P("(a)", 4, r"Use Euler's method, with a step length of $0.03$, to find an approximate value for $y$ when $x=0.15$. Give your answer correct to six significant figures."),
        P("(b)", 5, r"(i) Write down the value of $\dfrac{\mathrm dy}{\mathrm dx}$ when $x=0$. (ii) Show that $\dfrac{\mathrm d^2y}{\mathrm dx^2}=3$ when $x=0$."),
        P("(c)", 3, r"(i) Given that $\dfrac{\mathrm d^3y}{\mathrm dx^3}=9$ when $x=0$, find the first four terms of the Maclaurin series for $y$. (ii) Use the Maclaurin series to find an approximate value for $y$ when $x=0.15$. Give your answer correct to six significant figures."),
        P("(d)", 7, r"(i) It is given that $\dfrac{x^2-1}{x^2+1}\equiv1-\dfrac{2}{x^2+1}$. Solve the differential equation, giving your answer in the form $y=f(x)$. (ii) Hence, find the value of $y$ when $x=0.15$. Give your answer correct to six significant figures."),
        P("(e)", 2, r"For $0\le x<1$, explain why the approximate value for $y$ obtained using Euler's method will always be less than the actual value for $y$.")],
 steps=[
  step("(a)", r"Euler iteration", ["(M1)", "(A1)", "(A1)"], r"$y_{n+1}=y_n+0.03\cdot\dfrac{x_n^2y_n-y_n}{x_n^2+1}$. This gives $y_1=2.91$, $y_2=2.82285\ldots$, $y_3=2.73877\ldots$, $y_4=2.65793\ldots$", gdc=r"Use the sequence or recursion feature, or a spreadsheet, for five steps."),
  step("(a)", r"Result", ["A1"], r"$y(0.15)\approx2.58046$"),
  step("(b)", r"(i) First derivative", ["A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{0-3}{1}=-3$"),
  step("(b)", r"(ii) Quotient rule with implicit differentiation", ["M1", "M1", "A1"], r"$\dfrac{\mathrm d^2y}{\mathrm dx^2}=\dfrac{(x^2+1)\left(x^2\frac{\mathrm dy}{\mathrm dx}+2xy-\frac{\mathrm dy}{\mathrm dx}\right)-(x^2y-y)(2x)}{(x^2+1)^2}$"),
  step("(b)", r"(ii) Evaluate at $x=0$", ["A1"], r"$\dfrac{1\cdot(0+0+3)-0}{1}=3$"),
  step("(c)", r"(i) Maclaurin series", ["A1"], r"$y\approx3-3x+\dfrac{3}{2!}x^2+\dfrac{9}{3!}x^3=3-3x+\dfrac32x^2+\dfrac32x^3$"),
  step("(c)", r"(ii) Evaluate", ["(M1)", "A1"], r"$y(0.15)\approx2.58881$"),
  step("(d)", r"(i) Separate variables", ["M1", "A1", "A1"], r"$\displaystyle\int\frac1y\,\mathrm dy=\int\left(1-\frac{2}{x^2+1}\right)\mathrm dx$, so $\ln y=x-2\arctan x+c$."),
  step("(d)", r"(i) Initial condition", ["M1", "A1", "A1"], r"At $x=0$, $y=3$, so $c=\ln3$ and $y=3\mathrm e^{x-2\arctan x}$."),
  step("(d)", r"(ii) Evaluate", ["A1"], r"$y(0.15)=2.58786$"),
  step("(e)", r"Concavity", ["R1", "R1"], r"For $0\le x<1$, the curve is concave up ($y''>0$). Tangent lines lie below the curve, so each Euler step underestimates $y$."),
 ],
 final=r"(a) $2.58046$; (c) $3-3x+\frac32x^2+\frac32x^3$, $2.58881$; (d) $y=3\mathrm e^{x-2\arctan x}$, $2.58786$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
