from common import *
A = dict(year=2023, session="May", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2023, session="May", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2023-May-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=7, subtopic="SL 2.8", difficulty="Easy", pdf_page=4, secondary=["SL 2.5"],
 statement=r"The function $f$ is defined by $f(x)=\dfrac{7x+7}{2x-4}$ for $x\in\mathbb{R}$, $x\ne2$.",
 parts=[P("(a)", 2, r"Find the zero of $f(x)$."),
        P("(b)", 2, r"For the graph of $y=f(x)$, write down the equation of (i) the vertical asymptote; (ii) the horizontal asymptote."),
        P("(c)", 3, r"Find $f^{-1}(x)$, the inverse function of $f(x)$.")],
 steps=[step("(a)", r"Set $f(x)=0$", ["(M1)","A1"], r"$7x+7=0\Rightarrow x=-1$"),
        step("(b)", r"Asymptotes", ["A1","A1"], r"(i) $x=2$ &nbsp; (ii) $y=\frac72$"),
        step("(c)", r"Interchange $x$ and $y$", ["(M1)","(A1)"], r"$x=\dfrac{7y+7}{2y-4}\Rightarrow2xy-4x=7y+7\Rightarrow y(2x-7)=4x+7$"),
        step("(c)", r"Inverse", ["A1"], r"$$f^{-1}(x)=\frac{4x+7}{2x-7},\quad x\ne\tfrac72$$")],
 final=r"(a) $x=-1$ &nbsp; (b) $x=2$, $y=\frac72$ &nbsp; (c) $\dfrac{4x+7}{2x-7}$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 4.7", difficulty="Easy", pdf_page=5, secondary=["SL 4.5"],
 statement=r"On a Monday at an amusement park, a sample of $40$ visitors was randomly selected as they were leaving the park. They were asked how many times that day they had been on a ride called "The Dragon". Number of times $0,1,2,3,4$ had frequencies $6,16,13,2,3$ respectively. This sample can be assumed to be representative of all visitors to the park for the following day.",
 parts=[P("(a)", 4, r"For the following day, Tuesday, estimate (i) the probability that a randomly selected visitor will ride "The Dragon"; (ii) the expected number of times a visitor will ride "The Dragon"."),
        P("(b)", 2, r"It is known that $1000$ visitors will attend the park on Tuesday. "The Dragon" can carry a maximum of $10$ people each time it runs. Estimate the minimum number of times "The Dragon" must run to satisfy demand.")],
 steps=[step("(a)(i)", r"Complement of zero rides", ["(M1)","A1"], r"$\dfrac{40-6}{40}=\dfrac{34}{40}$"),
        step("(a)(ii)", r"Expected value", ["(M1)","A1"], r"$\dfrac{1(16)+2(13)+3(2)+4(3)}{40}=\dfrac{60}{40}=1.5$"),
        step("(b)", r"Scale up", ["(M1)","A1"], r"$1000\times1.5=1500$ rides, so $1500\div10=150$ runs.")],
 final=r"(a) $\frac{34}{40}$, $1.5$ &nbsp; (b) $150$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 3.8", difficulty="Medium", pdf_page=6, secondary=["SL 3.6"], parts=[],
 statement=r"Solve $\cos2x=\sin x$, where $-\pi\le x\le\pi$.",
 steps=[step("", r"Double angle formula", ["A1"], r"$1-2\sin^2x=\sin x\Rightarrow2\sin^2x+\sin x-1=0$"),
        step("", r"Factorise", ["(M1)","(M1)"], r"$(2\sin x-1)(\sin x+1)=0\Rightarrow\sin x=\frac12$ or $\sin x=-1$"),
        step("", r"Solutions", ["A1","A1","A1"], r"$$x=-\frac\pi2,\ \frac\pi6,\ \frac{5\pi}6$$")],
 final=r"$x=-\dfrac\pi2,\ \dfrac\pi6,\ \dfrac{5\pi}6$", ms_notes=r"A0 for the final mark if additional values are given.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 2.7", difficulty="Hard", pdf_page=7, secondary=["SL 1.7"], parts=[],
 statement=r"Find the range of possible values of $k$ such that $e^{2x}+\ln k=3e^x$ has at least one real solution.",
 steps=[step("", r"Quadratic in $e^x$", ["(M1)"], r"$(e^x)^2-3e^x+\ln k=0$"),
        step("", r"Discriminant $\ge0$", ["(M1)","(A1)"], r"$9-4\ln k\ge0$"),
        step("", r"Solve", ["(A1)","A1"], r"$\ln k\le\frac94\Rightarrow k\le e^{\frac94}$"),
        step("", r"Domain of $\ln$", ["A1"], r"$$0<k\le e^{\frac94}$$")],
 final=r"$0<k\le e^{9/4}$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 3.7", difficulty="Medium", pdf_page=8, diagrams=[D+"8.png"], secondary=["SL 2.11"],
 statement=r"The function $f$ is defined by $f(x)=\sin qx$, where $q>0$. The diagram shows part of the graph of $f$ for $0\le x\le4m$, where $x$ is in radians. There are $x$-intercepts at $x=0$, $2m$ and $4m$.",
 parts=[P("(a)", 2, r"Find an expression for $m$ in terms of $q$."),
        P("(b)", 4, r"The function $g$ is defined by $g(x)=3\sin\dfrac{2qx}3$, for $0\le x\le6m$. On the same axes, sketch the graph of $g$.")],
 steps=[step("(a)", r"Period is $4m$", ["(M1)","A1"], r"$4m=\dfrac{2\pi}q\Rightarrow m=\dfrac\pi{2q}$"),
        step("(b)", r"Horizontal stretch by $\frac32$, vertical stretch by $3$", ["(A1)"], r"The period becomes $\frac32\times4m=6m$ and the amplitude is $3$."),
        step("(b)", r"Key points", ["A1","A1","A1"], r"Maximum $(1.5m,3)$, $x$-intercepts at $0$, $3m$, $6m$, minimum $(4.5m,-3)$; the graph runs over $0\le x\le6m$.")],
 final=r"(a) $m=\dfrac\pi{2q}$", ms_notes=r"In (b), award A1 each for amplitude, domain, and correct maximum/minimum points and intercepts.")

