from common import *
A = dict(year=2024, session="May", paper="P2", tz="TZ2", section="A", calculator=True)
B = dict(year=2024, session="May", paper="P2", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2024-May-P2-TZ2_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 5.11", difficulty="Easy", pdf_page=3, secondary=["SL 2.4"],
 statement=r"The functions $f$ and $g$ are both defined for $-1\le x\le 0$ by" "\n\n" r"$$f(x)=1-x^2,\qquad g(x)=\mathrm e^{2x}.$$" "\n\n" r"The graphs of $f$ and $g$ intersect at $x=a$ and $x=b$, where $a<b$.",
 parts=[P("(a)", 3, r"Find the value of $a$ and the value of $b$."),
        P("(b)", 3, r"Find the area of the region enclosed by the graphs of $f$ and $g$.")],
 steps=[
  step("(a)", r"Intersections", ["(M1)", "A1", "A1"], r"Solving $1-x^2=\mathrm e^{2x}$ on $[-1,0]$ gives $a=-0.916562\ldots\approx-0.917$ and $b=0$.", gdc=r"Graph both functions and use the intersect tool."),
  step("(b)", r"Area integral", ["(M1)", "(A1)", "A1"], r"On $[a,0]$ the parabola lies above the exponential, so $A=\displaystyle\int_{-0.916562\ldots}^{0}\left(1-x^2-\mathrm e^{2x}\right)\mathrm dx=0.239855\ldots\approx0.240$."),
 ],
 final=r"(a) $a=-0.917$, $b=0$; (b) $0.240$", ms_notes=r"Keep the unrounded value of $a$ as the lower limit.")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 4.4", difficulty="Easy", pdf_page=4, secondary=["SL 4.3"],
 statement=r"Consider the following bivariate data set where $p,q\in\mathbb Z^+$." "\n\n"
 r"| $x$ | $5$ | $6$ | $6$ | $8$ | $10$ |" "\n" r"|---|---|---|---|---|---|" "\n" r"| $y$ | $9$ | $13$ | $p$ | $q$ | $21$ |" "\n\n"
 r"The regression line of $y$ on $x$ has equation $y=2.1875x+0.6875$." "\n\n" r"The regression line passes through the mean point $(\bar x,\bar y)$.",
 parts=[P("(a)", 1, r"Given that $\bar x=7$, verify that $\bar y=16$."),
        P("(b)", 4, r"Given that $q-p=3$, find the value of $p$ and the value of $q$.")],
 steps=[
  step("(a)", r"Substitute the mean point", ["A1"], r"$\bar y=2.1875(7)+0.6875=16$."),
  step("(b)", r"Use the mean of $y$", ["(M1)", "(A1)"], r"$\dfrac{9+13+p+q+21}{5}=16\Rightarrow p+q=37$."),
  step("(b)", r"Solve simultaneously", ["(M1)", "A1"], r"With $q=p+3$: $2p+3=37$, so $p=17$ and $q=20$."),
 ],
 final=r"(a) $\bar y=16$ (shown); (b) $p=17$, $q=20$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 1.7", difficulty="Easy", pdf_page=5, secondary=["SL 2.10"],
 statement=r"The loudness of a sound, $L$, measured in decibels, is related to its intensity, $I$ units, by $L=10\log_{10}\!\left(I\times10^{12}\right)$." "\n\n"
 r"Consider two sounds, $\mathrm S_1$ and $\mathrm S_2$." "\n\n" r"$\mathrm S_1$ has an intensity of $10^{-6}$ units and a loudness of $60$ decibels." "\n\n" r"$\mathrm S_2$ has an intensity that is twice that of $\mathrm S_1$." "\n\n"
 r"The maximum loudness of thunder in a thunderstorm was measured to be $115$ decibels.",
 parts=[P("(a)", 1, r"State the intensity of $\mathrm S_2$."),
        P("(b)", 2, r"Determine the loudness of $\mathrm S_2$."),
        P("(c)", 3, r"Find the corresponding intensity, $I$, of the thunder.")],
 steps=[
  step("(a)", r"Double the intensity", ["A1"], r"$I=2\times10^{-6}$ units."),
  step("(b)", r"Substitute", ["(M1)", "A1"], r"$L=10\log_{10}\!\left(2\times10^{-6}\times10^{12}\right)=10\log_{10}(2\times10^{6})=63.0102\ldots\approx63.0$ dB."),
  step("(c)", r"Solve for $I$", ["(A1)", "(M1)", "A1"], r"$115=10\log_{10}(I\times10^{12})\Rightarrow I\times10^{12}=10^{11.5}\Rightarrow I=10^{-0.5}=0.316$ units."),
 ],
 final=r"(a) $2\times10^{-6}$; (b) $63.0$ dB; (c) $0.316$ units", ms_notes=r"Doubling the intensity adds $10\log_{10}2\approx3.01$ dB.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 5.9", difficulty="Medium", pdf_page=6, secondary=["SL 5.8"],
 statement=r"A particle moves in a straight line such that its velocity, $v\text{ m s}^{-1}$, at time $t$ seconds is given by $v(t)=1+\mathrm e^{-t}-\mathrm e^{-\sin2t}$ for $0\le t\le2$.",
 parts=[P("(a)", 1, r"Find the velocity of the particle at $t=2$."),
        P("(b)", 2, r"Find the maximum velocity of the particle."),
        P("(c)", 3, r"Find the acceleration of the particle at the instant it changes direction.")],
 steps=[
  step("(a)", r"Evaluate", ["A1"], r"$v(2)=-0.996114\ldots\approx-0.996\text{ m s}^{-1}$"),
  step("(b)", r"Maximum of $v$", ["(M1)", "A1"], r"$v'(t)=0$ at $t=0.405833\ldots$, giving $v_{\max}=1.18230\ldots\approx1.18\text{ m s}^{-1}$.", gdc=r"Graph $v$ on $[0,2]$ and use the maximum tool."),
  step("(c)", r"Direction change at $v=0$", ["(M1)", "(M1)", "A1"], r"$v(t)=0$ (with a sign change) at $t=1.65840\ldots$; $a=v'(1.65840\ldots)=-2.53487\ldots\approx-2.53\text{ m s}^{-2}$.", gdc=r"Use the numerical derivative at the zero of $v$."),
 ],
 final=r"(a) $-0.996\text{ m s}^{-1}$; (b) $1.18\text{ m s}^{-1}$; (c) $-2.53\text{ m s}^{-2}$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 4.8", difficulty="Easy", pdf_page=7, secondary=["SL 1.5"],
 statement=r"Consider a random variable $X$ such that $X\sim\mathrm B(n,0.25)$.",
 parts=[P("", 5, r"Determine the least value of $n$ such that $\mathrm P(X\ge1)>0.99$.")],
 steps=[
  step("", r"Use the complement", ["(A1)"], r"$1-\mathrm P(X=0)>0.99\iff 0.75^n<0.01$."),
  step("", r"Solve", ["(M1)", "(A2)"], r"$n>\dfrac{\ln0.01}{\ln0.75}=16.0078\ldots$"),
  step("", r"Least integer", ["A1"], r"The least value is $n=17$ (check: $0.75^{16}=0.0100$, $0.75^{17}=0.0075$)."),
 ],
 final=r"$n=17$", ms_notes=r"A table of values of $1-0.75^n$ is also acceptable.")

