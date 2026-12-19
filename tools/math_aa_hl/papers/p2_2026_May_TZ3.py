from common import *
A = dict(year=2026, session="May", paper="P2", tz="TZ3", section="A", calculator=True)
B = dict(year=2026, session="May", paper="P2", tz="TZ3", section="B", calculator=True)
D = "assets/pages/math-aa/2026-May-P2-TZ3_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 4.4", difficulty="Easy", pdf_page=3,
 statement=r"Eight students run a $400$-metre race. Their race time, $T$, and the length, $L$, of their legs are shown in the table." "\n\n"
 r"| Leg length ($L$ cm) | $85$ | $82$ | $78$ | $91$ | $76$ | $84$ | $80$ | $88$ |" "\n" r"|---|---|---|---|---|---|---|---|---|" "\n"
 r"| Race time ($T$ seconds) | $65.2$ | $67.3$ | $70.0$ | $60.8$ | $72.5$ | $66.1$ | $68.9$ | $62.4$ |" "\n\n"
 r"The equation of the regression line of $T$ on $L$ for this data can be written in the form $T=aL+b$.",
 parts=[P("(a)", 2, r"Find the value of $a$ and the value of $b$."),
        P("(b)", 1, r"Write down the value of the Pearson's product-moment correlation coefficient, $r$."),
        P("(c)", 2, r"Use the equation of the regression line of $T$ on $L$ to predict the time of a student with a leg length of $79$ cm."),
        P("(d)", 1, r"The equation of the regression line of $L$ on $T$ for this data can be written in the form $L=pT+q$. Find the value of $p$ and the value of $q$.")],
 steps=[
  step("(a)", r"Regression of $T$ on $L$", ["A1", "A1"], r"$a=-0.767415\ldots\approx-0.767$, $b=130.345\ldots\approx130$", gdc=r"Enter $L$ as the $x$-list and $T$ as the $y$-list, then run linear regression."),
  step("(b)", r"Correlation coefficient", ["A1"], r"$r=-0.996248\ldots\approx-0.996$"),
  step("(c)", r"Substitute $L=79$", ["(M1)", "A1"], r"$T=-0.767415\ldots(79)+130.345\ldots=69.7196\ldots\approx69.7$ seconds"),
  step("(d)", r"Regression of $L$ on $T$", ["A1"], r"Swap the lists: $p=-1.29331\ldots\approx-1.29$, $q=169.199\ldots\approx169$", gdc=r"Enter $T$ as the $x$-list and $L$ as the $y$-list."),
 ],
 final=r"(a) $a=-0.767$, $b=130$; (b) $r=-0.996$; (c) $69.7$ s; (d) $p=-1.29$, $q=169$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 3.2", difficulty="Easy", pdf_page=5, diagrams=[D + "5.png"],
 statement=r"A ship is sailing directly towards a vertical cliff of height $h$ metres." "\n\n"
 r"When the ship is at point A, the angle of elevation to the top of the cliff is $15^\circ$. After sailing a further $70$ metres towards the cliff, the ship reaches point B, and the angle of elevation to the top of the cliff is $40^\circ$." "\n\n"
 r"Point C is at the base of the cliff, and $\mathrm{BC}=x$ metres.",
 parts=[P("(a)", 2, r"Find an expression in terms of $h$ and $x$ for (i) $\tan40^\circ$; (ii) $\tan15^\circ$."),
        P("(b)", 2, r"Hence, find the value of $x$."),
        P("(c)", 2, r"Find the value of $h$.")],
 steps=[
  step("(a)", r"Right-angled triangles BC-top and AC-top", ["A1", "A1"], r"(i) $\tan40^\circ=\dfrac{h}{x}$ \quad (ii) $\tan15^\circ=\dfrac{h}{70+x}$"),
  step("(b)", r"Eliminate $h$", ["(M1)", "A1"], r"$x\tan40^\circ=(70+x)\tan15^\circ\Rightarrow x=\dfrac{70\tan15^\circ}{\tan40^\circ-\tan15^\circ}=32.8397\ldots\approx32.8$ m"),
  step("(c)", r"Height", ["(M1)", "A1"], r"$h=32.8397\ldots\times\tan40^\circ=27.5558\ldots\approx27.6$ m"),
 ],
 final=r"(a) $\tan40^\circ=\frac hx$, $\tan15^\circ=\frac h{70+x}$; (b) $x=32.8$ m; (c) $h=27.6$ m", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 2.9", difficulty="Easy", pdf_page=7, secondary=["SL 1.7"],
 statement=r"The volume of air inside a balloon, $V$, measured in cubic metres, after $t$ minutes is given by" "\n\n"
 r"$$V=5+20\mathrm e^{-kt},\quad t\ge0,$$" "\n\n" r"where $k$ is a positive constant.",
 parts=[P("(a)", 1, r"Write down the initial volume of air inside the balloon."),
        P("(b)", 2, r"After $4$ minutes, the volume of air inside the balloon is half the initial volume. Find the value of $k$."),
        P("(c)", 2, r"Find the time at which the volume of air inside the balloon is $8$ cubic metres.")],
 steps=[
  step("(a)", r"At $t=0$", ["A1"], r"$V(0)=5+20=25\text{ m}^3$"),
  step("(b)", r"Use $V(4)=12.5$", ["(M1)", "A1"], r"$12.5=5+20\mathrm e^{-4k}\Rightarrow\mathrm e^{-4k}=\dfrac{15}{40}\Rightarrow k=-\dfrac14\ln\dfrac{15}{40}=0.245207\ldots\approx0.245$"),
  step("(c)", r"Solve $V=8$", ["(M1)", "A1"], r"$8=5+20\mathrm e^{-0.245207t}\Rightarrow t=\dfrac{\ln(20/3)}{0.245207\ldots}=7.73680\ldots\approx7.74$ minutes"),
 ],
 final=r"(a) $25\text{ m}^3$; (b) $k=0.245$; (c) $t=7.74$ min", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 3.4", difficulty="Medium", pdf_page=8, diagrams=[D + "8.png"],
 statement=r"Two circles have a common centre, O. Points A and B lie on the circumference of the larger circle, which has radius $\mathrm{OA}=R$. Points C and D lie on [OB] and [OA] respectively, and they also lie on the circumference of the smaller circle. The smaller circle has radius $\mathrm{OC}=r$ and the acute angle $\mathrm{D\hat OC}=\mathrm{A\hat OB}=\theta$ radians." "\n\n"
 r"The area of the sector OAB is $50\text{ cm}^2$ and its perimeter is $40$ cm. The area of the sector ODC is $18\text{ cm}^2$.",
 parts=[P("(a)", 5, r"Find the value of $\theta$."),
        P("(b)", 2, r"Hence, find the value of $r$.")],
 steps=[
  step("(a)", r"Area and perimeter equations", ["(A1)", "(A1)"], r"$\tfrac12R^2\theta=50$ and $2R+R\theta=40\Rightarrow R=\dfrac{40}{2+\theta}$"),
  step("(a)", r"Eliminate $R$ and solve", ["(M1)", "(A1)", "A1"], r"$\dfrac12\left(\dfrac{40}{\theta+2}\right)^2\theta=50\Rightarrow\theta=0.343145\ldots$ or $11.6568\ldots$. Since $\theta$ is acute, $\theta=0.343$ radians.", gdc=r"Graph $y=\frac12\left(\frac{40}{x+2}\right)^2x-50$ and find the zero in $0<x<\frac\pi2$."),
  step("(b)", r"Smaller sector", ["(M1)", "A1"], r"$\tfrac12r^2(0.343145\ldots)=18\Rightarrow r=10.2426\ldots\approx10.2$ cm"),
 ],
 final=r"(a) $\theta=0.343$; (b) $r=10.2$ cm", ms_notes=r"The second root $\theta=11.66$ is rejected because the angle is acute.")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 5.9", difficulty="Medium", pdf_page=9,
 statement=r"A particle moves along a straight line with an initial displacement at O. Its velocity, $v\text{ m s}^{-1}$, at time $t$ seconds is given by" "\n\n"
 r"$$v(t)=(3t^2-10t+4)\mathrm e^{-0.5t}-4\cos t,\quad 0\le t\le6.$$",
 parts=[P("(a)", 4, r"Find the maximum displacement of the particle."),
        P("(b)", 3, r"Determine the intervals of time when the acceleration of the particle is negative.")],
 steps=[
  step("(a)", r"Turning points of displacement", ["(M1)", "(A1)"], r"Displacement has turning points where $v(t)=0$: $t=1.96227\ldots$ and $t=5.39302\ldots$"),
  step("(a)", r"Displacement from O", ["(M1)", "A1"], r"$s(1.96227)=\displaystyle\int_0^{1.96227}v\,\mathrm dt=-5.30$ (a minimum), while $s(5.39302)=\displaystyle\int_0^{5.39302}v\,\mathrm dt=4.80592\ldots$ and $s(6)=4.37$. The maximum displacement is $4.81$ m."),
  step("(b)", r"Where $v$ is decreasing", ["(M1)", "A1", "A1"], r"$a(t)=v'(t)=0$ at $t=0.791904\ldots$ and $t=3.50201\ldots$. Acceleration is negative where the velocity graph slopes down: $0\le t<0.792$ and $3.50<t\le6$.", gdc=r"Graph $v(t)$ on $0\le t\le6$ and find the local maximum and minimum."),
 ],
 final=r"(a) $4.81$ m; (b) $0\le t<0.792$ and $3.50<t\le6$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="AHL 5.16", difficulty="Medium", pdf_page=10, diagrams=[D + "10.png"],
 statement=r"The following graph shows the curve $y=\sqrt{9\left(1-\dfrac{x^2}{4}\right)}$ for $0\le x\le2$. The curve intersects the $y$-axis at the point $(0,a)$." "\n\n"
 r"The region $R$ is bounded by the curve, the $x$-axis and the $y$-axis. $R$ is rotated through $360^\circ$ about the $y$-axis to form a solid.",
 parts=[P("(a)", 1, r"Write down the value of $a$."),
        P("(b)", 5, r"Find the volume of this solid.")],
 steps=[
  step("(a)", r"At $x=0$", ["A1"], r"$a=\sqrt9=3$"),
  step("(b)", r"Express $x^2$ in terms of $y$", ["(M1)", "(A1)"], r"$y^2=9\left(1-\dfrac{x^2}{4}\right)\Rightarrow x^2=4\left(1-\dfrac{y^2}{9}\right)$"),
  step("(b)", r"Volume about the $y$-axis", ["(M1)", "(A1)", "A1"], r"$V=\pi\displaystyle\int_0^3 4\left(1-\frac{y^2}{9}\right)\mathrm dy=4\pi\left[y-\frac{y^3}{27}\right]_0^3=8\pi=25.1327\ldots\approx25.1$"),
 ],
 final=r"(a) $a=3$; (b) $8\pi\approx25.1$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 4.14", difficulty="Medium", pdf_page=11,
 statement=r"The continuous random variable $X$ has a probability density function $f$, given by" "\n\n"
 r"$$f(x)=\begin{cases}\dfrac34x^2(2-x) & 0\le x\le2\\[4pt] 0 & \text{otherwise.}\end{cases}$$" "\n\n"
 r"The discrete random variable $Y$ is defined as the continuous random variable $X$ rounded to the nearest integer. Hence, $Y$ can only take the value $0$, $1$ or $2$. The probability distribution for $Y$ is given in the following table." "\n\n"
 r"| $y$ | $0$ | $1$ | $2$ |" "\n" r"|---|---|---|---|" "\n" r"| $\mathrm P(Y=y)$ | $a$ | $b$ | $c$ |",
 parts=[P("(a)", 2, r"Find $\mathrm P(0.5\le X<1.5)$."),
        P("(b)", 3, r"(i) Write down the value of $b$. (ii) Find the value of $a$ and the value of $c$."),
        P("(c)", 2, r"Find $\mathrm E(Y)$.")],
 steps=[
  step("(a)", r"Integrate the pdf", ["(M1)", "A1"], r"$\displaystyle\int_{0.5}^{1.5}\frac34x^2(2-x)\,\mathrm dx=\frac{11}{16}=0.6875$"),
  step("(b)", r"Rounding intervals", ["A1", "A1", "A1"], r"(i) $Y=1$ when $0.5\le X<1.5$, so $b=\dfrac{11}{16}=0.6875$." "\n\n" r"(ii) $a=\displaystyle\int_0^{0.5}f\,\mathrm dx=\frac{13}{256}\approx0.0508$, $c=\displaystyle\int_{1.5}^2f\,\mathrm dx=\frac{67}{256}\approx0.262$"),
  step("(c)", r"Expected value", ["(M1)", "A1"], r"$\mathrm E(Y)=0\cdot a+1\cdot\dfrac{11}{16}+2\cdot\dfrac{67}{256}=\dfrac{155}{128}\approx1.21$"),
 ],
 final=r"(a) $0.6875$; (b) $b=0.6875$, $a=0.0508$, $c=0.262$; (c) $1.21$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 5.14", difficulty="Medium", pdf_page=12, diagrams=[D + "12.png"],
 statement=r"A bowl in the shape of a hemisphere with radius $15$ cm is being filled with water. The water in the bowl has depth $h$ cm and surface radius $r$ cm." "\n\n"
 r"Water is poured into the bowl at a constant rate of $20\text{ cm}^3$ per minute. The volume of water in the bowl is given by $V=\dfrac\pi3\left(45h^2-h^3\right)$.",
 parts=[P("(a)", 2, r"Show that $r=\sqrt{30h-h^2}$."),
        P("(b)", 5, r"Find the rate of change of $r$ when $h=5$ cm.")],
 steps=[
  step("(a)", r"Pythagoras in the cross-section", ["M1", "A1"], r"The centre of the sphere is $15-h$ above the water surface, so $15^2=r^2+(15-h)^2\Rightarrow225=r^2+225-30h+h^2\Rightarrow r^2=30h-h^2$. Since $r>0$, $r=\sqrt{30h-h^2}$."),
  step("(b)", r"Chain rule for $V$ and $r$", ["(M1)", "(A1)", "(A1)"], r"$\dfrac{\mathrm dV}{\mathrm dt}=\dfrac\pi3\left(90h-3h^2\right)\dfrac{\mathrm dh}{\mathrm dt}$ and $\dfrac{\mathrm dr}{\mathrm dt}=\dfrac{30-2h}{2\sqrt{30h-h^2}}\dfrac{\mathrm dh}{\mathrm dt}$"),
  step("(b)", r"Substitute $h=5$", ["(M1)", "A1"], r"$20=\dfrac\pi3(375)\dfrac{\mathrm dh}{\mathrm dt}\Rightarrow\dfrac{\mathrm dh}{\mathrm dt}=\dfrac{4}{25\pi}=0.050929\ldots$" "\n\n" r"$\dfrac{\mathrm dr}{\mathrm dt}=\dfrac{20}{2\sqrt{125}}\times0.050929\ldots=\dfrac{8}{25\pi\sqrt5}=0.0455528\ldots\approx0.0456$ cm per minute"),
 ],
 final=r"(b) $\dfrac{8}{25\pi\sqrt5}\approx0.0456$ cm per minute", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 1.10", difficulty="Medium", pdf_page=13,
 statement=r"Seven girls and three boys sit on a bench in a single row for a group photo." "\n\n" r"Determine the number of possible arrangements of the children, given that",
 parts=[P("(a)", 3, r"no boy sits next to any other boy;"),
        P("(b)", 3, r"no boy sits next to any other boy **and** no girl sits at an end of the bench.")],
 steps=[
  step("(a)", r"Place the boys in the gaps between girls", ["(A1)", "(M1)", "A1"], r"Arrange the girls: $7!$ ways. This leaves $8$ gaps (including the ends); place the three boys in different gaps in order: ${}^8P_3=336$ ways." "\n\n" r"Total $=336\times5040=1\,693\,440$"),
  step("(b)", r"Boys at both ends", ["(A1)", "(A1)", "A1"], r"Both end seats are boys: $3\times2$ ways. Each end boy must have a girl next to him: $7\times6$ ways. The remaining $6$ children (one boy, five girls) fill the middle $6$ seats; the remaining boy can never be next to an end boy because seats $2$ and $9$ are girls, so they can be arranged in $6!$ ways." "\n\n" r"Total $=3\times2\times7\times6\times6!=181\,440$"),
 ],
 final=r"(a) $1\,693\,440$; (b) $181\,440$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=18, subtopic="SL 4.9", difficulty="Medium", pdf_page=14, secondary=["SL 4.8", "SL 4.11"],
 statement=r"The waiting time, $T$ minutes, of patients at a clinic can be modelled by a normal distribution with mean $\mu$ and standard deviation $\sigma$. The waiting times of all patients are independent of each other." "\n\n"
 r"$3.8\%$ of the patients have a waiting time of less than $20$ minutes, while $7.3\%$ of the patients have a waiting time of more than $30$ minutes." "\n\n"
 r"The doctor at the clinic only sees patients with an appointment. Records show that $82.6\%$ of patients attend their appointment. The probability of a patient attending their appointment is independent of any other patient." "\n\n"
 r"On any day, the doctor can see a maximum of $40$ patients. Some patients do not attend their appointments. The clinic decides to allow more than $40$ appointments to be made each day. The clinic aims for a probability of at least $99\%$ that the doctor sees all the patients who arrive for their appointment.",
 parts=[P("(a)", 7, r"(i) Find the value of $\mu$ and the value of $\sigma$. (ii) Hence, find the probability that a patient chosen at random has a waiting time of between $15$ and $22$ minutes."),
        P("(b)", 7, r"On a particular day, $20$ patients each made an appointment to see the doctor. (i) Find the probability that at least $13$ of these patients attended their appointment. (ii) Given that at least $13$ of these patients attended their appointment, find the probability that more than $2$ patients did not attend their appointment."),
        P("(c)", 4, r"Find the greatest number of appointments that can be made to achieve the clinic's aim.")],
 steps=[
  step("(a)", r"Standardise both conditions", ["(M1)", "(A1)", "(A1)"], r"$z_1=\Phi^{-1}(0.038)=-1.77438\ldots$, $z_2=\Phi^{-1}(0.927)=1.45380\ldots$" "\n\n" r"$\dfrac{20-\mu}{\sigma}=-1.77438\ldots$, $\dfrac{30-\mu}{\sigma}=1.45380\ldots$"),
  step("(a)", r"Solve", ["(M1)", "A1", "A1"], r"Subtracting: $\sigma=\dfrac{10}{3.22818\ldots}=3.09771\ldots\approx3.10$ min, $\mu=25.4965\ldots\approx25.5$ min"),
  step("(a)", r"Probability", ["A1"], r"$\mathrm P(15<T<22)=0.129152\ldots\approx0.129$"),
  step("(b)", r"Binomial model", ["(M1)", "(M1)", "A1"], r"$Y\sim\mathrm B(20,0.826)$ is the number attending. $\mathrm P(Y\ge13)=1-\mathrm P(Y\le12)=0.985473\ldots\approx0.985$"),
  step("(b)", r"Conditional probability", ["(M1)", "(A1)", "(M1)", "A1"], r"More than $2$ not attending means $Y\le17$." "\n\n" r"$\mathrm P(Y\le17\mid Y\ge13)=\dfrac{\mathrm P(13\le Y\le17)}{\mathrm P(Y\ge13)}=\dfrac{0.687241\ldots}{0.985473\ldots}=0.697372\ldots\approx0.697$"),
  step("(c)", r"Search over $n$", ["(M1)", "(A1)", "(A1)", "A1"], r"With $n$ appointments, $Y\sim\mathrm B(n,0.826)$; we need $\mathrm P(Y\le40)\ge0.99$." "\n\n" r"$n=41$: $0.999605$; $n=42$: $0.996790$; $n=43$: $0.986503$." "\n\n" r"Greatest number of appointments: $n=42$", gdc=r"Tabulate $\mathrm{binomcdf}(n,0.826,40)$ for $n=41,42,43$."),
 ],
 final=r"(a) $\mu=25.5$, $\sigma=3.10$; $0.129$; (b) $0.985$; $0.697$; (c) $42$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=17, subtopic="SL 2.8", difficulty="Hard", pdf_page=15, secondary=["SL 5.6", "SL 2.11"],
 statement=r"The function $f$ is defined by" "\n\n" r"$$f(x)=\frac{x^2+bx+c}{x+d},$$" "\n\n" r"where $x\in\mathbb R$, $x\ne-d$ and $b,c,d\in\mathbb Z$." "\n\n"
 r"The graph of $y=f(x)$ has asymptotes $x=3$ and $y=x+7$. The graph of $y=f(x)$ has a local maximum at $x=-3$." "\n\n"
 r"The equation $|f(x)|=k$ has four solutions." "\n\n"
 r"The graph of $y=g(x)$ is obtained from the graph of $y=f(x)$ by a translation of $\begin{pmatrix}2\\3\end{pmatrix}$.",
 parts=[P("(a)", 1, r"Write down the value of $d$."),
        P("(b)", 2, r"Show that $b=4$."),
        P("(c)", 4, r"Find the value of $c$."),
        P("(d)", 4, r"Sketch the graph of $y=f(x)$ for $-30\le x\le30$. Show the values of any axis intercepts and the coordinates of any local maxima and minima, and label the asymptotes."),
        P("(e)", 2, r"Find the range of possible values of $k$."),
        P("(f)", 4, r"Find the equations of the vertical asymptotes of $y=\dfrac{1}{g(x)}$.")],
 steps=[
  step("(a)", r"Vertical asymptote", ["A1"], r"$x+d=0$ at $x=3$, so $d=-3$."),
  step("(b)", r"Oblique asymptote", ["M1", "A1"], r"$\dfrac{x^2+bx+c}{x-3}=x+7+\dfrac{A}{x-3}$, so $x^2+bx+c=(x+7)(x-3)+A=x^2+4x-21+A$. Comparing coefficients, $b=4$."),
  step("(c)", r"Derivative at $x=-3$", ["M1", "A1", "M1", "A1"], r"$f'(x)=\dfrac{(2x+4)(x-3)-(x^2+4x+c)}{(x-3)^2}$" "\n\n" r"$f'(-3)=0\Rightarrow(-2)(-6)-(9-12+c)=0\Rightarrow12+3-c=0\Rightarrow c=15$"),
  step("(d)", r"Key features", ["A1", "A1", "A1", "A1"], r"$f(x)=\dfrac{x^2+4x+15}{x-3}$: two branches approaching the asymptotes $x=3$ and $y=x+7$; local maximum $(-3,-2)$; local minimum $(9,22)$; $y$-intercept $(0,-5)$. There are no $x$-intercepts (the discriminant $16-60<0$).", gdc=r"Graph $f$ on $-30\le x\le30$ and use the max/min tools."),
  step("(e)", r"Count solutions of $|f(x)|=k$", ["A1", "A1"], r"The left branch of $|f|$ has minimum $2$ and the right branch has minimum $22$; each branch gives two solutions only when $k$ is above its minimum. So four solutions when $k>22$."),
  step("(f)", r"Find $g$", ["(A1)"], r"$g(x)=f(x-2)+3=\dfrac{(x-2)^2+4(x-2)+15}{x-5}+3=\dfrac{x^2+11}{x-5}+3=\dfrac{x^2+3x-4}{x-5}$"),
  step("(f)", r"Zeros of $g$", ["(M1)", "A1", "A1"], r"$\dfrac1{g(x)}=\dfrac{x-5}{(x+4)(x-1)}$, so the vertical asymptotes are $x=-4$ and $x=1$."),
 ],
 final=r"(a) $d=-3$; (c) $c=15$; (d) max $(-3,-2)$, min $(9,22)$, $y$-int $-5$; (e) $k>22$; (f) $x=-4$, $x=1$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=18, subtopic="AHL 5.18", difficulty="Hard", pdf_page=16, secondary=["AHL 5.17", "SL 2.2"],
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=y^3-\dfrac yx$, for $x,y>0$. It is given that $y=2$ when $x=1$.",
 parts=[P("(a)", 3, r"Use Euler's method with a step length of $0.01$ to find an approximate value of $y$ when $x=1.05$."),
        P("(b)", 4, r"By using the substitution $\dfrac1{y^2}=-2z$, show that the differential equation can be expressed as $\dfrac{\mathrm dz}{\mathrm dx}-\dfrac{2z}{x}=1$."),
        P("(c)", 7, r"Hence, solve the differential equation, giving your answer in the form $y=f(x)$."),
        P("(d)", 3, r"Find the domain and range of $f(x)$."),
        P("(e)", 1, r"By considering the shape of the graph of $f(x)$, explain whether Euler's method gives an overestimate or underestimate of the value of $y$ when $x=1.05$.")],
 steps=[
  step("(a)", r"Euler iteration", ["(M1)", "(A1)", "A1"], r"$y_{n+1}=y_n+0.01\left(y_n^3-\dfrac{y_n}{x_n}\right)$" "\n\n"
       r"| $x$ | $1$ | $1.01$ | $1.02$ | $1.03$ | $1.04$ | $1.05$ |" "\n" r"|---|---|---|---|---|---|---|" "\n" r"| $y$ | $2$ | $2.06$ | $2.12702$ | $2.20240$ | $2.28784$ | $2.38559$ |" "\n\n" r"$y(1.05)\approx2.39$"),
  step("(b)", r"Differentiate the substitution", ["M1", "A1"], r"$y^{-2}=-2z\Rightarrow-2y^{-3}\dfrac{\mathrm dy}{\mathrm dx}=-2\dfrac{\mathrm dz}{\mathrm dx}\Rightarrow\dfrac{\mathrm dz}{\mathrm dx}=\dfrac1{y^3}\dfrac{\mathrm dy}{\mathrm dx}$"),
  step("(b)", r"Substitute the DE", ["M1", "A1"], r"$\dfrac{\mathrm dz}{\mathrm dx}=\dfrac1{y^3}\left(y^3-\dfrac yx\right)=1-\dfrac1{xy^2}$. Using $\dfrac1{y^2}=-2z$, this is $1-\dfrac{-2z}{x}=1+\dfrac{2z}{x}$. Hence $\dfrac{\mathrm dz}{\mathrm dx}-\dfrac{2z}{x}=1$."),
  step("(c)", r"Integrating factor", ["M1", "A1"], r"$I(x)=\mathrm e^{\int-\frac2x\mathrm dx}=\mathrm e^{-2\ln x}=\dfrac1{x^2}$"),
  step("(c)", r"Integrate", ["M1", "A1"], r"$\dfrac{\mathrm d}{\mathrm dx}\left(\dfrac{z}{x^2}\right)=\dfrac1{x^2}\Rightarrow\dfrac z{x^2}=-\dfrac1x+c$"),
  step("(c)", r"Initial condition", ["M1", "A1"], r"At $x=1$, $y=2$: $z=-\dfrac1{2(2)^2}=-\dfrac18$, so $-\dfrac18=-1+c\Rightarrow c=\dfrac78$."),
  step("(c)", r"Back-substitute", ["A1"], r"$z=-\dfrac1{2y^2}$: $-\dfrac1{2y^2x^2}=-\dfrac1x+\dfrac78=\dfrac{7x-8}{8x}\Rightarrow y^2=\dfrac4{x(8-7x)}\Rightarrow y=\dfrac{2}{\sqrt{x(8-7x)}}$ (taking $y>0$)."),
  step("(d)", r"Domain and range", ["M1", "A1", "A1"], r"Need $x(8-7x)>0$ with $x>0$: domain $0<x<\dfrac87$." "\n\n" r"$x(8-7x)$ has maximum $\dfrac{16}{7}$ at $x=\dfrac47$, so $y\ge\dfrac{2}{\sqrt{16/7}}=\dfrac{\sqrt7}{2}\approx1.32$. Range: $f(x)\ge\dfrac{\sqrt7}2$."),
  step("(e)", r"Concavity", ["R1"], r"The graph of $f$ is concave up on this interval, so each Euler step follows a tangent that lies below the curve: Euler's method gives an underestimate (exact value $f(1.05)=2.42$)."),
 ],
 final=r"(a) $2.39$; (c) $y=\dfrac{2}{\sqrt{x(8-7x)}}$; (d) domain $0<x<\frac87$, range $y\ge\frac{\sqrt7}2$; (e) underestimate (concave up)", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
