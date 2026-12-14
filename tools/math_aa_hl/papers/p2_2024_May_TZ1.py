from common import *
A = dict(year=2024, session="May", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2024, session="May", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2024-May-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=7, subtopic="SL 1.4", difficulty="Easy", pdf_page=3, secondary=["SL 1.3"],
 statement=r"Darren buys a car for $\$35\,000$. The value of the car decreases by $15\%$ in the first year. After the first year, the value of the car decreases by $11\%$ in each subsequent year." "\n\n" r"When Darren has owned the car for $n$ complete years, the value of the car is less than $10\%$ of its original value.",
 parts=[P("(a)", 2, r"Find the value of the car at the end of the first year."),
        P("(b)", 2, r"Find the value of Darren's car $10$ years after he buys it, giving your answer to the nearest dollar."),
        P("(c)", 3, r"Find the least value of $n$.")],
 steps=[
  step("(a)", r"$85\%$ remains", ["(M1)", "A1"], r"$0.85\times35\,000=\$29\,750$"),
  step("(b)", r"Nine more years at $89\%$", ["(A1)", "A1"], r"$29\,750\times0.89^9=\$10\,423$"),
  step("(c)", r"Inequality", ["(M1)", "(A1)", "A1"], r"$29\,750\times0.89^{n-1}<3500$ gives $n>19.36$, so $n=20$ (check: $n=19$ gives $3651.80$, $n=20$ gives $3250.10$).", gdc=r"Use a table of values of $29750\times0.89^{x-1}$."),
 ],
 final=r"(a) $\$29\,750$; (b) $\$10\,423$; (c) $20$", ms_notes=r"After the first year, the exponent is $n-1$, not $n$.")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 3.1", difficulty="Easy", pdf_page=4, secondary=["SL 3.3"], diagrams=[D + "4.png"],
 statement=r"A monument is in the shape of a right cone with a vertical height of $20$ metres. Oliver stands $5$ metres from the base of the monument. His eye level is $1.8$ metres above the ground and the angle of elevation from Oliver's eye level to the vertex of the cone is $58^\circ$, as shown in the diagram.",
 parts=[P("(a)", 3, r"Find the radius of the base of the cone."),
        P("(b)", 2, r"Find the volume of the monument.")],
 steps=[
  step("(a)", r"Right-angled triangle from the eye", ["(M1)", "(A1)"], r"The vertical rise is $20-1.8=18.2$ m, and the horizontal distance is $r+5$. So $\tan58^\circ=\dfrac{18.2}{r+5}$, giving $r+5=11.3726\ldots$"),
  step("(a)", r"Radius", ["A1"], r"$r=6.37$ m"),
  step("(b)", r"Cone volume", ["(M1)", "A1"], r"$V=\tfrac13\pi(6.3726\ldots)^2(20)=851\text{ m}^3$"),
 ],
 final=r"(a) $6.37$ m; (b) $851\text{ m}^3$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=4, subtopic="SL 4.12", difficulty="Easy", pdf_page=5, secondary=["SL 4.9"],
 statement=r"The random variable $X$ is normally distributed with mean $10$ and standard deviation $2$." "\n\n" r"The probability that $X$ is more than $k$ standard deviations above the mean is $0.1$, where $k\in\mathbb R$.",
 parts=[P("(a)", 2, r"Find the probability that $X$ is more than $1.5$ standard deviations above the mean."),
        P("(b)", 2, r"Find the value of $k$.")],
 steps=[
  step("(a)", r"$X>13$", ["(M1)", "A1"], r"$\mathrm P(X>13)=\mathrm P(Z>1.5)=0.0668$"),
  step("(b)", r"Inverse normal", ["(M1)", "A1"], r"$\mathrm P(Z>k)=0.1$, so $k=\Phi^{-1}(0.9)=1.28$."),
 ],
 final=r"(a) $0.0668$; (b) $1.28$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 5.9", difficulty="Easy", pdf_page=6, diagrams=[D + "6.png"],
 statement=r"A particle moves in a straight line such that it passes through a fixed point $\mathrm O$ at time $t=0$, where $t$ is the time in seconds after passing $\mathrm O$. For $0\le t\le10$ its velocity, $v$ metres per second, is given by $v=2\sin(0.5t)+0.3t-2$. The graph of $v$ is shown in the diagram. The displacement of the particle is measured in metres from $\mathrm O$.",
 parts=[P("(a)", 2, r"Find the smallest value of $t$ when the particle changes direction."),
        P("(b)", 2, r"Find the range of values of $t$ for which the displacement of the particle is increasing."),
        P("(c)", 2, r"Find the displacement of the particle relative to $\mathrm O$ when $t=10$.")],
 steps=[
  step("(a)", r"First zero of $v$", ["(M1)", "A1"], r"$t=1.69$ s"),
  step("(b)", r"$v>0$", ["(M1)", "A1"], r"$1.69<t<6.12$"),
  step("(c)", r"Integrate $v$", ["(M1)", "A1"], r"$s(10)=\displaystyle\int_0^{10}v\,\mathrm dt=-2.13$ m"),
 ],
 final=r"(a) $1.69$; (b) $1.69<t<6.12$; (c) $-2.13$ m", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 4.10", difficulty="Medium", pdf_page=7, secondary=["SL 4.4"],
 statement=r"A class is given two tests, Test A and Test B. Each test is scored out of a total of $100$ marks. The scores of the students are shown in the following table." "\n\n" "| Student | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n| Test A | 52 | 71 | 100 | 93 | 81 | 80 | 88 | 100 | 70 | 61 |\n| Test B | 58 | 80 | 92 | 98 | 90 | 82 | 100 | 100 | 65 | 74 |" "\n\n" r"Let $x$ be the score on Test A and $y$ be the score on Test B. The teacher finds that the equation of the regression line of $y$ on $x$ for these scores is $y=0.822x+18.4$." "\n\n" r"Giovanni was absent for Test A and Paulo was absent for Test B. The teacher uses the regression line of $y$ on $x$ to estimate the missing scores." "\n\n" r"Paulo scored $10$ on Test A. The teacher estimated his score on Test B to be $27$ using $y=0.822(10)+18.4\approx27$." "\n\n" r"Giovanni scored $90$ on Test B. The teacher estimated his score on Test A to be $87$ using $90=0.822x+18.4$, so $x=\dfrac{90-18.4}{0.822}\approx87$.",
 parts=[P("(a)", 2, r"Find the value of Pearson's product-moment correlation coefficient, $r$."),
        P("(b)", 1, r"Give a reason why this method is not appropriate for Paulo."),
        P("(c)", 4, r"(i) Give a reason why this method is not appropriate for Giovanni. (ii) Use an appropriate method to show that the estimated Test A score for Giovanni is $86$ to the nearest integer.")],
 steps=[
  step("(a)", r"Correlation", ["(M1)", "A1"], r"$r=0.901$"),
  step("(b)", r"Extrapolation", ["R1"], r"$x=10$ lies far outside the data range ($52$ to $100$), so this is unreliable extrapolation."),
  step("(c)", r"(i) Wrong regression line", ["R1"], r"To predict $x$ from $y$, you must use the regression line of $x$ on $y$, not rearrange the $y$-on-$x$ line."),
  step("(c)", r"(ii) $x$ on $y$", ["(M1)", "A1", "A1"], r"$x=0.987124\ldots y-3.21970\ldots$. Substituting $y=90$ gives $x=85.62\ldots\approx86$.", gdc=r"Run linear regression with Test B as the independent list and Test A as the dependent list."),
 ],
 final=r"(a) $0.901$; (c)(ii) $86$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="SL 4.8", difficulty="Easy", pdf_page=9,
 statement=r"In Happyland, the weather on any given day is independent of the weather on any other day. On any day in May, the probability of rain is $0.2$. May has $31$ days." "\n\n" r"Find the probability that",
 parts=[P("(a)", 2, r"it rains on exactly $10$ days in May;"),
        P("(b)", 2, r"it rains on at least $10$ days in May;"),
        P("(c)", 2, r"the first day that it rains in May is the $10$th day.")],
 steps=[
  step("(a)", r"Binomial", ["(M1)", "A1"], r"$X\sim\mathrm B(31,0.2)$, so $\mathrm P(X=10)=0.0419$."),
  step("(b)", r"Upper tail", ["(M1)", "A1"], r"$\mathrm P(X\ge10)=1-\mathrm P(X\le9)=0.0746$"),
  step("(c)", r"Nine dry days then rain", ["(M1)", "A1"], r"$0.8^9\times0.2=0.0268$"),
 ],
 final=r"(a) $0.0419$; (b) $0.0746$; (c) $0.0268$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 5.18", difficulty="Medium", pdf_page=10, secondary=["AHL 5.15"],
 statement=r"Solve the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=x+y$, given that $y=2$ when $x=0$. Give your answer in the form $y=f(x)$.",
 parts=[P("", 7, r"Solve the differential equation.")],
 steps=[
  step("", r"Integrating factor", ["(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}-y=x$, so the integrating factor is $\mathrm e^{\int-1\,\mathrm dx}=\mathrm e^{-x}$."),
  step("", r"Multiply through", ["A1"], r"$\dfrac{\mathrm d}{\mathrm dx}\left(\mathrm e^{-x}y\right)=x\mathrm e^{-x}$"),
  step("", r"Integration by parts", ["(M1)", "A1"], r"$\mathrm e^{-x}y=\displaystyle\int x\mathrm e^{-x}\,\mathrm dx=-x\mathrm e^{-x}-\mathrm e^{-x}+c$, so $y=-x-1+c\mathrm e^x$."),
  step("", r"Initial condition", ["(M1)", "A1"], r"$2=-1+c$, so $c=3$ and $y=3\mathrm e^x-x-1$."),
 ],
 final=r"$y=3\mathrm e^x-x-1$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 4.14", difficulty="Medium", pdf_page=11,
 statement=r"A continuous random variable $X$ has a probability density function $f$ given by" "\n\n" r"$$f(x)=\begin{cases}kx, & 0\le x\le k\\ 2kx-x^2, & k<x\le2k\\ 0, & \text{otherwise}\end{cases}$$" "\n\n" r"where $k>0$.",
 parts=[P("(a)", 2, r"Show that $k$ satisfies the equation $7k^3=6$."),
        P("(b)", 4, r"Find the median of $X$.")],
 steps=[
  step("(a)", r"Total probability", ["M1", "A1"], r"$\displaystyle\int_0^k kx\,\mathrm dx+\int_k^{2k}(2kx-x^2)\,\mathrm dx=\frac{k^3}{2}+\left(3k^3-\frac{7k^3}{3}\right)=\frac{7k^3}{6}=1$, so $7k^3=6$."),
  step("(b)", r"Probability up to $k$", ["(M1)", "(A1)"], r"$k=\sqrt[3]{6/7}=0.949914\ldots$, and $\displaystyle\int_0^k kx\,\mathrm dx=\frac{k^3}{2}=\frac37<0.5$. So the median $m$ is greater than $k$."),
  step("(b)", r"Solve for $m$", ["(M1)", "A1"], r"$\displaystyle\int_k^m(2kx-x^2)\,\mathrm dx=\frac1{14}$ gives $m=1.03$."),
 ],
 final=r"(b) $m=1.03$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 1.10", difficulty="Hard", pdf_page=12, diagrams=[D + "12.png"],
 statement=r"A group of $10$ children includes one pair of brothers, Alvin and Bobby, and one pair of sisters, Catalina and Daniela. The children are to be seated at $10$ desks which are arranged in two rows of five, as shown in the diagram." "\n\n" r"Alvin and Bobby must be seated next to each other in the same row.",
 parts=[P("(a)", 3, r"Find the total number of ways the children can be seated."),
        P("(b)", 4, r"After an argument, Catalina and Daniela must not be seated next to each other. Alvin and Bobby must still be seated next to each other. Find the total number of ways the children can be seated.")],
 steps=[
  step("(a)", r"Place Alvin and Bobby", ["(A1)", "(A1)", "A1"], r"Each row has $4$ adjacent pairs, so there are $8$ pairs in total, and $2$ orders within a pair: $16$ ways. The remaining $8$ children: $8!$. Total $16\times8!=645\,120$."),
  step("(b)", r"Complement: C and D also adjacent", ["(M1)"], r"Subtract the arrangements where Catalina and Daniela are also adjacent."),
  step("(b)", r"A and B at the end of a row", ["(A1)"], r"$8$ such placements. This leaves $6$ adjacent pairs for C and D ($\times2$ orders), so $8\times12\times6!=69\,120$."),
  step("(b)", r"A and B not at an end", ["(A1)"], r"$8$ such placements, leaving $5$ adjacent pairs: $8\times10\times6!=57\,600$."),
  step("(b)", r"Answer", ["A1"], r"$645\,120-(69\,120+57\,600)=518\,400$"),
 ],
 final=r"(a) $645\,120$; (b) $518\,400$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 3.7", difficulty="Medium", pdf_page=13, secondary=["SL 3.8", "SL 5.3"], diagrams=[D + "13.png"],
 statement=r"Sule Skerry and Rockall are small islands in the Atlantic Ocean, in the same time zone. On a given day, the height of water in metres at Sule Skerry is modelled by the function $H(t)=1.63\sin\big(0.513(t-8.20)\big)+2.13$, where $t$ is the number of hours after midnight. The graph shows the height of the water for $15$ hours, starting at midnight." "\n\n" r"At low tide the height of the water is $0.50$ m. At high tide the height of the water is $3.76$ m. All heights are given correct to two decimal places." "\n\n" r"On the same day, the height of water at the second island, Rockall, is modelled by $h(t)=a\sin\big(b(t-c)\big)+d$, where $t$ is the number of hours after midnight and $a,b,c,d>0$. The first low tide occurs at 02:41 when the height of the water is $0.40$ m. The first high tide occurs at 09:02 when the height of the water is $2.74$ m." "\n\n" r"When $t=T$, the height of the water at Sule Skerry is the same as the height of the water at Rockall for the first time.",
 parts=[P("(a)", 3, r"The length of time between the first low tide and the first high tide is $6$ hours and $m$ minutes. Find the value of $m$ to the nearest integer."),
        P("(b)", 2, r"Between two consecutive high tides, determine the length of time, in hours, for which the height of the water is less than $1$ metre."),
        P("(c)", 2, r"Find the rate of change of the height of the water when $t=13$, giving your answer in metres per hour."),
        P("(d)", 7, r"Find the values of $a$, $b$, $c$ and $d$."),
        P("(e)", 2, r"Find the value of $T$.")],
 steps=[
  step("(a)", r"Times of low and high tide", ["(M1)", "(A1)", "A1"], r"The first low tide is at $t=5.13801\ldots$ and the first high tide at $t=11.2619\ldots$. The difference is $6.12396\ldots$ h, and $0.12396\times60=7.44$, so $m=7$.", gdc=r"Use the minimum and maximum functions on the graph of $H$."),
  step("(b)", r"Solve $H=1$", ["(M1)", "A1"], r"$t=3.56919\ldots$ and $t=6.70684\ldots$, so the time is $3.14$ hours."),
  step("(c)", r"Derivative", ["(M1)", "A1"], r"$H'(13)=-0.651$ m per hour"),
  step("(d)", r"Amplitude and axis", ["A1", "A1"], r"$a=\dfrac{2.74-0.40}{2}=1.17$ and $d=\dfrac{2.74+0.40}{2}=1.57$"),
  step("(d)", r"Period", ["(M1)", "(A1)", "A1"], r"Low to high is $6$ h $21$ min $=6.35$ h, so the period is $12.7$ h and $b=\dfrac{2\pi}{12.7}=0.495$."),
  step("(d)", r"Phase", ["(M1)", "A1"], r"The curve crosses its principal axis going up halfway between low and high tide: $c=\tfrac12\left(2\tfrac{41}{60}+9\tfrac{2}{60}\right)=5.86$."),
  step("(e)", r"Intersection", ["(M1)", "A1"], r"$H(t)=h(t)$ first at $T=4.16$.", gdc=r"Graph both models and find the first intersection."),
 ],
 final=r"(a) $7$; (b) $3.14$ h; (c) $-0.651$ m/h; (d) $a=1.17,\ b=0.495,\ c=5.86,\ d=1.57$; (e) $4.16$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 5.14", difficulty="Hard", pdf_page=15, secondary=["SL 5.4", "SL 2.10"], diagrams=[D + "15.png"],
 statement=r"Consider the curve $C$ defined by the equation $\mathrm e^{x+y}=x^2+y^2$, shown in the diagram. The curve has a line of symmetry $y=x$." "\n\n" r"There are two points on the curve $C$ where the tangent is horizontal. These points are labelled $\mathrm P$ and $\mathrm Q$.",
 parts=[P("(a)", 5, r"Show that $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{2x-\mathrm e^{x+y}}{\mathrm e^{x+y}-2y}$."),
        P("(b)", 9, r"(i) Show that the $x$-coordinates of points $\mathrm P$ and $\mathrm Q$ satisfy the equation $2x^2+\big(\ln(2x)\big)^2-2x\ln(2x)-2x=0$. (ii) Hence, find the coordinates of $\mathrm P$ and the coordinates of $\mathrm Q$."),
        P("(c)", 1, r"Using the line of symmetry, write down the coordinates of the points on the curve $C$ where the tangent is vertical."),
        P("(d)", 4, r"Find the coordinates of the point on the curve $C$ where the tangent has a gradient of $-1$.")],
 steps=[
  step("(a)", r"Implicit differentiation", ["M1", "A1"], r"$\left(1+\dfrac{\mathrm dy}{\mathrm dx}\right)\mathrm e^{x+y}=2x+2y\dfrac{\mathrm dy}{\mathrm dx}$"),
  step("(a)", r"Rearrange", ["M1", "A1", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}\left(\mathrm e^{x+y}-2y\right)=2x-\mathrm e^{x+y}$, so $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{2x-\mathrm e^{x+y}}{\mathrm e^{x+y}-2y}$."),
  step("(b)", r"(i) Horizontal tangent", ["M1", "A1"], r"The numerator is zero: $\mathrm e^{x+y}=2x$, so $x+y=\ln(2x)$ and $y=\ln(2x)-x$."),
  step("(b)", r"(i) Substitute into the curve", ["M1", "A1"], r"$2x=x^2+\big(\ln(2x)-x\big)^2$, which expands to $2x^2+(\ln2x)^2-2x\ln(2x)-2x=0$."),
  step("(b)", r"(ii) Solve", ["(M1)", "A1", "A1"], r"$x=0.331$ or $x=1.84$", gdc=r"Graph the equation in (b)(i) for $x>0$ and find the zeros."),
  step("(b)", r"(ii) Coordinates", ["(M1)", "A1"], r"$y=\ln(2x)-x$ gives $\mathrm P(0.331,\,-0.743)$ and $\mathrm Q(1.84,\,-0.538)$."),
  step("(c)", r"Reflect in $y=x$", ["A1"], r"$(-0.743,\,0.331)$ and $(-0.538,\,1.84)$"),
  step("(d)", r"Gradient $-1$", ["M1", "A1"], r"$\dfrac{2x-\mathrm e^{x+y}}{\mathrm e^{x+y}-2y}=-1$ gives $2x=2y$, so $y=x$."),
  step("(d)", r"Substitute", ["(M1)", "A1"], r"$\mathrm e^{2x}=2x^2$, so $x=-0.451$. The point is $(-0.451,\,-0.451)$."),
 ],
 final=r"(b) $\mathrm P(0.331,-0.743)$, $\mathrm Q(1.84,-0.538)$; (c) $(-0.743,0.331),(-0.538,1.84)$; (d) $(-0.451,-0.451)$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=20, subtopic="AHL 3.16", difficulty="Hard", pdf_page=16, secondary=["AHL 3.13", "AHL 3.12"],
 statement=r"Consider the non-zero vectors $\boldsymbol u$ and $\boldsymbol v$. Let $\theta$ be the angle between $\boldsymbol u$ and $\boldsymbol v$." "\n\n" r"A triangle $\mathrm{ABC}$ has vertices $\mathrm A(0,1,2)$, $\mathrm B(p,q,3)$ and $\mathrm C(3,2,1)$, where $p,q\in\mathbb Q$. The vectors $\boldsymbol u$ and $\boldsymbol v$ are defined as $\boldsymbol u=\overrightarrow{\mathrm{AB}}$ and $\boldsymbol v=\overrightarrow{\mathrm{AC}}$. It is given that $\boldsymbol u\cdot\boldsymbol v=3$ and the area of triangle $\mathrm{ABC}$ is $\sqrt6$." "\n\n" r"Consider a new point $\mathrm D$, and let $\boldsymbol w=\overrightarrow{\mathrm{CD}}$. It is given that $\boldsymbol u\cdot\boldsymbol w=\boldsymbol v\cdot\boldsymbol w=0$ and the area of triangle $\mathrm{ACD}$ is $5$ square units.",
 parts=[P("(a)", 2, r"Using the definitions of $\boldsymbol u\cdot\boldsymbol v$ and $\boldsymbol u\times\boldsymbol v$ in terms of $|\boldsymbol u|$, $|\boldsymbol v|$ and $\theta$, show that $(\boldsymbol u\cdot\boldsymbol v)^2+|\boldsymbol u\times\boldsymbol v|^2=|\boldsymbol u|^2|\boldsymbol v|^2$."),
        P("(b)", 13, r"(i) Find the value of $|\boldsymbol u\times\boldsymbol v|$. (ii) Hence, or otherwise, find the value of $|\boldsymbol u|$. (iii) Hence, or otherwise, find the possible values of $p$ and the corresponding values of $q$."),
        P("(c)", 5, r"Assuming that $p=1$, find the possible vectors for $\boldsymbol w$.")],
 steps=[
  step("(a)", r"Pythagorean identity", ["M1", "A1"], r"$(|\boldsymbol u||\boldsymbol v|\cos\theta)^2+(|\boldsymbol u||\boldsymbol v|\sin\theta)^2=|\boldsymbol u|^2|\boldsymbol v|^2(\cos^2\theta+\sin^2\theta)=|\boldsymbol u|^2|\boldsymbol v|^2$"),
  step("(b)", r"(i) Area formula", ["(M1)", "A1"], r"$\tfrac12|\boldsymbol u\times\boldsymbol v|=\sqrt6$, so $|\boldsymbol u\times\boldsymbol v|=2\sqrt6\approx4.90$."),
  step("(b)", r"(ii) Use (a)", ["A1", "(A1)", "(M1)", "A1"], r"$\boldsymbol v=\begin{pmatrix}3\\1\\-1\end{pmatrix}$, so $|\boldsymbol v|=\sqrt{11}$. Then $9+24=11|\boldsymbol u|^2$, so $|\boldsymbol u|=\sqrt3$."),
  step("(b)", r"(iii) Scalar product", ["A1", "(M1)", "A1"], r"$\boldsymbol u=\begin{pmatrix}p\\q-1\\1\end{pmatrix}$, and $\boldsymbol u\cdot\boldsymbol v=3p+q-1-1=3$, so $q=5-3p$."),
  step("(b)", r"(iii) Magnitude", ["(M1)", "(M1)", "A1"], r"$p^2+(q-1)^2+1=3$, so $p^2+(4-3p)^2=2$. This gives $10p^2-24p+14=0$."),
  step("(b)", r"(iii) Solve", ["A1", "A1"], r"$p=1,\ q=2$ or $p=\dfrac75,\ q=\dfrac45$"),
  step("(c)", r"Perpendicular conditions", ["(M1)", "(A1)"], r"With $p=1$, $\boldsymbol u=(1,1,1)$. Let $\boldsymbol w=(x,y,z)$: $x+y+z=0$ and $3x+y-z=0$, so $y=-2x$ and $z=x$."),
  step("(c)", r"Area condition", ["(M1)", "A1"], r"$\boldsymbol w\perp\boldsymbol v$, so $\tfrac12|\boldsymbol w||\boldsymbol v|=5$ and $|\boldsymbol w|=\dfrac{10}{\sqrt{11}}$. Then $6x^2=\dfrac{100}{11}$, giving $x=\pm1.2309\ldots$"),
  step("(c)", r"Vectors", ["A1"], r"$\boldsymbol w=\pm\dfrac{10}{\sqrt{66}}\begin{pmatrix}1\\-2\\1\end{pmatrix}\approx\pm\begin{pmatrix}1.23\\-2.46\\1.23\end{pmatrix}$"),
 ],
 final=r"(b) $2\sqrt6$; $\sqrt3$; $(p,q)=(1,2)$ or $\left(\frac75,\frac45\right)$; (c) $\pm\frac{10}{\sqrt{66}}(1,-2,1)$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
