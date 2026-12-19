from common import *
A = dict(year=2026, session="May", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2026, session="May", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2026-May-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=7, subtopic="SL 4.2", difficulty="Easy", pdf_page=3, secondary=["SL 4.3"], diagrams=[D + "3.png"],
 statement=r"A group of $52$ students have their heights measured in cm. The cumulative frequency graph for the heights of the students is shown in the diagram." "\n\n"
 r"The heights of the students are shown in the following frequency table where $p,q\in\mathbb N$." "\n\n"
 r"| Height ($h$ cm) | Frequency |" "\n" r"|---|---|" "\n" r"| $155\le h<160$ | $3$ |" "\n" r"| $160\le h<165$ | $8$ |" "\n" r"| $165\le h<170$ | $14$ |" "\n" r"| $170\le h<175$ | $p$ |" "\n" r"| $175\le h<180$ | $q$ |",
 parts=[P("(a)", 2, r"Use the graph to find an estimate of the median height."),
        P("(b)(i)", 2, r"Find the value of $p$ and the value of $q$."),
        P("(b)(ii)", 3, r"Use the frequency table to find an estimate of the mean height, giving your answer to four significant figures.")],
 steps=[
  step("(a)", r"Read at half the total", ["(M1)", "A1"], r"At a cumulative frequency of $26$, the height is about $170$ cm (accept $170$ to $171$)."),
  step("(b)(i)", r"Differences of cumulative frequencies", ["(M1)", "A1"], r"The cumulative frequency is $25$ at $170$, $42$ at $175$ and $52$ at $180$, so $p=42-25=17$ and $q=52-42=10$."),
  step("(b)(ii)", r"Midpoints", ["(M1)", "(M1)"], r"$3(157.5)+8(162.5)+14(167.5)+17(172.5)+10(177.5)=8825$"),
  step("(b)(ii)", r"Mean", ["A1"], r"$\dfrac{8825}{52}=169.711\ldots\approx169.7$ cm"),
 ],
 final=r"(a) $170$ cm; (b)(i) $p=17$, $q=10$; (b)(ii) $169.7$ cm", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=4, subtopic="SL 5.3", difficulty="Easy", pdf_page=6, secondary=["SL 2.7"],
 statement=r"Consider a function $f$ which has a first derivative given by $f'(x)=x^2-x-1$, where $x\in\mathbb R$.",
 parts=[P("", 4, r"Find the range of values of $x$ for which $f$ is decreasing.")],
 steps=[
  step("", r"Critical values", ["(M1)", "(A1)"], r"$x^2-x-1=0\Rightarrow x=\dfrac{1\pm\sqrt5}{2}$, i.e. $-0.618\ldots$ and $1.618\ldots$"),
  step("", r"Decreasing where $f'<0$", ["(R1)", "A1"], r"$f'(x)<0$ between the roots: $\dfrac{1-\sqrt5}{2}<x<\dfrac{1+\sqrt5}{2}$ ($-0.618<x<1.62$)."),
 ],
 final=r"$\frac{1-\sqrt5}{2}<x<\frac{1+\sqrt5}{2}$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 3.7", difficulty="Easy", pdf_page=7, diagrams=[D + "7.png"],
 statement=r"A Ferris wheel with radius $20$ metres rotates at a constant speed. The centre of the wheel is $23$ metres above the ground, as shown in the diagram (not to scale). $\mathrm P$ is a point on the wheel." "\n\n"
 r"The wheel starts moving with $\mathrm P$ at the lowest point and completes one revolution in $4$ minutes." "\n\n"
 r"The height, $h$ metres, of $\mathrm P$ above the ground after $t$ minutes is given by $h=a-b\cos(ct)^\circ$, where $a,b,c\in\mathbb Z^+$.",
 parts=[P("(a)", 4, r"Find the value of $a$, the value of $b$ and the value of $c$."),
        P("(b)", 2, r"The height can also be given as $h(t)=a-b\sin\left(c(t+d)\right)^\circ$, where $d\in\mathbb Z^+$. Find the smallest positive value of $d$.")],
 steps=[
  step("(a)", r"Centre and radius", ["A1", "A1"], r"$a=23$ (height of the centre) and $b=20$ (radius)."),
  step("(a)", r"Period", ["(M1)", "A1"], r"$\dfrac{360}{c}=4\Rightarrow c=90$"),
  step("(b)", r"Match a point", ["(M1)", "A1"], r"At $t=0$, $h=3$: $3=23-20\sin(90d)^\circ\Rightarrow\sin(90d)^\circ=1\Rightarrow90d=90$, so $d=1$."),
 ],
 final=r"(a) $a=23$, $b=20$, $c=90$; (b) $d=1$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 5.11", difficulty="Medium", pdf_page=8, secondary=["SL 5.8"], diagrams=[D + "8.png"],
 statement=r"Consider the function $g$ defined as $g(x)=x^3-3x+2\sin x$, where $x\in\mathbb R$." "\n\n"
 r"The graph of $g$ has a local maximum at point $\mathrm A$ and a local minimum at point $\mathrm B$. The line $(\mathrm{AB})$ passes through the origin $\mathrm O$ at $(0,\,0)$." "\n\n"
 r"The region $R$ is enclosed by the graph of $g$ and the line segment $[\mathrm{OB}]$, as shown in the diagram.",
 parts=[P("(a)", 2, r"Find the coordinates of point $\mathrm A$ and the coordinates of point $\mathrm B$."),
        P("(b)", 5, r"Find the area of $R$.")],
 steps=[
  step("(a)", r"Turning points", ["A1", "A1"], r"$\mathrm A(-0.700,\,0.469)$ and $\mathrm B(0.700,\,-0.469)$", gdc=r"Use the maximum and minimum tools on the graph of $g$."),
  step("(b)", r"Line $(\mathrm{AB})$", ["(M1)", "(A1)"], r"The gradient is $-\dfrac{0.468564\ldots}{0.700108\ldots}=-0.669274\ldots$, so the line is $y=-0.669274\ldots x$."),
  step("(b)", r"Area between line and curve", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int_0^{0.700108\ldots}\left(-0.669274\ldots x-g(x)\right)\mathrm dx=0.0406871\ldots\approx0.0407$"),
 ],
 final=r"(a) $\mathrm A(-0.700,\,0.469)$, $\mathrm B(0.700,\,-0.469)$; (b) $0.0407$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 4.9", difficulty="Hard", pdf_page=9, secondary=["SL 4.6"],
 statement=r"A large group of adults have their heights measured. The heights of the adults are normally distributed with mean $\mu$ cm and standard deviation $\sigma$ cm." "\n\n"
 r"The probability that one of the adults chosen at random has a height greater than $171$ cm is $0.4$." "\n\n"
 r"If one of the adults with a height greater than $171$ cm is chosen at random, the probability that their height is greater than $175$ cm is $0.35$.",
 parts=[P("", 7, r"Find the value of $\mu$ and the value of $\sigma$.")],
 steps=[
  step("", r"First $z$-score", ["(M1)", "(A1)"], r"$\mathrm P(H<171)=0.6\Rightarrow\dfrac{171-\mu}{\sigma}=0.253347\ldots$"),
  step("", r"Conditional probability", ["(M1)", "(A1)"], r"$\dfrac{\mathrm P(H>175)}{\mathrm P(H>171)}=0.35\Rightarrow\mathrm P(H>175)=0.14$"),
  step("", r"Second $z$-score", ["(A1)"], r"$\mathrm P(H<175)=0.86\Rightarrow\dfrac{175-\mu}{\sigma}=1.08031\ldots$"),
  step("", r"Solve", ["(M1)", "A1"], r"$\sigma=\dfrac{4}{1.08031\ldots-0.253347\ldots}=4.83692\ldots\approx4.84$, $\mu=169.774\ldots\approx170$"),
 ],
 final=r"$\mu=170$, $\sigma=4.84$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=4, subtopic="AHL 5.14", difficulty="Easy", pdf_page=10,
 statement=r"The air inside an airtight syringe is compressed so that its volume, $V\text{ cm}^3$, decreases." "\n\n"
 r"The air pressure, $P$ Newtons per $\text{cm}^2$, within the syringe is inversely proportional to the volume so that $PV=135$." "\n\n"
 r"At a given time, the volume of air is $20\text{ cm}^3$ and is decreasing at a rate of $8\text{ cm}^3$ per minute.",
 parts=[P("", 4, r"Find the rate of increase in the air pressure at this time.")],
 steps=[
  step("", r"Chain rule", ["(M1)", "(A1)"], r"$P=\dfrac{135}{V}$, so $\dfrac{\mathrm dP}{\mathrm dt}=-\dfrac{135}{V^2}\cdot\dfrac{\mathrm dV}{\mathrm dt}$"),
  step("", r"Substitute", ["(A1)", "A1"], r"$\dfrac{\mathrm dP}{\mathrm dt}=-\dfrac{135}{400}(-8)=2.7\text{ N cm}^{-2}\text{ min}^{-1}$"),
 ],
 final=r"$2.7\text{ N cm}^{-2}$ per minute", ms_notes=r"$\frac{\mathrm dV}{\mathrm dt}=-8$ because the volume is decreasing.")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 4.14", difficulty="Medium", pdf_page=11, diagrams=[D + "11.png"],
 statement=r"The continuous random variable $X$ has a probability distribution $f$ defined as" "\n\n"
 r"$$f(x)=\begin{cases}\dfrac bax, & 0\le x\le a\\[6pt]\dfrac{b}{a-5}(x-5), & a<x\le5\end{cases}$$" "\n\n" r"where $0<a<5$ and $b\in\mathbb Q^+$. The graph of $f$ is shown in the diagram." "\n\n" r"It is given that $\mathrm E(X)=3.2$.",
 parts=[P("(a)", 2, r"Show that $b=0.4$."),
        P("(b)", 4, r"Find the value of $a$.")],
 steps=[
  step("(a)", r"Area of the triangle", ["(M1)", "A1"], r"The total area is $1$: $\tfrac12(5)(b)=1\Rightarrow b=0.4$."),
  step("(b)", r"Expected value", ["(M1)", "(A1)"], r"$\mathrm E(X)=\displaystyle\int_0^a\frac{0.4}{a}x^2\,\mathrm dx+\int_a^5\frac{0.4}{a-5}(x^2-5x)\,\mathrm dx$"),
  step("(b)", r"Solve", ["(M1)", "A1"], r"Setting this equal to $3.2$ gives $a=4.6$.", gdc=r"Solve the integral equation numerically."),
 ],
 final=r"(a) shown; (b) $a=4.6$", ms_notes=r"For a triangular distribution on $[0,5]$ with peak at $a$, $\mathrm E(X)=\frac{0+a+5}{3}$, so $a=4.6$ directly.")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 1.14", difficulty="Medium", pdf_page=12, secondary=["AHL 1.13"],
 statement=r"Consider the equation $z^3=c$, where $z\in\mathbb C$ and $c$ is a positive constant. One of the solutions of the equation is $z=-2+2\mathrm i\sqrt3$." "\n\n" r"The solutions of $(\mathrm iz)^3=c$ can be represented on an Argand diagram by three points $\mathrm A$, $\mathrm B$ and $\mathrm C$.",
 parts=[P("(a)", 2, r"Find the value of $c$."),
        P("(b)", 2, r"Write down the other two solutions of $z^3=c$ giving your answers in the form $a+b\mathrm i$, where $a,b\in\mathbb R$."),
        P("(c)", 2, r"Find the solutions of $(\mathrm iz)^3=c$ giving your answers in the form $a+b\mathrm i$, where $a,b\in\mathbb R$."),
        P("(d)", 2, r"Find the area of the triangle $\mathrm{ABC}$.")],
 steps=[
  step("(a)", r"Cube", ["(M1)", "A1"], r"$-2+2\mathrm i\sqrt3=4\mathrm e^{\frac{2\pi}{3}\mathrm i}$, so $c=4^3\mathrm e^{2\pi\mathrm i}=64$."),
  step("(b)", r"Other cube roots", ["A1", "A1"], r"$z=4$ and $z=-2-2\mathrm i\sqrt3$"),
  step("(c)", r"Divide by $\mathrm i$", ["(M1)", "A1"], r"$z=\dfrac{w}{\mathrm i}=-\mathrm iw$ for each root $w$: $z=-4\mathrm i$, $z=2\sqrt3+2\mathrm i$, $z=-2\sqrt3+2\mathrm i$."),
  step("(d)", r"Equilateral triangle", ["(M1)", "A1"], r"The points have modulus $4$ and are $\frac{2\pi}{3}$ apart: area $=3\times\tfrac12(4)^2\sin\frac{2\pi}{3}=12\sqrt3\approx20.8$"),
 ],
 final=r"(a) $64$; (b) $4$, $-2-2\sqrt3\,\mathrm i$; (c) $-4\mathrm i$, $\pm2\sqrt3+2\mathrm i$; (d) $12\sqrt3\approx20.8$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 5.16", difficulty="Hard", pdf_page=13, diagrams=[D + "13.png"],
 statement=r"Consider the curve $(x-d)^2+(y-2)^2=4$ where $x,y\in\mathbb R$ and $d>2$, shown in the diagram." "\n\n" r"The region enclosed by the curve is rotated through $2\pi$ radians around the $y$-axis to form a solid, $S$." "\n\n" r"It is given that the volume of $S$ is $50\pi^2\text{ cm}^3$.",
 parts=[P("(a)", 6, r"Show that the volume of $S$ is given by $4\pi d\displaystyle\int_0^4\sqrt{4-(y-2)^2}\,\mathrm dy$."),
        P("(b)", 2, r"Find the value of $d$.")],
 steps=[
  step("(a)", r"Two branches", ["M1", "A1"], r"$x=d\pm\sqrt{4-(y-2)^2}$: outer branch $x_2=d+\sqrt{4-(y-2)^2}$, inner branch $x_1=d-\sqrt{4-(y-2)^2}$."),
  step("(a)", r"Washer method", ["M1", "A1"], r"$V=\pi\displaystyle\int_0^4\left(x_2^2-x_1^2\right)\mathrm dy$"),
  step("(a)", r"Difference of squares", ["M1", "A1"], r"$x_2^2-x_1^2=(x_2+x_1)(x_2-x_1)=2d\cdot2\sqrt{4-(y-2)^2}$, so $V=4\pi d\displaystyle\int_0^4\sqrt{4-(y-2)^2}\,\mathrm dy$."),
  step("(b)", r"Evaluate and solve", ["(M1)", "A1"], r"The integral is the area of a semicircle of radius $2$, i.e. $2\pi$, so $V=8\pi^2d=50\pi^2\Rightarrow d=\dfrac{25}{4}=6.25$."),
 ],
 final=r"(a) shown; (b) $d=6.25$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=13, subtopic="SL 1.4", difficulty="Medium", pdf_page=14, secondary=["SL 1.5"],
 statement=r"At the start of 2026, Lavinia receives a gift of $\$15\,000$. She wants to buy a boat which costs $\$28\,000$ so she decides to invest her money." "\n\n"
 r"On 1 January 2026 Lavinia invests her money in a bank account which pays interest at a nominal annual rate of $4.8\%$, compounded **quarterly**. The interest is paid into her account on the last day of each quarter. She makes no further deposits to, or withdrawals from, the account." "\n\n"
 r"The cost of the boat at the start of 2026 was $\$28\,000$, and it depreciates at a constant annual rate of $r\%$. After one year the cost of the boat is $\$26\,222$." "\n\n"
 r"Due to this depreciation, Lavinia will be able to buy the boat before 2039. She will buy the boat as soon as she has enough money in her bank account to pay for it.",
 parts=[P("(a)", 3, r"Find the amount of money Lavinia will have in her bank account on 1 January 2031. Give your answer correct to the nearest dollar."),
        P("(b)", 3, r"Show that Lavinia will first have more than $\$28\,000$ in her bank account during the year 2039."),
        P("(c)", 2, r"Find the value of $r$."),
        P("(d)", 5, r"Determine the year during which Lavinia will buy the boat.")],
 steps=[
  step("(a)", r"Compound interest", ["(M1)", "(A1)", "A1"], r"$15\,000(1.012)^{20}=19\,041.51\ldots\approx\$19\,042$"),
  step("(b)", r"Solve for the time", ["(M1)", "(A1)", "A1"], r"$15\,000(1.012)^{4x}=28\,000\Rightarrow x=13.0810\ldots$ years ($52.32\ldots$ quarters), which is during 2039."),
  step("(c)", r"Depreciation rate", ["(M1)", "A1"], r"$28\,000\left(1-\frac{r}{100}\right)=26\,222\Rightarrow r=6.35$"),
  step("(d)", r"Value of the boat", ["(A1)"], r"After $x$ years the boat costs $28\,000(0.9365)^x$."),
  step("(d)", r"Equate", ["(M1)", "(A1)", "(A1)"], r"$15\,000(1.012)^{4x}=28\,000(0.9365)^x\Rightarrow x=5.50788\ldots$", gdc=r"Graph both functions and find the intersection."),
  step("(d)", r"Year", ["A1"], r"$5.5$ years after 1 January 2026, i.e. during 2031."),
 ],
 final=r"(a) $\$19\,042$; (b) shown ($13.08$ years); (c) $r=6.35$; (d) 2031", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 3.17", difficulty="Hard", pdf_page=15, secondary=["AHL 3.13", "AHL 3.16", "SL 3.1"], diagrams=[D + "15.png"],
 statement=r"A child's toy is made from a solid right cone and a solid hemisphere of equal radius. The circular faces of each solid are joined to form a single circle $C$. The point $\mathrm P$ lies on the circumference of $C$, and the point $\mathrm V$ is the vertex of the cone, as shown in the diagram (not to scale). In this question, all units are given in cm." "\n\n"
 r"The toy is positioned so that the circle $C$ lies completely within the plane defined by $x+2y-z=5$. The point $\mathrm P$ has coordinates $(-3,\,6,\,4)$ and the point $\mathrm V$ has coordinates $(4,\,16,\,-5)$." "\n\n"
 r"The toy is rotated so that the position of the vertex is fixed at $\mathrm V$ and the image $\mathrm P'$ of the point $\mathrm P$ has coordinates $(-9,\,11,\,1)$.",
 parts=[P("(a)", 3, r"Find a vector equation for the line passing through $\mathrm V$ and the centre of $C$."),
        P("(b)", 3, r"Find the coordinates of the centre of $C$."),
        P("(c)(i)", 2, r"Show that the radius of $C$ is $\sqrt{14}$ cm."),
        P("(c)(ii)", 4, r"Find the total surface area of the toy."),
        P("(d)", 3, r"Find angle $\mathrm P\hat{\mathrm V}\mathrm P'$, giving your answer in degrees."),
        P("(e)", 4, r"Find an equation of the plane containing the points $\mathrm P$, $\mathrm V$ and $\mathrm P'$, giving your answer in the form $ax+by+cz=d$, where $a,b,c,d\in\mathbb Z$.")],
 steps=[
  step("(a)", r"Axis is normal to the plane", ["(A1)", "(M1)", "A1"], r"$\boldsymbol r=\begin{pmatrix}4\\16\\-5\end{pmatrix}+\lambda\begin{pmatrix}1\\2\\-1\end{pmatrix}$"),
  step("(b)", r"Meet the plane", ["(M1)", "(A1)"], r"$(4+\lambda)+2(16+2\lambda)-(-5-\lambda)=5\Rightarrow6\lambda+41=5\Rightarrow\lambda=-6$"),
  step("(b)", r"Centre", ["A1"], r"$(-2,\,4,\,1)$"),
  step("(c)(i)", r"Distance from centre to $\mathrm P$", ["(M1)", "A1"], r"$\sqrt{(-3+2)^2+(6-4)^2+(4-1)^2}=\sqrt{1+4+9}=\sqrt{14}$"),
  step("(c)(ii)", r"Hemisphere", ["(A1)"], r"Curved surface $=2\pi(\sqrt{14})^2=28\pi$"),
  step("(c)(ii)", r"Cone", ["(M1)", "(A1)"], r"Slant height $\mathrm{VP}=\sqrt{7^2+10^2+9^2}=\sqrt{230}$, so the curved surface is $\pi\sqrt{14}\sqrt{230}=2\pi\sqrt{805}$."),
  step("(c)(ii)", r"Total", ["A1"], r"$28\pi+2\pi\sqrt{805}=266.234\ldots\approx266\text{ cm}^2$"),
  step("(d)", r"Scalar product", ["(M1)", "(A1)"], r"$\overrightarrow{\mathrm{VP}}=(-7,-10,9)$, $\overrightarrow{\mathrm{VP'}}=(-13,-5,6)$, both of length $\sqrt{230}$: $\cos\theta=\dfrac{91+50+54}{230}=\dfrac{195}{230}$."),
  step("(d)", r"Angle", ["A1"], r"$\theta=32.0239\ldots^\circ\approx32.0^\circ$"),
  step("(e)", r"Normal vector", ["(M1)", "(A1)"], r"$\overrightarrow{\mathrm{VP}}\times\overrightarrow{\mathrm{VP'}}=\begin{pmatrix}-15\\-75\\-95\end{pmatrix}=-5\begin{pmatrix}3\\15\\19\end{pmatrix}$"),
  step("(e)", r"Substitute a point", ["(M1)", "A1"], r"$3(-3)+15(6)+19(4)=157$, so the plane is $3x+15y+19z=157$."),
 ],
 final=r"(a) $\boldsymbol r=(4,16,-5)+\lambda(1,2,-1)$; (b) $(-2,4,1)$; (c)(ii) $266\text{ cm}^2$; (d) $32.0^\circ$; (e) $3x+15y+19z=157$", ms_notes=r"The circular face is internal, so it is not part of the surface area.")