Q6 = problem(**A, qnum=6, marks=5, subtopic="AHL 5.12", difficulty="Medium", pdf_page=9, secondary=["SL 3.1"], parts=[],
 statement=r"The side lengths, $x$ cm, of an equilateral triangle are increasing at a rate of $4\ \text{cm s}^{-1}$. Find the rate at which the area of the triangle, $A\ \text{cm}^2$, is increasing when the side lengths are $5\sqrt3$ cm.",
 steps=[step("", r"Area formula", ["(A1)","A1"], r"$A=\frac12x^2\sin\frac\pi3=\frac{\sqrt3}4x^2$"),
        step("", r"Chain rule", ["(M1)","(A1)"], r"$\dfrac{dA}{dt}=\dfrac{\sqrt3}2x\dfrac{dx}{dt}$"),
        step("", r"Substitute", ["A1"], r"$\dfrac{\sqrt3}2(5\sqrt3)(4)=30\ \text{cm}^2\text{s}^{-1}$")],
 final=r"$30\ \text{cm}^2\text{s}^{-1}$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 1.14", difficulty="Hard", pdf_page=10, secondary=["AHL 2.12"], parts=[],
 statement=r"Consider $P(z)=4m-mz+\dfrac{36}mz^2-z^3$, where $z\in\mathbb{C}$ and $m\in\mathbb{R}^+$. Given that $z-3i$ is a factor of $P(z)$, find the roots of $P(z)=0$.",
 steps=[step("", r"Complex roots", ["A1","A1"], r"$3i$ is a root and, since the coefficients are real, so is $-3i$."),
        step("", r"Sum and product of roots", ["(M1)","(M1)"], r"With third root $r$: sum $3i-3i+r=\dfrac{36}m$ and product $(3i)(-3i)r=4m$, so $9\cdot\dfrac{36}m=4m$."),
        step("", r"Solve", ["(A1)","A1"], r"$m^2=81\Rightarrow m=9$, so $r=\dfrac{36}9=4$. The roots are $3i$, $-3i$ and $4$.")],
 final=r"$z=3i,\ -3i,\ 4$", ms_notes=r"Alternatively substitute $P(3i)=0$ and equate real and imaginary parts.")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 2.16", difficulty="Hard", pdf_page=11, diagrams=[D+"11.png"], secondary=["SL 2.11"],
 statement=r"Part of the graph of a function $f$ is shown in the diagram. The graph of $y=f(x)$ has a $y$-intercept at $(0,3)$, an $x$-intercept at $(a,0)$ and a horizontal asymptote $y=-2$. Consider the function $g(x)=\big|f(|x|)\big|$.",
 parts=[P("(a)", 4, r"Sketch the graph of $y=g(x)$, labelling any axis intercepts and giving the equation of the asymptote."),
        P("(b)", 3, r"Find the possible values of $k$ such that $(g(x))^2=k$ has exactly two solutions.")],
 steps=[step("(a)", r"Reflect in the $y$-axis, then reflect negative parts in the $x$-axis", ["(M1)"], r"$f(|x|)$ copies the right half of the graph into the left; taking the modulus reflects the part below the axis upwards."),
        step("(a)", r"Features", ["A1","A1","A1"], r"Smooth maximum at $(0,3)$; cusps on the $x$-axis at $(\pm a,0)$; for $|x|>a$ the graph rises towards the horizontal asymptote $y=2$ from below."),
        step("(b)", r"Use $g(x)=\sqrt k$", ["A1"], r"$\sqrt k=0$ gives exactly two solutions $x=\pm a$, so $k=0$."),
        step("(b)", r"Upper range", ["A2"], r"For $2\le\sqrt k<3$, the line meets only the central hump, twice. So $4\le k<9$. (For $0<\sqrt k<2$ there are four solutions.)")],
 final=r"(b) $k=0$ or $4\le k<9$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=7, subtopic="SL 5.11", difficulty="Hard", pdf_page=13, diagrams=[D+"13.png"], secondary=["AHL 5.17"], parts=[],
 statement=r"The function $f$ is defined by $f(y)=\sqrt{r^2-y^2}$ for $-r\le y\le r$. The region enclosed by the graph of $x=f(y)$ and the $y$-axis is rotated by $360^\circ$ about the $y$-axis to form a solid sphere. The sphere is drilled through along the $y$-axis, creating a cylindrical hole. The resulting spherical ring has height $h$. The spherical ring has a volume of $\pi$ cubic units. Find the value of $h$.",
 steps=[step("", r"Radius of the hole", ["(A1)","(A1)"], r"$R^2=r^2-\dfrac{h^2}4$; the ring lies between $y=-\frac h2$ and $y=\frac h2$."),
        step("", r"Volume of the ring", ["(M1)","A1"], r"$V=\pi\displaystyle\int_{-h/2}^{h/2}\left[(r^2-y^2)-\left(r^2-\frac{h^2}4\right)\right]dy=2\pi\int_0^{h/2}\left(\frac{h^2}4-y^2\right)dy$"),
        step("", r"Integrate", ["(M1)","(A1)"], r"$=2\pi\left[\dfrac{h^2}4y-\dfrac{y^3}3\right]_0^{h/2}=2\pi\left(\dfrac{h^3}8-\dfrac{h^3}{24}\right)=\dfrac{\pi h^3}6$"),
        step("", r"Solve", ["A1"], r"$\dfrac{\pi h^3}6=\pi\Rightarrow h=\sqrt[3]6$")],
 final=r"$h=\sqrt[3]6$", ms_notes=r"Subtracting the cylinder from the part-sphere, or the shell method, are equivalent. The volume is independent of $r$.")