Q6 = problem(**A, qnum=6, marks=6, subtopic="AHL 5.14", difficulty="Medium", pdf_page=8, secondary=["SL 3.1"],
 statement=r"The volume of a spherical bubble increases at a constant rate of $5\text{ cm}^3\text{ s}^{-1}$." "\n\n" r"The initial volume of the bubble can be assumed to be zero.",
 parts=[P("", 6, r"Find the rate, in $\text{cm s}^{-1}$, at which the radius of the bubble is increasing when the volume of the bubble is $20\text{ cm}^3$.")],
 steps=[
  step("", r"Radius at $V=20$", ["(M1)", "A1"], r"$\tfrac43\pi r^3=20\Rightarrow r=\left(\dfrac{15}{\pi}\right)^{1/3}=1.68389\ldots$"),
  step("", r"Chain rule", ["(M1)", "A1"], r"$\dfrac{\mathrm dV}{\mathrm dt}=4\pi r^2\dfrac{\mathrm dr}{\mathrm dt}$"),
  step("", r"Substitute", ["(M1)", "A1"], r"$\dfrac{\mathrm dr}{\mathrm dt}=\dfrac{5}{4\pi(1.68389\ldots)^2}=0.140324\ldots\approx0.140\text{ cm s}^{-1}$"),
 ],
 final=r"$0.140\text{ cm s}^{-1}$", ms_notes=r"The fact that the initial volume is zero is not needed for this rate.")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 5.16", difficulty="Medium", pdf_page=9, secondary=["SL 1.5"],
 statement=r"The curve $y=4\ln(x-2)$ for $0\le y\le4$ is rotated $360^\circ$ about the $y$-axis to form a solid of revolution.",
 parts=[P("", 5, r"Find the volume of the solid formed.")],
 steps=[
  step("", r"Express $x$ in terms of $y$", ["(M1)", "(A1)"], r"$x=\mathrm e^{y/4}+2$, so $x^2=\mathrm e^{y/2}+4\mathrm e^{y/4}+4$."),
  step("", r"Volume integral", ["M1", "A1"], r"$V=\pi\displaystyle\int_0^4\left(\mathrm e^{y/4}+2\right)^2\mathrm dy$"),
  step("", r"Evaluate", ["A1"], r"$V=176.779\ldots\approx177$ cubic units (exactly $2\pi(\mathrm e^2+8\mathrm e-1)$)."),
 ],
 final=r"$177$ cubic units", ms_notes=r"Rotation about the $y$-axis needs $\pi\int x^2\,\mathrm dy$.")