Q12 = problem(**B, qnum=12, marks=21, subtopic="SL 5.6", difficulty="Hard", pdf_page=16, secondary=["AHL 5.13", "SL 2.8", "SL 2.2"],
 statement=r"The function $f$ is defined as $f(x)=\dfrac{x^2+ax+b}{x+1}$, where $x\ne-1$ and $a,b\in\mathbb Z$." "\n\n"
 r"First consider the case where $\displaystyle\lim_{x\to-1}f(x)$ is finite." "\n\n"
 r"Now consider the case where the graph of $f$ has a vertical asymptote, an oblique asymptote with equation $y=x-4$, and at least one point of zero gradient.",
 parts=[P("(a)(i)", 2, r"Show that $b=a-1$."),
        P("(a)(ii)", 2, r"Find $\displaystyle\lim_{x\to-1}f(x)$ in terms of $a$."),
        P("(b)", 1, r"Write down the equation of the vertical asymptote."),
        P("(c)", 3, r"Show that $a=-3$."),
        P("(d)", 6, r"Show that $b\ge-3$."),
        P("(e)(i)", 5, r"In the case where $a=-3$ and $b=1$, sketch the graph of $y=f(|x|)$, showing any asymptotes with their equations, the value of the intercept with the $y$-axis, and the coordinates of any local maximum or minimum points."),
        P("(e)(ii)", 2, r"In the case where $a=-3$ and $b=1$, solve $f(|x|)<f(x)$.")],
 steps=[
  step("(a)(i)", r"Numerator must vanish", ["M1", "A1"], r"The denominator tends to $0$, so for a finite limit the numerator must also be $0$ at $x=-1$: $1-a+b=0\Rightarrow b=a-1$."),
  step("(a)(ii)", r"Factorise or use l'Hôpital", ["(M1)", "A1"], r"$\dfrac{x^2+ax+a-1}{x+1}=x+a-1$ for $x\ne-1$, so the limit is $-1+a-1=a-2$."),
  step("(b)", r"Vertical asymptote", ["A1"], r"$x=-1$"),
  step("(c)", r"Division", ["M1", "A1", "A1"], r"$\dfrac{x^2+ax+b}{x+1}=x+(a-1)+\dfrac{b-a+1}{x+1}$, so the oblique asymptote is $y=x+a-1$. Then $a-1=-4\Rightarrow a=-3$."),
  step("(d)", r"Derivative", ["M1", "A1"], r"With $a=-3$: $f'(x)=\dfrac{(x+1)(2x-3)-(x^2-3x+b)}{(x+1)^2}=\dfrac{x^2+2x-(b+3)}{(x+1)^2}$"),
  step("(d)", r"Real stationary points", ["M1", "A1"], r"We need $x^2+2x-(b+3)=0$ to have real solutions: $4+4(b+3)\ge0\Rightarrow b\ge-4$."),
  step("(d)", r"Exclude $b=-4$", ["R1", "A1"], r"If $b=-4$, then $b=a-1$, the limit at $x=-1$ is finite and there is no vertical asymptote (the graph is the line $y=x-4$ with a gap). Since $b\in\mathbb Z$, $b\ge-3$."),
  step("(e)(i)", r"Features of $y=f(|x|)$", ["A1", "A1", "A1", "A1", "A1"], r"$f(x)=\dfrac{x^2-3x+1}{x+1}$. The graph of $f(|x|)$ is symmetric about the $y$-axis, with a cusp at $(0,\,1)$ and minimum points at $(\pm1.24,\,-0.528)$ (at $x=\pm(\sqrt5-1)$). It has no vertical asymptote, because $|x|+1>0$, and oblique asymptotes $y=x-4$ (for $x>0$) and $y=-x-4$ (for $x<0$)."),
  step("(e)(ii)", r"Compare for $x<0$", ["A1", "A1"], r"For $x\ge0$ the two functions are equal. For $x<0$, $f(x)>f(-x)$ only between the vertical asymptote and the origin: $-1<x<0$."),
 ],
 final=r"(a)(i) shown; (a)(ii) $a-2$; (b) $x=-1$; (c), (d) shown; (e)(i) cusp $(0,1)$, minima $(\pm1.24,-0.528)$, asymptotes $y=\pm x-4$; (e)(ii) $-1<x<0$", ms_notes=r"In (d), $b=-4$ must be excluded explicitly.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
