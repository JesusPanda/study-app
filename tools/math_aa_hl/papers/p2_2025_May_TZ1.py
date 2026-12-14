from common import *
A = dict(year=2025, session="May", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2025, session="May", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2025-May-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.4", difficulty="Easy", pdf_page=3, secondary=["SL 3.1"], diagrams=[D + "3.png"],
 statement=r"The points $\mathrm A$ and $\mathrm B$ lie on a circle, with centre $\mathrm O$ and radius $19.5$ cm, such that $\mathrm B\hat{\mathrm O}\mathrm A=210^\circ$." "\n\n" r"A piece of paper is cut into the shape of the sector $\mathrm{BOA}$. A hollow cone with no base is constructed from the sector by joining the points $\mathrm A$ and $\mathrm B$. The sector forms the curved surface of the cone. This is shown in the diagrams.",
 parts=[P("(a)", 3, r"Find the area of the sector $\mathrm{BOA}$."),
        P("(b)", 3, r"Find the radius of the cone.")],
 steps=[
  step("(a)", r"Convert to radians", ["(A1)"], r"$210^\circ=\dfrac{7\pi}{6}=3.66519\ldots$ radians"),
  step("(a)", r"Sector area", ["(M1)", "A1"], r"$\text{area}=\tfrac12(19.5)^2\left(\dfrac{7\pi}{6}\right)=\dfrac{3549\pi}{16}=696.844\ldots\approx697\text{ cm}^2$"),
  step("(b)", r"Arc length", ["(A1)"], r"$\text{arc}=19.5\times\dfrac{7\pi}{6}=\dfrac{91\pi}{4}=71.4712\ldots$ cm"),
  step("(b)", r"Arc becomes the base circumference", ["(M1)", "A1"], r"$2\pi r=\dfrac{91\pi}{4}\Rightarrow r=\dfrac{91}{8}=11.375\approx11.4$ cm"),
 ],
 final=r"(a) $697\text{ cm}^2$; (b) $11.4$ cm", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=4, subtopic="SL 3.7", difficulty="Easy", pdf_page=5, secondary=["SL 3.5"],
 statement=r"Consider the function $f(x)=a\tan(2x)+b$, where $x\ne\dfrac{(2n+1)\pi}{4}$, $n\in\mathbb Z$ and $a,b\in\mathbb R$." "\n\n" r"The graph of $y=f(x)$ passes through the points $\left(\dfrac{\pi}{12},\,5\right)$ and $\left(\dfrac{\pi}{3},\,7\right)$.",
 parts=[P("(a)", 1, r"Write down the period of $f$."),
        P("(b)", 3, r"Find the value of $a$ and the value of $b$.")],
 steps=[
  step("(a)", r"Period of $\tan(2x)$", ["A1"], r"$\dfrac{\pi}{2}\approx1.57$"),
  step("(b)", r"Two equations", ["(M1)"], r"$a\tan\dfrac{\pi}{6}+b=5$ and $a\tan\dfrac{2\pi}{3}+b=7$, i.e. $\dfrac{a}{\sqrt3}+b=5$ and $-\sqrt3a+b=7$."),
  step("(b)", r"Solve", ["A1", "A1"], r"Subtracting: $a\left(\dfrac{1}{\sqrt3}+\sqrt3\right)=-2\Rightarrow a=-\dfrac{\sqrt3}{2}\approx-0.866$, and then $b=\dfrac{11}{2}=5.5$."),
 ],
 final=r"(a) $\frac{\pi}{2}$; (b) $a=-\frac{\sqrt3}{2}\approx-0.866$, $b=5.5$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 5.5", difficulty="Medium", pdf_page=6, secondary=["SL 2.9"],
 statement=r"A population, $P$, has a rate of change modelled by $\dfrac{\mathrm dP}{\mathrm dt}=-104\,000\,\mathrm e^{-0.0145t}$, where $t$ is the time measured in years since the **start** of $2022$." "\n\n" r"At the start of $2022$, the population was $6.78\times10^6$.",
 parts=[P("", 6, r"Based on this model, find the predicted population at the start of $2026$.")],
 steps=[
  step("", r"Set up the change in population", ["(M1)", "(A1)", "(A1)"], r"The start of $2026$ is $t=4$. Change $=\displaystyle\int_0^4-104\,000\,\mathrm e^{-0.0145t}\,\mathrm dt$."),
  step("", r"Evaluate", ["(A1)"], r"$=-404\,165.8\ldots$"),
  step("", r"Add the initial population", ["(M1)", "A1"], r"$P(4)=6.78\times10^6-404\,165.8\ldots=6\,375\,834\ldots\approx6.38\times10^6$"),
 ],
 final=r"$6.38\times10^6$ ($6\,380\,000$)", ms_notes=r"The rate is negative, so the population decreases.")