Q10 = problem(**B, qnum=10, marks=14, subtopic="SL 1.2", difficulty="Medium", pdf_page=14, secondary=["SL 1.3"],
 statement=r"Consider the arithmetic sequence $u_1,u_2,u_3,\dots$. The sum of the first $n$ terms is $S_n=n^2+4n$.",
 parts=[P("(a)", 4, r"(i) Find the sum of the first five terms. (ii) Given that $S_6=60$, find $u_6$."),
        P("(b)", 2, r"Find $u_1$."), P("(c)", 3, r"Hence or otherwise, write an expression for $u_n$ in terms of $n$."),
        P("(d)", 3, r"Consider a geometric sequence, $v_n$, where $v_2=u_1$ and $v_4=u_6$. Find the possible values of the common ratio, $r$."),
        P("(e)", 2, r"Given that $v_{99}<0$, find $v_5$.")],
 steps=[step("(a)(i)", r"$n=5$", ["(M1)","A1"], r"$S_5=25+20=45$"),
        step("(a)(ii)", r"$u_6=S_6-S_5$", ["(M1)","A1"], r"$u_6=60-45=15$"),
        step("(b)", r"$u_1=S_1$", ["(M1)","A1"], r"$u_1=1+4=5$"),
        step("(c)", r"Common difference", ["(M1)","(A1)","A1"], r"$15=5+5d\Rightarrow d=2$, so $u_n=5+2(n-1)=2n+3$"),
        step("(d)", r"$v_4=v_2r^2$", ["(M1)","(A1)","A1"], r"$15=5r^2\Rightarrow r^2=3\Rightarrow r=\pm\sqrt3$"),
        step("(e)", r"$v_{99}=v_2r^{97}<0$ requires $r<0$", ["(M1)","A1"], r"$r=-\sqrt3$, so $v_5=v_4r=-15\sqrt3$")],
 final=r"(a) $45$, $15$ &nbsp; (b) $5$ &nbsp; (c) $2n+3$ &nbsp; (d) $\pm\sqrt3$ &nbsp; (e) $-15\sqrt3$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="SL 5.8", difficulty="Hard", pdf_page=15, diagrams=[D+"15.png"], secondary=["AHL 3.9", "SL 5.7"],
 statement=r"The diagram shows the plan of part of a house. A narrow passageway with width $\frac34$ m is perpendicular to a room of width $6$ m. There is a corner at point C. Points A and B are variable points on the base of the walls such that A, C and B lie on a straight line. Let $L$ denote the length AB in metres. Let $\alpha$ be the angle that [AB] makes with the room wall, where $0<\alpha<\frac\pi2$.",
 parts=[P("(a)", 2, r"Show that $L=\frac34\sec\alpha+6\operatorname{cosec}\alpha$."),
        P("(b)", 5, r"(i) Find $\dfrac{dL}{d\alpha}$. (ii) When $\dfrac{dL}{d\alpha}=0$, show that $\alpha=\arctan2$."),
        P("(c)", 7, r"(i) Find $\dfrac{d^2L}{d\alpha^2}$. (ii) When $\alpha=\arctan2$, show that $\dfrac{d^2L}{d\alpha^2}=\dfrac{45}4\sqrt5$."),
        P("(d)", 3, r"(i) Hence, justify that $L$ is a minimum when $\alpha=\arctan2$. (ii) Determine this minimum value of $L$."),
        P("(e)", 2, r"Two people need to carry a pole of length $11.25$ m from the passageway into the room. It must be carried horizontally. Determine whether this is possible, giving a reason for your answer.")],
 steps=[step("(a)", r"Right-angled triangles", ["A1","A1","AG"], r"$\cos\alpha=\dfrac{3/4}{\mathrm{AC}}\Rightarrow\mathrm{AC}=\frac34\sec\alpha$; $\sin\alpha=\dfrac6{\mathrm{CB}}\Rightarrow\mathrm{CB}=6\operatorname{cosec}\alpha$; $L=\mathrm{AC}+\mathrm{CB}$."),
        step("(b)(i)", r"Differentiate", ["A1"], r"$\dfrac{dL}{d\alpha}=\frac34\sec\alpha\tan\alpha-6\operatorname{cosec}\alpha\cot\alpha$"),
        step("(b)(ii)", r"Write in sine and cosine", ["(M1)","(A1)"], r"$\dfrac{\frac34\sin\alpha}{\cos^2\alpha}-\dfrac{6\cos\alpha}{\sin^2\alpha}=0\Rightarrow\frac34\sin^3\alpha=6\cos^3\alpha$"),
        step("(b)(ii)", r"Solve", ["A1","A1","AG"], r"$\tan^3\alpha=8\Rightarrow\tan\alpha=2\Rightarrow\alpha=\arctan2$"),
        step("(c)(i)", r"Product rule", ["(M1)","A1","A1"], r"$\dfrac{d^2L}{d\alpha^2}=\frac34\sec\alpha\tan^2\alpha+\frac34\sec^3\alpha+6\operatorname{cosec}\alpha\cot^2\alpha+6\operatorname{cosec}^3\alpha$"),
        step("(c)(ii)", r"Ratios for $\tan\alpha=2$", ["(M1)","(A1)"], r"Triangle with sides $1$, $2$, $\sqrt5$: $\sec\alpha=\sqrt5$, $\operatorname{cosec}\alpha=\frac{\sqrt5}2$, $\cot\alpha=\frac12$."),
        step("(c)(ii)", r"Substitute", ["A2","AG"], r"$\frac34\sqrt5(4)+\frac34(5\sqrt5)+6\cdot\frac{\sqrt5}2\cdot\frac14+6\cdot\frac{5\sqrt5}8=\frac{12\sqrt5}4+\frac{15\sqrt5}4+\frac{3\sqrt5}4+\frac{15\sqrt5}4=\frac{45}4\sqrt5$"),
        step("(d)(i)", r"Second derivative test", ["R1"], r"$\dfrac{d^2L}{d\alpha^2}>0$ (and $\dfrac{dL}{d\alpha}=0$) at $\alpha=\arctan2$, so $L$ is a minimum."),
        step("(d)(ii)", r"Minimum length", ["(A1)","A1"], r"$L=\frac34\sqrt5+6\cdot\frac{\sqrt5}2=\dfrac{15\sqrt5}4$"),
        step("(e)", r"Compare", ["R1","A1"], r"$11.25=\dfrac{45}4=\dfrac{15\times3}4>\dfrac{15\sqrt5}4$ since $3>\sqrt5$. The pole is longer than the shortest possible AB, so it cannot be carried horizontally into the room.")],
 final=r"(d)(ii) $\dfrac{15\sqrt5}4$ m &nbsp; (e) not possible", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 3.14", difficulty="Hard", pdf_page=17, diagrams=[D+"17.png"], secondary=["AHL 3.16", "SL 3.1", "AHL 3.12"],
 statement=r"Two lines, $L_1$ and $L_2$, intersect at point P. Point $\mathrm A(2t,8,3)$, where $t>0$, lies on $L_2$. The acute angle between the two lines is $\frac\pi3$. The direction vector of $L_1$ is $\begin{pmatrix}1\\1\\0\end{pmatrix}$, and $\overrightarrow{\mathrm{PA}}=\begin{pmatrix}2t\\0\\3+t\end{pmatrix}$.",
 parts=[P("(a)", 4, r"Show that $4t=\sqrt{10t^2+12t+18}$."), P("(b)", 4, r"Find the value of $t$."),
        P("(c)", 4, r"Hence or otherwise, find the shortest distance from A to $L_1$."),
        P("(d)", 2, r"A plane, $\Pi$, contains $L_1$ and $L_2$. Find a normal vector to $\Pi$."),
        P("(e)", 7, r"The base of a right cone lies in $\Pi$, centred at A such that $L_1$ is a tangent to its base. The volume of the cone is $90\pi\sqrt3$ cubic units. Find the two possible positions of the vertex of the cone.")],
 steps=[step("(a)", r"Scalar product", ["(A1)","(A1)","M1"], r"$\begin{pmatrix}1\\1\\0\end{pmatrix}\cdot\overrightarrow{\mathrm{PA}}=2t$; magnitudes $\sqrt2$ and $\sqrt{5t^2+6t+9}$; $2t=\sqrt2\sqrt{5t^2+6t+9}\cos\frac\pi3$"),
        step("(a)", r"Rearrange", ["A1","AG"], r"$4t=\sqrt{2(5t^2+6t+9)}=\sqrt{10t^2+12t+18}$"),
        step("(b)", r"Square", ["A1","(M1)"], r"$16t^2=10t^2+12t+18\Rightarrow t^2-2t-3=0$"),
        step("(b)", r"Solve", ["(A1)","A1"], r"$(t-3)(t+1)=0$; $t>0$ so $t=3$"),
        step("(c)", r"Perpendicular distance", ["(M1)","(A1)"], r"$\overrightarrow{\mathrm{PA}}=\begin{pmatrix}6\\0\\6\end{pmatrix}$, $|\overrightarrow{\mathrm{PA}}|=6\sqrt2$"),
        step("(c)", r"Use $\sin\frac\pi3$", ["(A1)","A1"], r"$d=6\sqrt2\sin\frac\pi3=6\sqrt2\cdot\frac{\sqrt3}2=3\sqrt6$"),
        step("(d)", r"Cross product", ["(M1)","A1"], r"$\begin{pmatrix}1\\1\\0\end{pmatrix}\times\begin{pmatrix}6\\0\\6\end{pmatrix}=\begin{pmatrix}6\\-6\\-6\end{pmatrix}$, so $\boldsymbol n=\begin{pmatrix}1\\-1\\-1\end{pmatrix}$"),
        step("(e)", r"Height of the cone (radius $3\sqrt6$)", ["(M1)","A1"], r"$\frac13\pi(3\sqrt6)^2h=90\sqrt3\pi\Rightarrow18h=90\sqrt3\Rightarrow h=5\sqrt3$"),
        step("(e)", r"Vertex along the normal through $\mathrm A(6,8,3)$", ["(M1)","(M1)","(A1)"], r"Vertex $=\begin{pmatrix}6\\8\\3\end{pmatrix}+\mu\begin{pmatrix}1\\-1\\-1\end{pmatrix}$ with $|\mu|\sqrt3=5\sqrt3\Rightarrow\mu=\pm5$"),
        step("(e)", r"Positions", ["A1","A1"], r"$(11,3,-2)$ and $(1,13,8)$")],
 final=r"(b) $t=3$ &nbsp; (c) $3\sqrt6$ &nbsp; (d) $(1,-1,-1)$ &nbsp; (e) $(11,3,-2)$, $(1,13,8)$", ms_notes=r"In (c), $\frac{|\boldsymbol v\times\overrightarrow{\mathrm{PA}}|}{|\boldsymbol v|}$ or minimising the distance are equivalent.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
