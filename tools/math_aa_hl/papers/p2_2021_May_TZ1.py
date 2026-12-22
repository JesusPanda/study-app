from common import *
A = dict(year=2021, session="May", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2021, session="May", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2021-May-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=7, subtopic="SL 4.4", difficulty="Easy", pdf_page=3, diagrams=[D + "3.png"],
 statement=r"The following table shows the data collected from an experiment." "\n\n" "| $x$ | $3.3$ | $6.9$ | $11.9$ | $13.4$ | $17.8$ | $19.6$ | $21.8$ | $25.3$ |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n| $y$ | $6.3$ | $8.1$ | $8.4$ | $11.6$ | $10.3$ | $12.9$ | $13.1$ | $17.3$ |" "\n\n" r"The data is also represented on the scatter diagram. The relationship between $x$ and $y$ can be modelled by the regression line of $y$ on $x$ with equation $y=ax+b$, where $a,b\in\mathbb R$.",
 parts=[P("(a)", 2, r"Write down the value of $a$ and the value of $b$."),
        P("(b)", 2, r"Use this model to predict the value of $y$ when $x=18$."),
        P("(c)", 1, r"Write down the value of $\bar x$ and the value of $\bar y$."),
        P("(d)", 2, r"Draw the line of best fit on the scatter diagram.")],
 steps=[
  step("(a)", r"Linear regression", ["A1", "A1"], r"$a=0.433156\ldots\approx0.433$ and $b=4.50265\ldots\approx4.50$", gdc=r"Enter $x$ and $y$ in two lists and run linear regression $(ax+b)$."),
  step("(b)", r"Substitute $x=18$", ["(M1)", "A1"], r"$y=0.433156\ldots\times18+4.50265\ldots=12.2994\ldots\approx12.3$"),
  step("(c)", r"Means", ["A1"], r"$\bar x=15$ and $\bar y=11$"),
  step("(d)", r"Draw the line", ["A1", "A1"], r"Draw a straight line through the mean point $(15,\,11)$ that meets the $y$-axis at about $4.50$ (the line also passes through about $(25,\,15.3)$). Draw it across the whole data range $3.3\le x\le25.3$."),
 ],
 final=r"(a) $a=0.433,\ b=4.50$; (b) $12.3$; (c) $\bar x=15,\ \bar y=11$", ms_notes=r"The regression line of $y$ on $x$ always passes through $(\bar x,\bar y)$, which is the easiest point to plot.")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 4.9", difficulty="Easy", pdf_page=5, secondary=["SL 4.11"],
 statement=r"A company produces bags of sugar whose masses, in grams, can be modelled by a normal distribution with mean $1000$ and standard deviation $3.5$. A bag of sugar is rejected for sale if its mass is less than $995$ grams.",
 parts=[P("(a)", 2, r"Find the probability that a bag selected at random is rejected."),
        P("(b)", 1, r"Estimate the number of bags which will be rejected from a random sample of $100$ bags."),
        P("(c)", 3, r"Given that a bag is not rejected, find the probability that it has a mass greater than $1005$ grams.")],
 steps=[
  step("(a)", r"Normal probability", ["(M1)", "A1"], r"$X\sim\mathrm N(1000,\,3.5^2)$, so $\mathrm P(X<995)=0.0765637\ldots\approx0.0766$", gdc=r"Use normalcdf with lower bound $-10^{99}$, upper bound $995$, $\mu=1000$, $\sigma=3.5$."),
  step("(b)", r"Expected number", ["A1"], r"$0.0766\times100\approx8$ bags"),
  step("(c)", r"Conditional probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(X>1005\mid X\ge995)=\dfrac{\mathrm P(X>1005)}{\mathrm P(X\ge995)}=\dfrac{0.07656\ldots}{0.92343\ldots}=0.0829$"),
 ],
 final=r"(a) $0.0766$; (b) $8$; (c) $0.0829$", ms_notes=r"In (c), the event $X>1005$ is contained in $X\ge995$, so the intersection is just $\mathrm P(X>1005)$. By symmetry this equals the answer to (a).")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 3.7", difficulty="Easy", pdf_page=6, diagrams=[D + "6.png"],
 statement=r"A Ferris wheel with diameter $110$ metres rotates at a constant speed. The lowest point on the wheel is $10$ metres above the ground. $\mathrm P$ is a point on the wheel. The wheel starts moving with $\mathrm P$ at the lowest point and completes one revolution in $20$ minutes." "\n\n" r"The height, $h$ metres, of $\mathrm P$ above the ground after $t$ minutes is given by $h(t)=a\cos(bt)+c$, where $a,b,c\in\mathbb R$." "\n\n" r"Find the values of $a$, $b$ and $c$.",
 parts=[P("", 5, r"Find the values of $a$, $b$ and $c$.")],
 steps=[
  step("", r"Amplitude and sign", ["(M1)", "A1"], r"The amplitude is $\dfrac{110}{2}=55$. $\mathrm P$ starts at the lowest point, so $h$ starts at a minimum and $a=-55$."),
  step("", r"Principal axis", ["A1"], r"The centre of the wheel is $10+55=65$ m above the ground, so $c=65$."),
  step("", r"Period", ["(M1)", "A1"], r"$\dfrac{2\pi}{b}=20$, so $b=\dfrac{\pi}{10}\ (0.314)$."),
 ],
 final=r"$a=-55,\ b=\dfrac{\pi}{10},\ c=65$", ms_notes=r"$a=55$ is wrong, because $h(0)$ must be the minimum height $10$.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 5.9", difficulty="Easy", pdf_page=7, diagrams=[D + "7.png"],
 statement=r"A particle moves in a straight line. The velocity, $v\text{ m s}^{-1}$, of the particle at time $t$ seconds is given by $v(t)=t\sin t-3$, for $0\le t\le10$. The diagram shows the graph of $v$.",
 parts=[P("(a)", 2, r"Find the smallest value of $t$ for which the particle is at rest."),
        P("(b)", 2, r"Find the total distance travelled by the particle."),
        P("(c)", 2, r"Find the acceleration of the particle when $t=7$.")],
 steps=[
  step("(a)", r"Solve $v=0$", ["(M1)", "A1"], r"The first zero of $t\sin t-3$ is $t=6.74416\ldots\approx6.74$ s", gdc=r"Graph $v$ and use the zero function near $t=7$."),
  step("(b)", r"Integrate the speed", ["(M1)", "A1"], r"$\displaystyle\int_0^{10}|t\sin t-3|\,\mathrm dt=37.0968\ldots\approx37.1$ m", gdc=r"Integrate $|v|$ directly, or split at the zeros $6.744$ and $9.088$."),
  step("(c)", r"Differentiate", ["(M1)", "A1"], r"$a=v'(7)=\sin7+7\cos7=5.93430\ldots\approx5.93\text{ m s}^{-2}$"),
 ],
 final=r"(a) $6.74$ s; (b) $37.1$ m; (c) $5.93\text{ m s}^{-2}$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 1.9", difficulty="Medium", pdf_page=8,
 statement=r"Consider the expansion of $(3+x^2)^{n+1}$, where $n\in\mathbb Z^+$." "\n\n" r"Given that the coefficient of $x^4$ is $20\,412$, find the value of $n$.",
 parts=[P("", 5, r"Find the value of $n$.")],
 steps=[
  step("", r"Identify the term", ["(M1)", "(A1)"], r"The term in $x^4=(x^2)^2$ is $\binom{n+1}{2}3^{\,n-1}(x^2)^2$."),
  step("", r"Set up the equation", ["(M1)", "(A1)"], r"$\binom{n+1}{2}3^{\,n-1}=20\,412$, that is $\dfrac{n(n+1)}{2}\cdot3^{\,n-1}=20\,412$"),
  step("", r"Solve", ["A1"], r"$n=7$ (check: $28\times3^6=28\times729=20\,412$)", gdc=r"Graph $y=\frac{x(x+1)}{2}3^{x-1}-20412$ and find its zero, or use a table of values."),
 ],
 final=r"$n=7$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="AHL 3.18", difficulty="Medium", pdf_page=9, secondary=["AHL 3.16", "AHL 3.17", "AHL 1.16"],
 statement=r"Consider the planes $\Pi_1$ and $\Pi_2$ with the following equations." "\n\n" r"$\Pi_1:\ 3x+2y+z=6$" "\n\n" r"$\Pi_2:\ x-2y+z=4$",
 parts=[P("(a)", 3, r"Find a Cartesian equation of the plane $\Pi_3$ which is perpendicular to $\Pi_1$ and $\Pi_2$ and passes through the origin $(0,0,0)$."),
        P("(b)", 2, r"Find the coordinates of the point where $\Pi_1$, $\Pi_2$ and $\Pi_3$ intersect.")],
 steps=[
  step("(a)", r"Normal to $\Pi_3$", ["(M1)", "A1"], r"$\Pi_3$ is perpendicular to both planes, so its normal is perpendicular to both of their normals: $\begin{pmatrix}3\\2\\1\end{pmatrix}\times\begin{pmatrix}1\\-2\\1\end{pmatrix}=\begin{pmatrix}4\\-2\\-8\end{pmatrix}$, or equivalently $\begin{pmatrix}2\\-1\\-4\end{pmatrix}$."),
  step("(a)", r"Equation", ["A1"], r"$\Pi_3$ passes through the origin, so $2x-y-4z=0$."),
  step("(b)", r"Solve the system", ["(M1)", "A1"], r"Solving $3x+2y+z=6$, $x-2y+z=4$ and $2x-y-4z=0$ gives $\left(\dfrac{41}{21},\,-\dfrac{10}{21},\,\dfrac{23}{21}\right)\approx(1.95,\,-0.476,\,1.10)$", gdc=r"Use the simultaneous equation solver for $3$ unknowns."),
 ],
 final=r"(a) $2x-y-4z=0$; (b) $\left(\frac{41}{21},-\frac{10}{21},\frac{23}{21}\right)$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 4.14", difficulty="Hard", pdf_page=10, secondary=["SL 5.10"],
 statement=r"A continuous random variable $X$ has the probability density function $f$ given by" "\n\n" r"$$f(x)=\begin{cases}\dfrac{x}{\sqrt{(x^2+k)^3}}, & 0\le x\le4\\[2mm] 0, & \text{otherwise}\end{cases}$$" "\n\n" r"where $k\in\mathbb R^+$.",
 parts=[P("(a)", 5, r"Show that $\sqrt{16+k}-\sqrt k=\sqrt k\sqrt{16+k}$."),
        P("(b)", 2, r"Find the value of $k$.")],
 steps=[
  step("(a)", r"Total probability is $1$", ["(M1)"], r"$\displaystyle\int_0^4\frac{x}{(x^2+k)^{3/2}}\,\mathrm dx=1$"),
  step("(a)", r"Substitute $u=x^2+k$", ["(A1)", "A1"], r"$\mathrm du=2x\,\mathrm dx$, so $\displaystyle\int\frac{x}{(x^2+k)^{3/2}}\mathrm dx=\frac12\int u^{-3/2}\mathrm du=-u^{-1/2}=-\frac{1}{\sqrt{x^2+k}}$"),
  step("(a)", r"Apply the limits", ["M1", "A1"], r"$\left[-\dfrac{1}{\sqrt{x^2+k}}\right]_0^4=\dfrac{1}{\sqrt k}-\dfrac{1}{\sqrt{16+k}}=1$. Multiplying through by $\sqrt k\sqrt{16+k}$ gives $\sqrt{16+k}-\sqrt k=\sqrt k\sqrt{16+k}$."),
  step("(b)", r"Solve", ["(M1)", "A1"], r"$k=0.645038\ldots\approx0.645$", gdc=r"Graph $y=\sqrt{16+x}-\sqrt x-\sqrt x\sqrt{16+x}$ and find its zero."),
 ],
 final=r"(b) $k=0.645$", ms_notes=r"When you change the variable to $u$, the limits change to $k$ and $16+k$. Alternatively, back-substitute and use the limits $0$ and $4$.")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 1.13", difficulty="Medium", pdf_page=11,
 statement=r"Consider the complex numbers $z=2\left(\cos\dfrac{\pi}{5}+\mathrm i\sin\dfrac{\pi}{5}\right)$ and $w=8\left(\cos\dfrac{2k\pi}{5}-\mathrm i\sin\dfrac{2k\pi}{5}\right)$, where $k\in\mathbb Z^+$.",
 parts=[P("(a)", 1, r"Find the modulus of $zw$."),
        P("(b)", 2, r"Find the argument of $zw$ in terms of $k$."),
        P("(c)", 4, r"Suppose that $zw\in\mathbb Z$. (i) Find the minimum value of $k$. (ii) For the value of $k$ found in part (i), find the value of $zw$.")],
 steps=[
  step("(a)", r"Multiply the moduli", ["A1"], r"$|zw|=2\times8=16$"),
  step("(b)", r"Add the arguments", ["(M1)", "A1"], r"$w=8\,\mathrm{cis}\left(-\frac{2k\pi}{5}\right)$, so $\arg(zw)=\dfrac{\pi}{5}-\dfrac{2k\pi}{5}=\dfrac{(1-2k)\pi}{5}$."),
  step("(c)", r"(i) Real condition", ["(M1)", "(M1)", "A1"], r"$zw\in\mathbb Z$ means $\arg(zw)$ is a multiple of $\pi$, so $1-2k$ is a multiple of $5$. The smallest positive $k$ is $k=3$, which gives $1-2k=-5$."),
  step("(c)", r"(ii) Value", ["A1"], r"$zw=16\left(\cos(-\pi)+\mathrm i\sin(-\pi)\right)=-16$"),
 ],
 final=r"(a) $16$; (b) $\frac{(1-2k)\pi}{5}$; (c) $k=3$, $zw=-16$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 5.14", difficulty="Hard", pdf_page=12, secondary=["AHL 3.9"], diagrams=[D + "12.png"],
 statement=r"Two boats $\mathrm A$ and $\mathrm B$ travel due north. Initially, boat $\mathrm B$ is positioned $50$ metres due east of boat $\mathrm A$." "\n\n" r"The distances travelled by boat $\mathrm A$ and boat $\mathrm B$, after $t$ seconds, are $x$ metres and $y$ metres respectively. The angle $\theta$ is the radian measure of the bearing of boat $\mathrm B$ from boat $\mathrm A$, as shown in the diagram.",
 parts=[P("(a)", 1, r"Show that $y=x+50\cot\theta$."),
        P("(b)", 6, r"At time $T$, the following conditions are true. Boat $\mathrm B$ has travelled $10$ metres further than boat $\mathrm A$. Boat $\mathrm B$ is travelling at double the speed of boat $\mathrm A$. The rate of change of the angle $\theta$ is $-0.1$ radians per second. Find the speed of boat $\mathrm A$ at time $T$.")],
 steps=[
  step("(a)", r"Right-angled triangle", ["A1"], r"The triangle has horizontal side $50$ and vertical side $y-x$, with $\theta$ measured from north. So $\cot\theta=\dfrac{y-x}{50}$, which gives $y=x+50\cot\theta$."),
  step("(b)", r"Differentiate with respect to $t$", ["(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dt}=\dfrac{\mathrm dx}{\mathrm dt}-50\,\mathrm{cosec}^2\theta\,\dfrac{\mathrm d\theta}{\mathrm dt}$"),
  step("(b)", r"Use $\dfrac{\mathrm dy}{\mathrm dt}=2\dfrac{\mathrm dx}{\mathrm dt}$", ["(M1)", "A1"], r"$2\dfrac{\mathrm dx}{\mathrm dt}=\dfrac{\mathrm dx}{\mathrm dt}-50\,\mathrm{cosec}^2\theta\,\dfrac{\mathrm d\theta}{\mathrm dt}$, so $\dfrac{\mathrm dx}{\mathrm dt}=-50\,\mathrm{cosec}^2\theta\,\dfrac{\mathrm d\theta}{\mathrm dt}$."),
  step("(b)", r"Find $\theta$ at time $T$", ["(A1)"], r"$y-x=10$, so $\cot\theta=\dfrac{10}{50}=\dfrac15$ and $\mathrm{cosec}^2\theta=1+\cot^2\theta=\dfrac{26}{25}$."),
  step("(b)", r"Evaluate", ["A1"], r"$\dfrac{\mathrm dx}{\mathrm dt}=-50\times\dfrac{26}{25}\times(-0.1)=5.2$, so the speed of boat $\mathrm A$ is $5.2\text{ m s}^{-1}$."),
 ],
 final=r"(b) $5.2\text{ m s}^{-1}$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 5.11", difficulty="Medium", pdf_page=13, secondary=["SL 5.4", "SL 2.5"], diagrams=[D + "13.png", D + "14.png"],
 statement=r"Consider the function $f$ defined by $f(x)=90\mathrm e^{-0.5x}$ for $x\in\mathbb R^+$. The graph of $f$ and the line $y=x$ intersect at the point $\mathrm P$." "\n\n" r"The line $L$ has a gradient of $-1$ and is a tangent to the graph of $f$ at the point $\mathrm Q$. The shaded region $A$ is enclosed by the graph of $f$ and the lines $y=x$ and $L$ (first diagram). The line $L$ is tangent to the graphs of both $f$ and the inverse function $f^{-1}$ (second diagram).",
 parts=[P("(a)", 2, r"Find the $x$-coordinate of $\mathrm P$."),
        P("(b)", 4, r"Find the exact coordinates of $\mathrm Q$."),
        P("(c)", 2, r"Show that the equation of $L$ is $y=-x+2\ln45+2$."),
        P("(d)", 5, r"(i) Find the $x$-coordinate of the point where $L$ intersects the line $y=x$. (ii) Hence, find the area of $A$."),
        P("(e)", 2, r"Find the shaded area enclosed by the graphs of $f$ and $f^{-1}$ and the line $L$.")],
 steps=[
  step("(a)", r"Intersection with $y=x$", ["(M1)", "A1"], r"Solving $90\mathrm e^{-0.5x}=x$ gives $x=5.56619\ldots\approx5.57$.", gdc=r"Graph both functions and use the intersect function."),
  step("(b)", r"Gradient equals $-1$", ["A1", "(M1)"], r"$f'(x)=-45\mathrm e^{-0.5x}$. Setting $-45\mathrm e^{-0.5x}=-1$ gives $\mathrm e^{-0.5x}=\dfrac{1}{45}$."),
  step("(b)", r"Coordinates", ["A1", "A1"], r"$x=2\ln45$ and $y=90\cdot\dfrac{1}{45}=2$, so $\mathrm Q(2\ln45,\,2)$."),
  step("(c)", r"Equation of the tangent", ["(M1)", "A1"], r"$y-2=-(x-2\ln45)$, so $y=-x+2\ln45+2$."),
  step("(d)", r"(i) $L$ meets $y=x$", ["A1"], r"$x=-x+2\ln45+2$, so $x=\ln45+1\ (=4.81)$."),
  step("(d)", r"(ii) Split the area at $\mathrm P$", ["(M1)", "A1", "A1"], r"$A=\displaystyle\int_{4.806\ldots}^{5.566\ldots}\big(x-(-x+2\ln45+2)\big)\mathrm dx+\int_{5.566\ldots}^{7.613\ldots}\big(90\mathrm e^{-0.5x}-(-x+2\ln45+2)\big)\mathrm dx$"),
  step("(d)", r"Evaluate", ["A1"], r"$A=1.51965\ldots\approx1.52$", gdc=r"Store $\mathrm P$, $\ln45+1$ and $2\ln45$ in memory and evaluate both integrals without rounding."),
  step("(e)", r"Symmetry in $y=x$", ["(M1)", "A1"], r"The graphs of $f$ and $f^{-1}$ are reflections of each other in $y=x$, and $L$ (gradient $-1$) is symmetric about $y=x$. So the total area is $2\times1.51965\ldots=3.04$."),
 ],
 final=r"(a) $5.57$; (b) $(2\ln45,\,2)$; (d)(i) $\ln45+1$, (ii) $1.52$; (e) $3.04$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="SL 2.8", difficulty="Hard", pdf_page=14, secondary=["SL 5.6", "SL 5.7", "SL 2.10"],
 statement=r"The function $f$ is defined by $f(x)=\dfrac{3x+2}{4x^2-1}$, for $x\in\mathbb R$, $x\ne p$, $x\ne q$." "\n\n" r"The graph of $y=f(x)$ has exactly one point of inflexion." "\n\n" r"The function $g$ is defined by $g(x)=\dfrac{4x^2-1}{3x+2}$, for $x\in\mathbb R$, $x\ne-\dfrac23$.",
 parts=[P("(a)", 2, r"Find the value of $p$ and the value of $q$."),
        P("(b)", 3, r"Find an expression for $f'(x)$."),
        P("(c)", 2, r"Find the $x$-coordinate of the point of inflexion."),
        P("(d)", 5, r"Sketch the graph of $y=f(x)$ for $-3\le x\le3$, showing the values of any axes intercepts, the coordinates of any local maxima and local minima, and giving the equations of any asymptotes."),
        P("(e)", 4, r"Find the equations of all the asymptotes on the graph of $y=g(x)$."),
        P("(f)", 4, r"By considering the graph of $y=g(x)-f(x)$, or otherwise, solve $f(x)<g(x)$ for $x\in\mathbb R$.")],
 steps=[
  step("(a)", r"Zeros of the denominator", ["(M1)", "A1"], r"$4x^2-1=(2x-1)(2x+1)=0$, so $p=\dfrac12$ and $q=-\dfrac12$ (or the other way round)."),
  step("(b)", r"Quotient rule", ["(M1)", "A1", "A1"], r"$f'(x)=\dfrac{3(4x^2-1)-8x(3x+2)}{(4x^2-1)^2}=\dfrac{-12x^2-16x-3}{(4x^2-1)^2}$"),
  step("(c)", r"Inflexion", ["(M1)", "A1"], r"Find the local minimum of the graph of $y=f'(x)$, or solve $f''(x)=0$: $x=-1.60$.", gdc=r"Graph $f'$ and find its local minimum on the branch $x<-\frac12$."),
  step("(d)", r"Key features", ["A1", "A1", "A1", "A1", "A1"], r"Vertical asymptotes $x=\pm\frac12$ and horizontal asymptote $y=0$. Intercepts at $\left(-\frac23,0\right)$ and $(0,-2)$. Local minimum at $(-1.11,\,-0.339)$ on the left branch; local maximum at $(-0.226,\,-1.66)$ on the middle branch. The left branch rises to $+\infty$ as $x\to-\frac12^-$. The middle branch tends to $-\infty$ at both ends. The right branch comes down from $+\infty$ as $x\to\frac12^+$ and approaches $0$ from above."),
  step("(e)", r"Vertical asymptote", ["A1"], r"$x=-\dfrac23$"),
  step("(e)", r"Oblique asymptote by division", ["(A1)", "M1", "A1"], r"$\dfrac{4x^2-1}{3x+2}=\dfrac43x-\dfrac89-\dfrac{7/9}{3x+2}$, so the oblique asymptote is $y=\dfrac43x-\dfrac89$."),
  step("(f)", r"Critical values", ["(M1)"], r"$g(x)-f(x)=0$ at $x=-0.568729\ldots$ and $x=1.31872\ldots$. The function is undefined at $x=-\frac23$ and $x=\pm\frac12$.", gdc=r"Graph $y=g(x)-f(x)$ and read off where it is positive."),
  step("(f)", r"Solution set", ["A1", "A1", "A1"], r"$-\dfrac23<x<-0.569$ or $-0.5<x<0.5$ or $x>1.32$"),
 ],
 final=r"(a) $p=\frac12,\ q=-\frac12$; (b) $\frac{-12x^2-16x-3}{(4x^2-1)^2}$; (c) $-1.60$; (e) $x=-\frac23,\ y=\frac43x-\frac89$; (f) $-\frac23<x<-0.569,\ -0.5<x<0.5,\ x>1.32$", ms_notes=r"In (f), an inequality can change sign at an asymptote as well as at a root. Check each interval.")