Q4 = problem(**A, qnum=4, marks=8, subtopic="SL 4.4", difficulty="Medium", pdf_page=7, secondary=["SL 4.10", "SL 4.9"],
 statement=r"In a study, measurements for arm span, $A$ cm, and foot length, $F$ cm, are taken from a large group of adults." "\n\n"
 r"For this group, the regression line of $F$ on $A$ is found to be $F=0.335A-32.6$, and the regression line of $A$ on $F$ is found to be $A=2.89F+99.3$. Each regression line passes through the mean point." "\n\n"
 r"The heights, $H$ cm, of adults in the group can be modelled by a normal distribution with mean $163$ cm and standard deviation $\sigma$ cm. It is found that $88\%$ of the group have a height between $153$ cm and $173$ cm.",
 parts=[P("(a)", 2, r"By using an appropriate regression line, find an estimate of the arm span for an adult with a foot length of $19.8$ cm."),
        P("(b)", 3, r"For this group of adults, find the mean arm span and the mean foot length."),
        P("(c)", 3, r"Find the value of $\sigma$.")],
 steps=[
  step("(a)", r"Use $A$ on $F$", ["(M1)", "A1"], r"$A=2.89(19.8)+99.3=156.522\approx157$ cm"),
  step("(b)", r"Lines meet at the mean point", ["(M1)"], r"Solve $A=2.89F+99.3$ and $F=0.335A-32.6$ simultaneously."),
  step("(b)", r"Means", ["A1", "A1"], r"$\bar A=159.686\ldots\approx160$ cm and $\bar F=20.8948\ldots\approx20.9$ cm"),
  step("(c)", r"Symmetric interval", ["(M1)"], r"The interval is symmetric about $163$, so $\mathrm P(H<153)=0.06$ (equivalently $\mathrm P(H<173)=0.94$)."),
  step("(c)", r"Standardise", ["(A1)", "A1"], r"$\dfrac{173-163}{\sigma}=1.55477\ldots\Rightarrow\sigma=6.43181\ldots\approx6.43$ cm", gdc=r"Use the inverse normal: $z=\Phi^{-1}(0.94)$."),
 ],
 final=r"(a) $157$ cm; (b) mean arm span $160$ cm, mean foot length $20.9$ cm; (c) $\sigma=6.43$", ms_notes=r"In (a), using the $F$ on $A$ line to predict $A$ is not appropriate.")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 5.4", difficulty="Medium", pdf_page=8, secondary=["SL 3.7", "SL 5.6"], diagrams=[D + "8.png"],
 statement=r"Consider the function $h(x)=15\cos\left(\dfrac{\pi x}{50}\right)+15$, where $0\le x\le50$." "\n\n" r"The tangent, $T_k$, to the curve $y=h(x)$ at the point $(k,\,h(k))$ is shown on the diagram.",
 parts=[P("(a)", 3, r"Find the gradient of $T_k$ in terms of $k$."),
        P("(b)", 3, r"Consider the case where the angle between $T_k$ and the $x$-axis is $\dfrac{\pi}{8}$ radians. Find the possible values of $k$.")],
 steps=[
  step("(a)", r"Differentiate", ["(M1)", "A1", "A1"], r"$h'(x)=-15\sin\left(\dfrac{\pi x}{50}\right)\cdot\dfrac{\pi}{50}$, so the gradient of $T_k$ is $h'(k)=-\dfrac{3\pi}{10}\sin\left(\dfrac{\pi k}{50}\right)$."),
  step("(b)", r"Gradient from the angle", ["(M1)", "(M1)"], r"The tangent slopes downwards, so its gradient is $-\tan\dfrac{\pi}{8}=-0.414213\ldots$. Solve $-\dfrac{3\pi}{10}\sin\left(\dfrac{\pi k}{50}\right)=-\tan\dfrac{\pi}{8}$."),
  step("(b)", r"Solutions", ["A1"], r"$k=7.24211\ldots\approx7.24$ or $k=42.7578\ldots\approx42.8$", gdc=r"Graph $h'(x)$ and $y=-\tan(\pi/8)$ and find both intersections."),
 ],
 final=r"(a) $-\frac{3\pi}{10}\sin\left(\frac{\pi k}{50}\right)$; (b) $k=7.24$ or $k=42.8$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="AHL 3.9", difficulty="Medium", pdf_page=9, secondary=["SL 2.2", "SL 3.6"],
 statement=r"Consider the function $f(x)=4\cot x+\sin x$, where $0<x<\pi$." "\n\n" r"It is given that $\sec\alpha=1.5$, where $0<\alpha<\pi$.",
 parts=[P("(a)(i)", 1, r"Write $f(x)$ in terms of $\sin x$ and $\cos x$."),
        P("(a)(ii)", 2, r"Hence or otherwise, sketch the graph of $y=f(x)$, showing the value of the $x$-intercept."),
        P("(b)", 1, r"Find the value of $f^{-1}(2)$."),
        P("(c)", 3, r"Find the value of $f(\alpha)$.")],
 steps=[
  step("(a)(i)", r"Use $\cot x=\frac{\cos x}{\sin x}$", ["A1"], r"$f(x)=\dfrac{4\cos x}{\sin x}+\sin x$"),
  step("(a)(ii)", r"Sketch", ["A1", "A1"], r"A decreasing curve on $0<x<\pi$, with $f\to+\infty$ as $x\to0^+$ and $f\to-\infty$ as $x\to\pi^-$, crossing the $x$-axis at $x=1.80911\ldots\approx1.81$."),
  step("(b)", r"Solve $f(x)=2$", ["A1"], r"$f^{-1}(2)=1.31837\ldots\approx1.32$", gdc=r"Intersect $y=f(x)$ with $y=2$."),
  step("(c)", r"Find $\alpha$", ["(M1)", "(A1)"], r"$\cos\alpha=\dfrac{1}{1.5}=\dfrac23$, so $\alpha=\arccos\dfrac23=0.841068\ldots$"),
  step("(c)", r"Evaluate", ["A1"], r"$f(\alpha)=4.32306\ldots\approx4.32$ (exactly $\frac{29\sqrt5}{15}$, using $\sin\alpha=\frac{\sqrt5}{3}$ and $\cot\alpha=\frac{2}{\sqrt5}$)"),
 ],
 final=r"(a)(i) $\frac{4\cos x}{\sin x}+\sin x$; (a)(ii) sketch, $x$-intercept $1.81$; (b) $1.32$; (c) $4.32$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 3.13", difficulty="Medium", pdf_page=10, secondary=["SL 3.2"],
 statement=r"At 09:00 a helicopter is located at a point $(10,\,3,\,0.5)$ relative to a point $\mathrm O$ on horizontal ground. The $x$-direction is due east, the $y$-direction is due north and the $z$-direction is vertically upwards. All distances are measured in kilometres." "\n\n"
 r"The helicopter is flying at a constant height. The helicopter's position relative to the point $\mathrm O$ is given by $\boldsymbol r=\begin{pmatrix}10\\3\\0.5\end{pmatrix}+4t\begin{pmatrix}10\\-25\\0\end{pmatrix}$, where $t$ represents the time in hours since 09:00." "\n\n"
 r"At 10:00 the helicopter begins to descend. During descent the helicopter's vertical height decreases at a constant rate of $16\text{ km h}^{-1}$ and its horizontal velocity remains unchanged." "\n\n" r"The angle of descent, $\beta$, is defined as the angle between the helicopter's direction of travel and the horizontal.",
 parts=[P("(a)", 2, r"Find the speed of the helicopter."),
        P("(b)", 3, r"Find $\beta$, giving your answer in degrees.")],
 steps=[
  step("(a)", r"Magnitude of the velocity", ["(M1)", "A1"], r"The velocity is $\begin{pmatrix}40\\-100\\0\end{pmatrix}$, so the speed is $4\sqrt{10^2+25^2}=20\sqrt{29}=107.703\ldots\approx108\text{ km h}^{-1}$."),
  step("(b)", r"Right-angled triangle", ["(M1)", "(A1)"], r"Horizontal speed $20\sqrt{29}$, vertical speed $16$: $\tan\beta=\dfrac{16}{20\sqrt{29}}=\dfrac{4}{5\sqrt{29}}$."),
  step("(b)", r"Angle", ["A1"], r"$\beta=8.44984\ldots^\circ\approx8.45^\circ$"),
 ],
 final=r"(a) $108\text{ km h}^{-1}$; (b) $8.45^\circ$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 1.13", difficulty="Hard", pdf_page=11, secondary=["SL 3.7"],
 statement=r"Consider the functions $f$, $g$ and $h$ defined as follows for $t\in\mathbb R$." "\n\n" r"$$f(t)=\sin(2t+1),\qquad g(t)=\sin(2t+3),\qquad h(t)=f(t)+g(t).$$",
 parts=[P("(a)", 2, r"Show that $h(t)=\operatorname{Im}\left(\mathrm e^{2t\mathrm i}\left(\mathrm e^{\mathrm i}+\mathrm e^{3\mathrm i}\right)\right)$."),
        P("(b)", 2, r"Write $\mathrm e^{\mathrm i}+\mathrm e^{3\mathrm i}$ in the form $r\mathrm e^{\mathrm i\theta}$, where $r>0$ and $-\pi<\theta\le\pi$."),
        P("(c)", 3, r"Hence or otherwise, write $h(t)$ in the form $p\sin(2t+q)$, where $p>0$ and $0<q<2\pi$.")],
 steps=[
  step("(a)", r"Expand", ["M1", "A1"], r"$\mathrm e^{2t\mathrm i}\left(\mathrm e^{\mathrm i}+\mathrm e^{3\mathrm i}\right)=\mathrm e^{(2t+1)\mathrm i}+\mathrm e^{(2t+3)\mathrm i}$, whose imaginary part is $\sin(2t+1)+\sin(2t+3)=h(t)$."),
  step("(b)", r"Modulus-argument form", ["A1", "A1"], r"$\mathrm e^{\mathrm i}+\mathrm e^{3\mathrm i}=\mathrm e^{2\mathrm i}\left(\mathrm e^{-\mathrm i}+\mathrm e^{\mathrm i}\right)=2\cos1\,\mathrm e^{2\mathrm i}$, so $r=2\cos1=1.08060\ldots\approx1.08$ and $\theta=2$."),
  step("(c)", r"Combine", ["(M1)", "(A1)"], r"$h(t)=\operatorname{Im}\left(\mathrm e^{2t\mathrm i}\cdot1.08060\ldots\mathrm e^{2\mathrm i}\right)=\operatorname{Im}\left(1.08060\ldots\mathrm e^{(2t+2)\mathrm i}\right)$"),
  step("(c)", r"Result", ["A1"], r"$h(t)=1.08\sin(2t+2)$ (that is, $2\cos1\,\sin(2t+2)$)"),
 ],
 final=r"(a) shown; (b) $1.08\mathrm e^{2\mathrm i}$; (c) $h(t)=1.08\sin(2t+2)$", ms_notes=r"In (b), $r=2\cos1$ exactly.")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 5.17", difficulty="Medium", pdf_page=12, diagrams=[D + "12.png"],
 statement=r"Consider the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{2x}{x^2+y}$." "\n\n" r"The solution curve passes through the point $(1,\,0)$. Part of the solution curve is shown in the diagram.",
 parts=[P("(a)", 3, r"Use Euler's method with a step value of $0.25$ to estimate the value of $y$ when $x=2$."),
        P("(b)(i)", 2, r"Determine whether your answer to part (a) is an overestimate or an underestimate, justifying your answer."),
        P("(b)(ii)", 1, r"Justify why the use of Euler's method starting at $(1,\,0)$ does not lead to an estimate of the negative value of $y$ when $x=2$.")],
 steps=[
  step("(a)", r"Euler's method", ["(M1)"], r"$x_{n+1}=x_n+0.25$, $y_{n+1}=y_n+0.25\cdot\dfrac{2x_n}{x_n^2+y_n}$, with $(x_0,y_0)=(1,0)$."),
  step("(a)", r"Iterate four times", ["(A1)", "A1"], r"$y_1=0.5$, $y_2=0.803030\ldots$, $y_3=1.04868\ldots$, $y_4=1.26152\ldots$, so $y\approx1.26$ at $x=2$."),
  step("(b)(i)", r"Concavity", ["A1", "R1"], r"It is an overestimate, because the upper branch is concave down, so the tangents lie above the curve."),
  step("(b)(ii)", r"Direction of the first step", ["R1"], r"At $(1,0)$ the gradient is positive ($2$), so the method follows the upper branch of the curve, not the lower one."),
 ],
 final=r"(a) $1.26$; (b)(i) overestimate (curve concave down); (b)(ii) the gradient at $(1,0)$ is positive, so it follows the upper branch", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 1.2", difficulty="Medium", pdf_page=13, secondary=["SL 3.2", "SL 1.6"], diagrams=[D + "13.png", D + "14.png"],
 statement=r"Rectangular playing cards are stacked in the shape of a pyramid with $n$ rows, where $n\ge1$. Some cards are placed horizontally and some cards are stacked at an angle of $60^\circ$ to the horizontal." "\n\n"
 r"The first diagram represents pyramid stacks for $n=1$, $n=2$ and $n=3$. Let $t_n$ represent the number of cards used to create a pyramid stack with $n$ rows." "\n\n"
 r"There are $52$ cards in a full pack of playing cards." "\n\n" r"The long edge of each playing card measures $88$ mm, as illustrated in the second diagram.",
 parts=[P("(a)", 1, r"Write down $t_3$."),
        P("(b)", 2, r"Find $t_4$."),
        P("(c)", 3, r"Show that $t_n=\dfrac{n(3n+1)}{2}$."),
        P("(d)", 3, r"A complete pyramid stack is created using playing cards taken from $14$ full packs. Find the maximum number of rows in this stack."),
        P("(e)", 2, r"A complete pyramid stack is created using playing cards taken from full packs with no cards left over. Find the minimum number of rows in this stack."),
        P("(f)", 5, r"Find the minimum number of cards needed to create a complete pyramid stack with a vertical height of more than $2$ metres. The thickness of the cards may be ignored.")],
 steps=[
  step("(a)", r"Count", ["A1"], r"$t_3=15$"),
  step("(b)", r"Add a new bottom row", ["(M1)", "A1"], r"The rows use $2,5,8,11,\ldots$ cards, so $t_4=15+11=26$."),
  step("(c)", r"Arithmetic series", ["(M1)", "M1", "A1"], r"$t_n=2+5+8+\cdots$ with $u_1=2$, $d=3$: $t_n=\dfrac n2\left(2(2)+3(n-1)\right)=\dfrac{n(3n+1)}{2}$."),
  step("(d)", r"Inequality", ["(M1)", "(A1)"], r"$\dfrac{n(3n+1)}{2}\le14\times52=728\Rightarrow n\le21.8642\ldots$ (check: $t_{21}=672$, $t_{22}=737$)."),
  step("(d)", r"Maximum rows", ["A1"], r"$21$ rows"),
  step("(e)", r"Multiples of $52$", ["(M1)", "A1"], r"Listing $t_n$: $2,7,15,26,40,57,77,100,126,155,187,222,260,\ldots$; the first multiple of $52$ is $t_{13}=260=5\times52$. So the minimum is $13$ rows."),
  step("(f)", r"Height of one row", ["(M1)", "(A1)"], r"Each row is an equilateral triangle of side $88$ mm, with height $88\sin60^\circ=44\sqrt3=76.2102\ldots$ mm."),
  step("(f)", r"Number of rows", ["(M1)", "(A1)"], r"$44\sqrt3\,n>2000\Rightarrow n>26.2431\ldots$, so $27$ rows are needed."),
  step("(f)", r"Cards", ["A1"], r"$t_{27}=\dfrac{27\times82}{2}=1107$ cards"),
 ],
 final=r"(a) $15$; (b) $26$; (c) shown; (d) $21$ rows; (e) $13$ rows; (f) $1107$ cards", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 4.14", difficulty="Hard", pdf_page=15, secondary=["SL 4.7", "SL 4.11"], diagrams=[D + "15.png"],
 statement=r"In a marathon race, the random variable $T$ represents the time, in hours, taken for a runner to complete the race. No runner completes the race in less than $2.25$ hours, and no runner completes it in more than $7.5$ hours." "\n\n"
 r"The probability density function for $T$ is modelled by $f$, defined by" "\n\n"
 r"$$f(t)=\begin{cases}\dfrac{4}{21}\left(1-\cos\left(\dfrac{4\pi}{9}(t-2.25)\right)\right), & 2.25\le t<4.5\\[6pt]\dfrac{4}{21}\left(1+\cos\left(\dfrac{\pi}{3}(t-4.5)\right)\right), & 4.5\le t\le7.5\\[6pt]0, & \text{otherwise.}\end{cases}$$" "\n\n"
 r"The graph of $f$ has a maximum point at $t=4.5$, as shown in the diagram." "\n\n"
 r"The runners who finish the race in $3.5$ hours or less are considered to be fast runners." "\n\n"
 r"Each runner's time is converted to a score which is calculated as $a-bt$, where $t$ represents their time in hours, and $a,b>0$. Consider the random variable $P$ which represents the score of a runner. It is given that $\mathrm E(P)=100$ and the maximum possible score is $150$.",
 parts=[P("(a)(i)", 1, r"Find the value of $\displaystyle\int_{2.25}^{4.5}f(t)\,\mathrm dt$."),
        P("(a)(ii)", 1, r"Write down the mode of $T$."),
        P("(a)(iii)", 2, r"Determine which is greater, the mode of $T$ or the median of $T$, justifying your answer."),
        P("(b)", 2, r"Find the probability that a runner chosen at random is a fast runner."),
        P("(c)", 3, r"Find the probability that a fast runner chosen at random finishes the race in $3$ hours or less."),
        P("(d)", 3, r"Find the lower quartile of $T$."),
        P("(e)", 5, r"Use $\mathrm E(T)=4.723$ to determine the value of $a$ and the value of $b$, giving your answers to the nearest integer."),
        P("(f)", 2, r"Given also that $\mathrm{Var}(T)=0.906$, find $\mathrm{Var}(P)$.")],
 steps=[
  step("(a)(i)", r"Integrate", ["A1"], r"$\displaystyle\int_{2.25}^{4.5}f(t)\,\mathrm dt=\frac37=0.428571\ldots\approx0.429$"),
  step("(a)(ii)", r"Maximum of $f$", ["A1"], r"The mode is $4.5$."),
  step("(a)(iii)", r"Compare", ["A1", "R1"], r"The median is greater, because $\mathrm P(T<4.5)=\frac37<0.5$, so half of the probability is not reached until after $t=4.5$."),
  step("(b)", r"Integrate to $3.5$", ["(M1)", "A1"], r"$\displaystyle\int_{2.25}^{3.5}f(t)\,\mathrm dt=0.103749\ldots\approx0.104$"),
  step("(c)", r"Conditional probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(T\le3\mid T\le3.5)=\dfrac{\mathrm P(T\le3)}{\mathrm P(T\le3.5)}=\dfrac{0.0247152\ldots}{0.103749\ldots}=0.238220\ldots\approx0.238$"),
  step("(d)", r"Lower quartile", ["(M1)", "(A1)", "A1"], r"Since $0.25<\frac37$, $q$ is in the first piece: $\displaystyle\int_{2.25}^{q}\frac{4}{21}\left(1-\cos\left(\frac{4\pi}{9}(t-2.25)\right)\right)\mathrm dt=0.25$ gives $q=4.01290\ldots\approx4.01$.", gdc=r"Solve the integral equation for $q$ numerically."),
  step("(e)", r"Expectation", ["(M1)", "(A1)"], r"$\mathrm E(P)=a-b\,\mathrm E(T)$, so $a-4.723b=100$."),
  step("(e)", r"Maximum score", ["(M1)", "(A1)"], r"The maximum score comes from the fastest time $t=2.25$: $a-2.25b=150$."),
  step("(e)", r"Solve", ["A1"], r"$b=20.2183\ldots\approx20$, $a=195.491\ldots\approx195$"),
  step("(f)", r"Variance of a linear transformation", ["(M1)", "A1"], r"$\mathrm{Var}(P)=b^2\,\mathrm{Var}(T)=0.906(20.2183\ldots)^2=370.356\ldots\approx370$"),
 ],
 final=r"(a)(i) $\frac37$; (a)(ii) $4.5$; (a)(iii) median greater; (b) $0.104$; (c) $0.238$; (d) $4.01$; (e) $a=195$, $b=20$; (f) $370$", ms_notes=r"In (f), answers from less accurate values of $b$ (e.g. $b=20$ gives $362$) may be accepted.")