Q8 = problem(**A, qnum=8, marks=10, subtopic="AHL 1.13", difficulty="Hard", pdf_page=10, secondary=["SL 3.6"],
 statement=r"Let $z=1+\cos2\theta+\mathrm i\sin2\theta$, where $-\dfrac{\pi}{2}<\theta<\dfrac{\pi}{2}$.",
 parts=[P("(a)(i)", 3, r"Show that $\arg z=\theta$."),
        P("(a)(ii)", 4, r"Show that $|z|=2\cos\theta$."),
        P("(b)", 3, r"Hence or otherwise, find the value of $\theta$ such that $\arg(z^2)=|z^3|$.")],
 steps=[
  step("(a)(i)", r"Double-angle identities", ["M1", "M1"], r"$\tan(\arg z)=\dfrac{\sin2\theta}{1+\cos2\theta}=\dfrac{2\sin\theta\cos\theta}{2\cos^2\theta}=\tan\theta$."),
  step("(a)(i)", r"Range", ["A1"], r"Since $\cos\theta>0$ for $-\frac\pi2<\theta<\frac\pi2$, $\operatorname{Re}z>0$, so $\arg z=\arctan(\tan\theta)=\theta$."),
  step("(a)(ii)", r"Modulus", ["M1", "A1"], r"$|z|^2=(1+\cos2\theta)^2+\sin^22\theta=2+2\cos2\theta$."),
  step("(a)(ii)", r"Simplify", ["M1", "A1"], r"$2+2\cos2\theta=4\cos^2\theta$, so $|z|=2|\cos\theta|=2\cos\theta$ because $\cos\theta>0$ on this interval."),
  step("(b)", r"Form the equation", ["(A1)"], r"$\arg(z^2)=2\theta$ and $|z^3|=8\cos^3\theta$, so $2\theta=8\cos^3\theta$."),
  step("(b)", r"Solve", ["(M1)", "A1"], r"$\theta=0.913236\ldots\approx0.913$", gdc=r"Graph $y=2x-8\cos^3x$ and find its zero."),
 ],
 final=r"(a) shown; (b) $\theta=0.913$", ms_notes=r"In (a)(i), state why $\arctan(\tan\theta)=\theta$ (the given interval).")