Q12 = problem(**B, qnum=12, marks=20, subtopic="AHL 5.17", difficulty="Hard", pdf_page=15, secondary=["AHL 1.11", "SL 5.8"],
 statement=r"The function $f$ has a derivative given by $f'(x)=\dfrac{1}{x(k-x)}$, $x\in\mathbb R$, $x\ne0$, $x\ne k$, where $k$ is a positive constant." "\n\n" r"Consider $P$, the population of a colony of ants, which has an initial value of $1200$. The rate of change of the population can be modelled by the differential equation $\dfrac{\mathrm dP}{\mathrm dt}=\dfrac{P(k-P)}{5k}$, where $t$ is the time measured in days, $t\ge0$, and $k$ is the upper bound for the population." "\n\n" r"At $t=10$ the population of the colony has doubled in size from its initial value.",
 parts=[P("(a)", 3, r"The expression for $f'(x)$ can be written in the form $\dfrac ax+\dfrac{b}{k-x}$, where $a,b\in\mathbb R$. Find $a$ and $b$ in terms of $k$."),
        P("(b)", 3, r"Hence, find an expression for $f(x)$."),
        P("(c)", 8, r"By solving the differential equation, show that $P=\dfrac{1200k}{(k-1200)\mathrm e^{-t/5}+1200}$."),
        P("(d)", 3, r"Find the value of $k$, giving your answer correct to four significant figures."),
        P("(e)", 3, r"Find the value of $t$ when the rate of change of the population is at its maximum.")],
 steps=[
  step("(a)", r"Partial fractions", ["(A1)", "(M1)", "A1"], r"$1\equiv a(k-x)+bx$. Putting $x=0$ gives $a=\dfrac1k$, and putting $x=k$ gives $b=\dfrac1k$."),
  step("(b)", r"Integrate", ["(M1)", "A1", "A1"], r"$f(x)=\dfrac1k\displaystyle\int\left(\frac1x+\frac{1}{k-x}\right)\mathrm dx=\dfrac1k\left(\ln|x|-\ln|k-x|\right)+c=\dfrac1k\ln\left|\dfrac{x}{k-x}\right|+c$"),
  step("(c)", r"Separate variables", ["M1", "A1"], r"$\displaystyle5k\int\frac{1}{P(k-P)}\mathrm dP=\int1\,\mathrm dt$. Using (b), $5\big(\ln P-\ln(k-P)\big)=t+c$."),
  step("(c)", r"Use $P(0)=1200$", ["M1", "A1"], r"$c=5\ln\dfrac{1200}{k-1200}$"),
  step("(c)", r"Combine the logarithms", ["A1", "A1"], r"$5\ln\dfrac{P(k-1200)}{1200(k-P)}=t$, so $\dfrac{P(k-1200)}{1200(k-P)}=\mathrm e^{t/5}$."),
  step("(c)", r"Isolate $P$", ["M1", "A1"], r"$P(k-1200)=1200k\mathrm e^{t/5}-1200P\mathrm e^{t/5}$, so $P\left(k-1200+1200\mathrm e^{t/5}\right)=1200k\mathrm e^{t/5}$. Dividing through by $\mathrm e^{t/5}$ gives $P=\dfrac{1200k}{(k-1200)\mathrm e^{-t/5}+1200}$."),
  step("(d)", r"Use $P(10)=2400$", ["(M1)", "(A1)", "A1"], r"$2400=\dfrac{1200k}{(k-1200)\mathrm e^{-2}+1200}$, which gives $k=2845.34\ldots\approx2845$.", gdc=r"Use the solver, or rearrange to the linear equation $2(k-1200)\mathrm e^{-2}+2400=k$."),
  step("(e)", r"Maximum rate", ["(M1)", "A1", "A1"], r"$\dfrac{\mathrm dP}{\mathrm dt}=\dfrac{P(k-P)}{5k}$ is a quadratic in $P$ with its maximum at $P=\dfrac k2=1422.67\ldots$. Solving $\dfrac{1200k}{(k-1200)\mathrm e^{-t/5}+1200}=\dfrac k2$ gives $\mathrm e^{t/5}=\dfrac{k-1200}{1200}$, so $t=5\ln\dfrac{k-1200}{1200}=1.58$ days."),
 ],
 final=r"(a) $a=b=\frac1k$; (b) $\frac1k\ln\left|\frac{x}{k-x}\right|+c$; (d) $k=2845$; (e) $t=1.58$ days", ms_notes=r"This is the logistic model. The growth rate is greatest when the population is half its upper bound.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