Q12 = problem(**B, qnum=12, marks=20, subtopic="SL 1.8", difficulty="Hard", pdf_page=17, secondary=["SL 2.5", "SL 5.11", "SL 2.2"], diagrams=[D + "17.png"],
 statement=r"Consider the family of functions $f_n$ defined by $f_n(x)=\displaystyle\sum_{r=0}^{n}\left(-2x^2\right)^r$, where $x\in\mathbb R$ and $n\in\mathbb N$." "\n\n"
 r"Consider the function $f(x)=\displaystyle\lim_{n\to\infty}f_n(x)$ defined over the domain $-k<x<k$ where $k>0$. The largest possible value of $k$ is $K$." "\n\n"
 r"The function $g$ is defined as $g(x)=f(x)$ for $0\le x<K$." "\n\n"
 r"The region $R$ is completely enclosed by the curves $y=g(x)$, $y=g^{-1}(x)$ and the $x$- and $y$-axes, as shown in the diagram.",
 parts=[P("(a)", 3, r"Show that $f_n$ is an even function for all values of $n$."),
        P("(b)(i)", 1, r"Show that $f_3(x)=1-2x^2+4x^4-8x^6$."),
        P("(b)(ii)", 1, r"Write down a similar expression for $f_4(x)$ in ascending powers of $x$."),
        P("(c)(i)", 3, r"Find the value of $K$, giving your answer in exact form."),
        P("(c)(ii)", 2, r"Express $f(x)$ as a rational function in the form $\dfrac{1}{a+bx^2}$, where $a$ and $b$ are constants to be determined."),
        P("(d)(i)", 2, r"Justify that $g^{-1}$ exists."),
        P("(d)(ii)", 4, r"Find $g^{-1}(x)$, giving its domain."),
        P("(e)", 4, r"Find the area of $R$.")],
 steps=[
  step("(a)", r"Replace $x$ with $-x$", ["M1", "A1", "A1"], r"$f_n(-x)=\displaystyle\sum_{r=0}^{n}\left(-2(-x)^2\right)^r=\sum_{r=0}^{n}\left(-2x^2\right)^r=f_n(x)$, so $f_n$ is even for all $n$."),
  step("(b)(i)", r"Expand", ["A1"], r"$f_3(x)=1+(-2x^2)+(-2x^2)^2+(-2x^2)^3=1-2x^2+4x^4-8x^6$"),
  step("(b)(ii)", r"Next term", ["A1"], r"$f_4(x)=1-2x^2+4x^4-8x^6+16x^8$"),
  step("(c)(i)", r"Convergence of a geometric series", ["M1", "A1"], r"The common ratio is $-2x^2$, so we need $|-2x^2|<1$, i.e. $x^2<\frac12$."),
  step("(c)(i)", r"Largest $k$", ["A1"], r"$-\dfrac{1}{\sqrt2}<x<\dfrac{1}{\sqrt2}$, so $K=\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2}$."),
  step("(c)(ii)", r"Sum to infinity", ["M1", "A1"], r"$f(x)=\dfrac{1}{1-(-2x^2)}=\dfrac{1}{1+2x^2}$, so $a=1$, $b=2$."),
  step("(d)(i)", r"One-to-one", ["A1", "R1"], r"$g$ is one-to-one on $0\le x<K$, since it is strictly decreasing there ($g'(x)=\frac{-4x}{(1+2x^2)^2}<0$ for $x>0$)."),
  step("(d)(ii)", r"Rearrange", ["M1", "A1"], r"$x=\dfrac{1}{1+2y^2}\Rightarrow y^2=\dfrac{1-x}{2x}$"),
  step("(d)(ii)", r"Choose the positive root", ["A1"], r"$g^{-1}(x)=\sqrt{\dfrac{1-x}{2x}}$ (positive because the range of $g^{-1}$ is $[0,K)$)."),
  step("(d)(ii)", r"Domain", ["A1"], r"The range of $g$ is $\frac12<y\le1$, so the domain of $g^{-1}$ is $\dfrac12<x\le1$."),
  step("(e)", r"Intersection", ["(A1)"], r"$g(x)=g^{-1}(x)$, equivalently $g(x)=x$, at $x=0.589754\ldots$"),
  step("(e)", r"Split the area", ["(M1)", "(A1)"], r"$\text{Area}=\displaystyle\int_0^{0.5897\ldots}\frac{1}{1+2x^2}\,\mathrm dx+\int_{0.5897\ldots}^{1}\sqrt{\frac{1-x}{2x}}\,\mathrm dx=0.491548\ldots+0.143738\ldots$"),
  step("(e)", r"Total", ["A1"], r"$\text{Area of }R=0.635286\ldots\approx0.635$"),
 ],
 final=r"(a) shown; (b)(ii) $1-2x^2+4x^4-8x^6+16x^8$; (c)(i) $K=\frac{\sqrt2}{2}$; (c)(ii) $a=1$, $b=2$; (d)(ii) $g^{-1}(x)=\sqrt{\frac{1-x}{2x}}$, $\frac12<x\le1$; (e) $0.635$", ms_notes=r"In (e), the region is symmetric about $y=x$, so $2\left(\int_0^{0.5897\ldots}g(x)\,\mathrm dx-\tfrac12(0.5897\ldots)^2\right)$ gives the same area.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