Q9 = problem(**A, qnum=9, marks=8, subtopic="SL 5.6", difficulty="Hard", pdf_page=11, secondary=["SL 5.7", "SL 2.8"],
 statement=r"Consider the curve $y=\dfrac{x-4}{ax^2+bx+c}$, where $a$, $b$ and $c$ are non-zero constants." "\n\n" r"The curve has a local minimum point at $(2,\,1)$ and a vertical asymptote with equation $x=1$.",
 parts=[P("", 8, r"Find the values of $a$, $b$ and $c$.")],
 steps=[
  step("", r"Vertical asymptote", ["M1", "A1"], r"The denominator is zero at $x=1$: $a+b+c=0$."),
  step("", r"Point on the curve", ["A1"], r"$1=\dfrac{2-4}{4a+2b+c}\Rightarrow 4a+2b+c=-2$."),
  step("", r"Derivative", ["M1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{(ax^2+bx+c)-(x-4)(2ax+b)}{(ax^2+bx+c)^2}$"),
  step("", r"Stationary at $x=2$", ["M1", "A1"], r"$(4a+2b+c)+2(4a+b)=0\Rightarrow -2+8a+2b=0$, i.e. $12a+4b+c=0$."),
  step("", r"Solve the system", ["M1", "A1"], r"Solving $a+b+c=0$, $4a+2b+c=-2$, $12a+4b+c=0$ gives $a=3$, $b=-11$, $c=8$."),
 ],
 final=r"$a=3$, $b=-11$, $c=8$", ms_notes=r"Only the numerator of $\frac{\mathrm dy}{\mathrm dx}$ needs to be zero at $x=2$.")

Q10 = problem(**B, qnum=10, marks=15, subtopic="AHL 4.14", difficulty="Medium", pdf_page=12, secondary=["SL 5.5"],
 statement=r"A shop sells chocolates. The weight, in kilograms, of chocolates bought by a random customer can be modelled by a continuous random variable $X$ with probability density function $f$ defined by" "\n\n"
 r"$$f(x)=\begin{cases}\dfrac{6}{85}\left(4+3x-x^2\right), & 0.5\le x\le3\\[4pt] 0, & \text{otherwise.}\end{cases}$$" "\n\n"
 r"The shop sells chocolates to customers at $\$25$ per kilogram." "\n\n" r"However, if the weight of chocolate bought by a customer is at least $0.75$ kilograms, the shop sells chocolate at a discounted rate of $\$24$ per kilogram.",
 parts=[P("(a)", 2, r"Find the mode of $X$."),
        P("(b)", 2, r"Find $\mathrm P(1\le X\le2)$."),
        P("(c)", 3, r"Find the median of $X$."),
        P("(d)", 3, r"Find the probability that a randomly selected customer spends at most $\$48$."),
        P("(e)", 5, r"Find the expected amount spent per customer. Give your answer correct to the nearest cent.")],
 steps=[
  step("(a)", r"Maximum of $f$", ["(M1)", "A1"], r"$f'(x)=\frac{6}{85}(3-2x)=0\Rightarrow x=1.5$, so the mode is $1.5$ kg."),
  step("(b)", r"Integrate", ["(M1)", "A1"], r"$\displaystyle\int_1^2f(x)\,\mathrm dx=\frac{37}{85}=0.435$"),
  step("(c)", r"Median", ["(M1)", "A2"], r"$\displaystyle\int_{0.5}^{m}f(x)\,\mathrm dx=0.5\Rightarrow m=1.68701\ldots\approx1.69$ kg", gdc=r"Solve $\int_{0.5}^{m}f(x)\,\mathrm dx-0.5=0$ for $m$."),
  step("(d)", r"Translate the spending condition", ["(A1)"], r"Below $0.75$ kg the most spent is $25\times0.75=\$18.75$. At or above $0.75$ kg, $24x\le48\iff x\le2$. So the condition is $0.5\le x\le2$."),
  step("(d)", r"Evaluate", ["(M1)", "A1"], r"$\displaystyle\int_{0.5}^{2}f(x)\,\mathrm dx=0.635294\ldots\approx0.635$"),
  step("(e)", r"Expected-value integrals", ["(M1)", "(A1)", "(A1)"], r"$\displaystyle\int_{0.5}^{0.75}25x f(x)\,\mathrm dx=1.51482\ldots$ and $\displaystyle\int_{0.75}^{3}24x f(x)\,\mathrm dx=39.4428\ldots$"),
  step("(e)", r"Sum", ["(M1)", "A1"], r"Expected spend $=1.51482\ldots+39.4428\ldots=40.9576\ldots\approx\$40.96$"),
 ],
 final=r"(a) $1.5$ kg; (b) $0.435$; (c) $1.69$ kg; (d) $0.635$; (e) $\$40.96$", ms_notes=r"In (e), the price per kilogram depends on $x$, so split the integral at $x=0.75$.")

Q11 = problem(**B, qnum=11, marks=17, subtopic="SL 3.4", difficulty="Hard", pdf_page=13, secondary=["SL 3.2", "SL 2.10"], diagrams=[D + "13.png", D + "14.png"],
 statement=r"A rotating sprinkler is at a fixed point $\mathrm S$. It waters all points inside and on a circle of radius $20$ metres." "\n\n"
 r"Point $\mathrm S$ is $14$ metres from the edge of a path which runs in a north-south direction. The edge of the path intersects the circle at points $\mathrm A$ and $\mathrm B$, as shown in the first diagram." "\n\n"
 r"The sprinkler rotates at a constant rate of one revolution every $16$ seconds. Let $T$ seconds be the time that $[\mathrm{AB}]$ is watered in each revolution." "\n\n"
 r"Consider one clockwise revolution of the sprinkler. At $t=0$, the water crosses the edge of the path at $\mathrm A$. At time $t$ seconds, the water crosses the edge of the path at a movable point $\mathrm D$ which is a distance $d$ metres south of point $\mathrm A$." "\n\n"
 r"Let $\alpha=\hat{\mathrm A}\mathrm S\mathrm D$ and $\beta=\mathrm S\hat{\mathrm A}\mathrm B$, where $\alpha$, $\beta$ are measured in radians, as shown in the second diagram. It is known that $\beta=0.7754$ radians, correct to four significant figures." "\n\n"
 r"A turtle walks south along the edge of the path. At time $t$ seconds, the turtle's distance, $g$ metres south of $\mathrm A$, can be modelled by $g(t)=0.05t^2+1.1t+18$, where $t\ge0$." "\n\n"
 r"Let $w$ represent the distance between the turtle and point $\mathrm D$ at time $t$ seconds.",
 parts=[P("(a)", 3, r"Show that $\mathrm{AB}=28.57$, correct to four significant figures."),
        P("(b)", 1, r"Show that the sprinkler rotates through an angle of $\dfrac{\pi}{8}$ radians in one second."),
        P("(c)", 4, r"Find the value of $T$."),
        P("(d)", 1, r"Write down an expression for $\alpha$ in terms of $t$."),
        P("(e)", 3, r"By using the sine rule in $\triangle\mathrm{ASD}$, show that the distance, $d$, at time $t$, can be modelled by $d(t)=\dfrac{20\sin\left(\frac{\pi t}{8}\right)}{\sin\left(2.37-\frac{\pi t}{8}\right)}$."),
        P("(f)", 1, r"At $t=0$, state how far south the turtle is from $\mathrm A$."),
        P("(g)(i)", 1, r"Use the expressions for $g(t)$ and $d(t)$ to write down an expression for $w$ in terms of $t$."),
        P("(g)(ii)", 3, r"Hence find when and where on the path the water first reaches the turtle.")],
 steps=[
  step("(a)", r"Pythagoras with the midpoint $\mathrm M$", ["(M1)", "(A1)"], r"$\mathrm{AM}=\sqrt{20^2-14^2}=\sqrt{204}=14.2828\ldots$, and $\mathrm{AB}=2\mathrm{AM}$."),
  step("(a)", r"Length", ["A1"], r"$\mathrm{AB}=2\sqrt{204}=28.5657\ldots=28.57$ m"),
  step("(b)", r"Angular speed", ["A1"], r"$2\pi$ radians in $16$ seconds gives $\dfrac{2\pi}{16}=\dfrac{\pi}{8}$ radians per second."),
  step("(c)", r"Angle subtended by $[\mathrm{AB}]$", ["(M1)", "(A1)"], r"$\hat{\mathrm A}\mathrm S\mathrm B=2\cos^{-1}\!\left(\dfrac{14}{20}\right)=1.59079\ldots$"),
  step("(c)", r"Time", ["(M1)", "A1"], r"$T=\dfrac{1.59079\ldots}{\pi/8}=4.05093\ldots\approx4.05$ s"),
  step("(d)", r"Angle swept", ["A1"], r"$\alpha=\dfrac{\pi t}{8}$"),
  step("(e)", r"Sine rule", ["M1"], r"$\dfrac{d}{\sin\alpha}=\dfrac{20}{\sin\hat{\mathrm A}\mathrm D\mathrm S}$"),
  step("(e)", r"Third angle", ["M1", "A1"], r"$\hat{\mathrm A}\mathrm D\mathrm S=\pi-\beta-\alpha=2.366\ldots-\alpha\approx2.37-\alpha$, so $d=\dfrac{20\sin\left(\frac{\pi t}{8}\right)}{\sin\left(2.37-\frac{\pi t}{8}\right)}$."),
  step("(f)", r"Initial position", ["A1"], r"$g(0)=18$ m"),
  step("(g)(i)", r"Difference of positions", ["A1"], r"$w=0.05t^2+1.1t+18-\dfrac{20\sin\left(\frac{\pi t}{8}\right)}{\sin\left(2.37-\frac{\pi t}{8}\right)}$"),
  step("(g)(ii)", r"Solve $w=0$", ["(M1)", "A1"], r"The first solution is $t=3.34880\ldots\approx3.35$ s (this is less than $T$, so D is still on $[\mathrm{AB}]$).", gdc=r"Graph $w$ for $0\le t\le T$ and find its first zero."),
  step("(g)(ii)", r"Position", ["A1"], r"$g(3.34880\ldots)=22.2444\ldots\approx22.2$ m south of $\mathrm A$."),
 ],
 final=r"(a) shown; (b) shown; (c) $4.05$ s; (d) $\alpha=\frac{\pi t}{8}$; (e) shown; (f) $18$ m; (g)(i) $w=g(t)-d(t)$; (g)(ii) $t=3.35$ s, $22.2$ m south of A", ms_notes=r"In (g)(ii), the later root $t\approx12.8$ s is not valid, because the water only crosses the path for $0\le t\le T$.")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 5.18", difficulty="Hard", pdf_page=16, secondary=["AHL 5.17", "SL 3.6"],
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}-y\operatorname{cosec}2x=\sqrt{\tan x}$, where $0<x<\dfrac{\pi}{2}$ and $y=\dfrac{\pi}{4}$ at $x=\dfrac{\pi}{4}$.",
 parts=[P("(a)", 3, r"Use Euler's method with step length $\dfrac{\pi}{12}$ to find an approximate value of $y$ when $x=\dfrac{5\pi}{12}$. Give your answer correct to three significant figures."),
        P("(b)", 4, r"Show that $\dfrac{\mathrm d}{\mathrm dx}\left(\dfrac12\ln(\cot x)\right)=-\operatorname{cosec}2x$."),
        P("(c)", 4, r"Show that $\sqrt{\cot x}$ is an integrating factor for this differential equation."),
        P("(d)", 5, r"Hence, by solving the differential equation, show that $y=x\sqrt{\tan x}$."),
        P("(e)(i)", 1, r"Consider the curve $y=x\sqrt{\tan x}$ for $0<x<\dfrac{\pi}{2}$ and the Euler's method approximation calculated in part (a). Find the $y$-coordinate at $x=\dfrac{5\pi}{12}$. Give your answer correct to three significant figures."),
        P("(e)(ii)", 1, r"By considering the gradient of the curve, suggest a reason why Euler's method does not give a good approximation for the $y$-coordinate at $x=\dfrac{5\pi}{12}$."),
        P("(e)(iii)", 1, r"State why this approximation is less than the $y$-coordinate at $x=\dfrac{5\pi}{12}$."),
        P("(f)", 2, r"By considering $\dfrac{\mathrm dy}{\mathrm dx}-y\operatorname{cosec}2x=\sqrt{\tan x}$, deduce that the curve $y=x\sqrt{\tan x}$ has a positive gradient for $0<x<\dfrac{\pi}{2}$.")],
 steps=[
  step("(a)", r"Euler's method", ["M1"], r"$x_{n+1}=x_n+\frac{\pi}{12}$, $y_{n+1}=y_n+\frac{\pi}{12}\left(y_n\operatorname{cosec}2x_n+\sqrt{\tan x_n}\right)$."),
  step("(a)", r"Iterate twice", ["(A1)", "A1"], r"$y_1=\frac\pi4+\frac{\pi}{12}\left(\frac\pi4+1\right)=1.25281\ldots$, then $y_2=1.97608\ldots\approx1.98$.", gdc=r"Use a sequence or spreadsheet with the recursion above."),
  step("(b)", r"Chain rule", ["M1", "A1"], r"$\dfrac{\mathrm d}{\mathrm dx}\left(\tfrac12\ln\cot x\right)=\dfrac{-\operatorname{cosec}^2x}{2\cot x}$"),
  step("(b)", r"Simplify", ["A1", "A1"], r"$=-\dfrac{1}{\sin^2x}\cdot\dfrac{\sin x}{2\cos x}=-\dfrac{1}{2\sin x\cos x}=-\dfrac{1}{\sin2x}=-\operatorname{cosec}2x$"),
  step("(c)", r"Integrating factor formula", ["M1", "A1"], r"The equation is in the form $y'+P(x)y=Q(x)$ with $P(x)=-\operatorname{cosec}2x$, so the integrating factor is $\mathrm e^{\int-\operatorname{cosec}2x\,\mathrm dx}$."),
  step("(c)", r"Use part (b)", ["A1", "A1"], r"By (b), $\int-\operatorname{cosec}2x\,\mathrm dx=\tfrac12\ln\cot x$, so the factor is $\mathrm e^{\frac12\ln\cot x}=\sqrt{\cot x}$."),
  step("(d)", r"Multiply through", ["(M1)", "(A1)"], r"$\sqrt{\cot x}\,\dfrac{\mathrm dy}{\mathrm dx}-y\sqrt{\cot x}\operatorname{cosec}2x=\sqrt{\cot x}\sqrt{\tan x}=1$, i.e. $\dfrac{\mathrm d}{\mathrm dx}\left(y\sqrt{\cot x}\right)=1$."),
  step("(d)", r"Integrate", ["A1", "A1"], r"$y\sqrt{\cot x}=x+C$"),
  step("(d)", r"Initial condition", ["M1"], r"At $x=y=\frac\pi4$: $\frac\pi4\cdot1=\frac\pi4+C$, so $C=0$ and $y=\dfrac{x}{\sqrt{\cot x}}=x\sqrt{\tan x}$."),
  step("(e)(i)", r"Exact value", ["A1"], r"$y=\frac{5\pi}{12}\sqrt{\tan\frac{5\pi}{12}}=2.52878\ldots\approx2.53$"),
  step("(e)(ii)", r"Reason", ["R1"], r"The gradient of the curve changes substantially over the interval (near $x=\frac{5\pi}{12}$), so a step of $\frac{\pi}{12}$ is too large."),
  step("(e)(iii)", r"Concavity", ["A1"], r"The curve is concave up on the interval ($\frac{\mathrm d^2y}{\mathrm dx^2}>0$), so each tangent step lies below the curve."),
  step("(f)", r"Sign of each term", ["R1", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=x\sqrt{\tan x}\operatorname{cosec}2x+\sqrt{\tan x}$. For $0<x<\frac\pi2$, $x>0$, $\sqrt{\tan x}>0$ and $\operatorname{cosec}2x>0$, so $\dfrac{\mathrm dy}{\mathrm dx}>0$."),
 ],
 final=r"(a) $1.98$; (b), (c), (d) shown; (e)(i) $2.53$; (e)(ii) the gradient changes rapidly; (e)(iii) the curve is concave up; (f) shown", ms_notes=r"In (e)(ii), saying only that the gradient is very large at $x=\frac{5\pi}{12}$ earns R0. In (f), R0A1 is not awarded.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
