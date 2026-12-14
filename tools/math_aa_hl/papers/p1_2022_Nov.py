from common import *
A = dict(year=2022, session="Nov", paper="P1", tz="", section="A", calculator=False)
B = dict(year=2022, session="Nov", paper="P1", tz="", section="B", calculator=False)
D = "assets/pages/math-aa/2022-Nov-P1_p"

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 5.6", difficulty="Easy", pdf_page=3, parts=[],
 statement=r"The function $g$ is defined by $g(x)=e^{x^2+1}$, where $x\in\mathbb{R}$. Find $g'(-1)$.",
 steps=[step("", r"Chain rule", ["(A2)"], r"$g'(x)=2xe^{x^2+1}$"),
        step("", r"Substitute $x=-1$", ["(M1)","A1"], r"$g'(-1)=-2e^2$")],
 final=r"$-2e^2$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=7, subtopic="SL 3.1", difficulty="Medium", pdf_page=4, diagrams=[D+"4.png"], secondary=["AHL 3.10"],
 statement=r"Consider a circle with a diameter AB, where A has coordinates $(1,4,0)$ and B has coordinates $(-3,2,-4)$. The circle forms the base of a right cone whose vertex V has coordinates $(-1,-1,0)$.",
 parts=[P("(a)", 4, r"Find (i) the coordinates of the centre of the circle; (ii) the radius of the circle."), P("(b)", 3, r"Find the exact volume of the cone.")],
 steps=[step("(a)(i)", r"Midpoint of AB", ["(M1)","A1"], r"Centre $(-1,3,-2)$"),
        step("(a)(ii)", r"Half of AB", ["(M1)","A1"], r"$\dfrac{\sqrt{4^2+2^2+4^2}}2=\dfrac62=3$"),
        step("(b)", r"Height = distance from centre to V", ["(M1)","(A1)"], r"$\sqrt{0^2+4^2+2^2}=\sqrt{20}=2\sqrt5$"),
        step("(b)", r"Volume", ["A1"], r"$V=\frac13\pi(3)^2(2\sqrt5)=6\sqrt5\pi$")],
 final=r"(a) $(-1,3,-2)$, radius $3$ &nbsp; (b) $6\sqrt5\pi$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 1.6", difficulty="Easy", pdf_page=5, secondary=["SL 3.1"],
 statement=r"Let $a$ be a constant, where $a>1$.",
 parts=[P("(a)", 3, r"Show that $a^2+\left(\dfrac{a^2-1}2\right)^2=\left(\dfrac{a^2+1}2\right)^2$."),
        P("(b)", 2, r"Consider a right-angled triangle with sides of length $a$, $\left(\dfrac{a^2-1}2\right)$ and $\left(\dfrac{a^2+1}2\right)$. Find an expression for the area of the triangle in terms of $a$.")],
 steps=[step("(a)", r"Expand the LHS", ["(M1)","A1"], r"$a^2+\dfrac{a^4-2a^2+1}4=\dfrac{4a^2+a^4-2a^2+1}4$"),
        step("(a)", r"Simplify", ["A1","AG"], r"$=\dfrac{a^4+2a^2+1}4=\left(\dfrac{a^2+1}2\right)^2$"),
        step("(b)", r"The hypotenuse is $\frac{a^2+1}2$, so the legs are base and height", ["(M1)","A1"], r"Area $=\dfrac12\cdot a\cdot\dfrac{a^2-1}2=\dfrac{a^3-a}4$")],
 final=r"(b) $\dfrac{a(a^2-1)}4$", ms_notes=r"In (a), the proof must work from one side to the other.")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 5.5", difficulty="Medium", pdf_page=6, secondary=["AHL 5.16"], parts=[],
 statement=r"The derivative of the function $f$ is given by $f'(x)=\dfrac{6x}{x^2+1}$. The graph of $y=f(x)$ passes through the point $(1,5)$. Find an expression for $f(x)$.",
 steps=[step("", r"Integrate by inspection or $u=x^2+1$", ["(M1)","(A1)","A1"], r"$f(x)=\displaystyle\int\frac{6x}{x^2+1}dx=3\ln(x^2+1)+c$"),
        step("", r"Use the point $(1,5)$", ["(M1)","A1"], r"$5=3\ln2+c\Rightarrow c=5-3\ln2$, so $$f(x)=3\ln(x^2+1)+5-3\ln2\ \left(=3\ln\frac{x^2+1}2+5\right)$$")],
 final=r"$f(x)=3\ln(x^2+1)+5-3\ln2$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="AHL 1.14", difficulty="Medium", pdf_page=7, secondary=["AHL 2.12"],
 statement=r"Consider the equation $z^4+pz^3+54z^2-108z+80=0$ where $z\in\mathbb{C}$ and $p\in\mathbb{R}$. Three of the roots of the equation are $3+i$, $\alpha$ and $\alpha^2$, where $\alpha\in\mathbb{R}$.",
 parts=[P("(a)", 4, r"By considering the product of all the roots of the equation, find the value of $\alpha$."), P("(b)", 3, r"Find the value of $p$.")],
 steps=[step("(a)", r"Conjugate root and product", ["(A1)","(A1)","(M1)"], r"$3-i$ is also a root, and the product of the roots is $80$: $(3+i)(3-i)\alpha\cdot\alpha^2=80$"),
        step("(a)", r"Solve", ["A1"], r"$10\alpha^3=80\Rightarrow\alpha=2$"),
        step("(b)", r"Sum of roots $=-p$", ["(A1)","(M1)","A1"], r"$-p=(3+i)+(3-i)+2+4=12\Rightarrow p=-12$")],
 final=r"(a) $\alpha=2$ &nbsp; (b) $p=-12$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="SL 4.6", difficulty="Medium", pdf_page=8,
 statement=r"Events $A$ and $B$ are such that $\mathrm P(A)=0.3$ and $\mathrm P(B)=0.8$.",
 parts=[P("(a)", 1, r"Determine the value of $\mathrm P(A\cap B)$ in the case where the events $A$ and $B$ are independent."),
        P("(b)", 3, r"Determine the minimum possible value of $\mathrm P(A\cap B)$."),
        P("(c)", 2, r"Determine the maximum possible value of $\mathrm P(A\cap B)$, justifying your answer.")],
 steps=[step("(a)", r"Multiply", ["A1"], r"$0.3\times0.8=0.24$"),
        step("(b)", r"Use $\mathrm P(A\cup B)\le1$", ["(A1)","(M1)","A1"], r"$\mathrm P(A\cup B)=1.1-\mathrm P(A\cap B)\le1\Rightarrow\mathrm P(A\cap B)\ge0.1$, so the minimum is $0.1$."),
        step("(c)", r"Largest overlap", ["R1","A1"], r"The maximum occurs when $A\subseteq B$, so $\mathrm P(A\cap B)=\mathrm P(A)=0.3$.")],
 final=r"(a) $0.24$ &nbsp; (b) $0.1$ &nbsp; (c) $0.3$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 5.12", difficulty="Hard", pdf_page=9, secondary=["SL 5.7"], parts=[],
 statement=r"Consider the curve with equation $(x^2+y^2)y^2=4x^2$ where $x\ge0$ and $-2<y<2$. Show that the curve has no local maximum or local minimum points for $x>0$.",
 steps=[step("", r"Implicit differentiation", ["(M1)","A1","A1","A1"], r"Expanding, $x^2y^2+y^4=4x^2$: $$2xy^2+2x^2y\frac{dy}{dx}+4y^3\frac{dy}{dx}=8x$$"),
        step("", r"Stationary points need $\frac{dy}{dx}=0$", ["(M1)"], r"$2xy^2=8x$"),
        step("", r"Solve", ["A1"], r"$x=0$ or $y^2=4\Rightarrow y=\pm2$"),
        step("", r"Conclude", ["R1","AG"], r"Since $x>0$ and $-2<y<2$, there are no solutions, so the curve has no local maximum or minimum points for $x>0$.")],
 final=r"Shown.", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=5, subtopic="SL 2.5", difficulty="Hard", pdf_page=10, secondary=["SL 3.7"],
 statement=r"Let $f(x)=\cos(x-k)$, where $0\le x\le a$ and $a,k\in\mathbb{R}^+$.",
 parts=[P("(a)", 2, r"Consider the case where $k=\frac\pi2$. By sketching a suitable graph, or otherwise, find the largest value of $a$ for which the inverse function $f^{-1}$ exists."),
        P("(b)", 1, r"Find the largest value of $a$ for which the inverse function $f^{-1}$ exists in the case where $k=\pi$."),
        P("(c)", 2, r"Find the largest value of $a$ for which the inverse function $f^{-1}$ exists in the case where $\pi<k<2\pi$. Give your answer in terms of $k$.")],
 steps=[step("(a)", r"$\cos\left(x-\frac\pi2\right)=\sin x$", ["A2"], r"$\sin x$ is one-to-one on $\left[0,\frac\pi2\right]$, so $a=\dfrac\pi2$."),
        step("(b)", r"$\cos(x-\pi)=-\cos x$", ["A1"], r"$-\cos x$ is increasing on $[0,\pi]$, so $a=\pi$."),
        step("(c)", r"First turning point", ["(A1)","A1"], r"The graph is a cosine curve with maxima at $x=k+2n\pi$ and minima at $x=k-\pi+2n\pi$. For $\pi<k<2\pi$, the curve is decreasing as it crosses the $y$-axis and its first turning point for $x>0$ is the minimum at $x=k-\pi$, so $a=k-\pi$.")],
 final=r"(a) $\frac\pi2$ &nbsp; (b) $\pi$ &nbsp; (c) $k-\pi$", ms_notes=r"Award A1A0 in (a) for a horizontal line test with an incorrect $a$.")

Q9 = problem(**A, qnum=9, marks=10, subtopic="AHL 5.18", difficulty="Hard", pdf_page=11,
 statement=r"Consider the homogeneous differential equation $\dfrac{dy}{dx}=\dfrac{y^2-2x^2}{xy}$, where $x,y\ne0$. It is given that $y=2$ when $x=1$.",
 parts=[P("(a)", 8, r"By using the substitution $y=vx$, solve the differential equation. Give your answer in the form $y^2=f(x)$."),
        P("(b)", 2, r"The points of zero gradient on the curve $y^2=f(x)$ lie on two straight lines of the form $y=mx$ where $m\in\mathbb{R}$. Find the values of $m$.")],
 steps=[step("(a)", r"Substitute $y=vx$", ["(A1)","(M1)"], r"$\dfrac{dy}{dx}=v+x\dfrac{dv}{dx}$, so $v+x\dfrac{dv}{dx}=\dfrac{v^2x^2-2x^2}{vx^2}=v-\dfrac2v$"),
        step("(a)", r"Separate", ["(A1)","M1"], r"$x\dfrac{dv}{dx}=-\dfrac2v\Rightarrow\displaystyle\int v\,dv=-\int\frac2x\,dx$"),
        step("(a)", r"Integrate", ["A1","A1"], r"$\dfrac{v^2}2=-2\ln x+c\Rightarrow\dfrac{y^2}{2x^2}=-2\ln x+c$"),
        step("(a)", r"Initial condition", ["M1"], r"$x=1$, $y=2$: $2=0+c\Rightarrow c=2$"),
        step("(a)", r"Rearrange", ["A1"], r"$$y^2=4x^2(1-\ln x)$$"),
        step("(b)", r"Set $\frac{dy}{dx}=0$ in the DE", ["(M1)","A1"], r"$y^2=2x^2\Rightarrow y=\pm\sqrt2x$, so $m=\pm\sqrt2$.")],
 final=r"(a) $y^2=4x^2(1-\ln x)$ &nbsp; (b) $m=\pm\sqrt2$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=20, subtopic="SL 3.8", difficulty="Medium", pdf_page=12, secondary=["SL 5.6", "AHL 2.16", "SL 3.6"],
 statement=r"The function $f$ is defined by $f(x)=\cos^2x-3\sin^2x$, $0\le x\le\pi$.",
 parts=[P("(a)", 5, r"Find the roots of the equation $f(x)=0$."),
        P("(b)", 7, r"(i) Find $f'(x)$. (ii) Hence find the coordinates of the points on the graph of $y=f(x)$ where $f'(x)=0$."),
        P("(c)", 4, r"Sketch the graph of $y=|f(x)|$, clearly showing the coordinates of any points where $f'(x)=0$ and any points where the graph meets the coordinate axes."),
        P("(d)", 4, r"Hence or otherwise, solve the inequality $|f(x)|>1$.")],
 steps=[step("(a)", r"Reduce to one trig function", ["(M1)","(A1)"], r"$\cos^2x=3\sin^2x\Rightarrow\tan^2x=\frac13$"),
        step("(a)", r"Solve", ["(A1)","A1","A1"], r"$\tan x=\pm\frac1{\sqrt3}\Rightarrow x=\dfrac\pi6,\ \dfrac{5\pi}6$"),
        step("(b)(i)", r"Chain rule", ["(M1)","A1"], r"$f'(x)=-2\cos x\sin x-6\sin x\cos x=-8\sin x\cos x\ (=-4\sin2x)$"),
        step("(b)(ii)", r"Solve $f'(x)=0$", ["(M1)","(A1)"], r"$\sin x=0$ or $\cos x=0\Rightarrow x=0,\ \frac\pi2,\ \pi$"),
        step("(b)(ii)", r"Coordinates", ["A1","A1","A1"], r"$(0,1)$, $\left(\frac\pi2,-3\right)$, $(\pi,1)$"),
        step("(c)", r"Reflect the negative part in the $x$-axis", ["M1","A1","A1","A1"], r"Endpoints $(0,1)$ and $(\pi,1)$; smooth maximum at $\left(\frac\pi2,3\right)$; sharp points (cusps) on the $x$-axis at $x=\frac\pi6$ and $x=\frac{5\pi}6$."),
        step("(d)", r"Intersections with $y=1$", ["(M1)","(A1)","(A1)"], r"$f(x)=2\cos2x-1$. $|f(x)|=1$ in the interior when $f(x)=-1$: $\cos2x=0\Rightarrow x=\frac\pi4,\frac{3\pi}4$."),
        step("(d)", r"Read off from the graph", ["A1"], r"$$\frac\pi4<x<\frac{3\pi}4$$")],
 final=r"(a) $\frac\pi6,\frac{5\pi}6$ &nbsp; (b) $(0,1)$, $\left(\frac\pi2,-3\right)$, $(\pi,1)$ &nbsp; (d) $\frac\pi4<x<\frac{3\pi}4$", ms_notes=r"In (a), A0 for the final mark for answers in degrees or extra solutions outside the domain.")

Q11 = problem(**B, qnum=11, marks=16, subtopic="SL 1.9", difficulty="Hard", pdf_page=12, secondary=["AHL 1.10", "AHL 2.12"],
 statement=r"Consider a three-digit code $abc$, where each of $a$, $b$ and $c$ is assigned one of the values $1,2,3,4$ or $5$.",
 parts=[P("(a)", 4, r"Find the total number of possible codes (i) assuming that each value can be repeated (for example, $121$ or $444$); (ii) assuming that no value is repeated."),
        P("(b)", 12, r"Let $P(x)=x^3+ax^2+bx+c$, where each of $a$, $b$ and $c$ is assigned one of the values $1,2,3,4$ or $5$, with no value repeated. Consider the case where $P(x)$ has a factor of $(x^2+3x+2)$. (i) Find an expression for $b$ in terms of $a$. (ii) Hence show that the only way to assign the values is $a=4$, $b=5$ and $c=2$. (iii) Express $P(x)$ as a product of linear factors. (iv) Hence or otherwise, sketch the graph of $y=P(x)$, clearly showing the coordinates of any intercepts with the axes.")],
 steps=[step("(a)(i)", r"With repetition", ["(A1)","A1"], r"$5^3=125$"),
        step("(a)(ii)", r"Without repetition", ["(A1)","A1"], r"${}^5P_3=5\times4\times3=60$"),
        step("(b)(i)", r"Factor theorem with $x^2+3x+2=(x+1)(x+2)$", ["(A1)","(M1)","(M1)"], r"$P(-1)=0$: $-1+a-b+c=0$. $P(-2)=0$: $-8+4a-2b+c=0$."),
        step("(b)(i)", r"Eliminate $c$", ["A1","(M1)","A1"], r"Subtracting: $-7+3a-b=0\Rightarrow b=3a-7$"),
        step("(b)(ii)", r"Check the allowed values", ["R1","R1","AG"], r"$c=1-a+b=2a-6$. For $b\in\{1,\dots,5\}$ we need $a=3$ or $4$ (other $a$ give $b\le0$ or $b>5$). $a=3$ gives $b=2$, $c=0$, not allowed. So $a=4$, $b=5$, $c=2$."),
        step("(b)(iii)", r"Factorise", ["A1"], r"$x^3+4x^2+5x+2=(x^2+3x+2)(x+1)=(x+2)(x+1)^2$"),
        step("(b)(iv)", r"Sketch", ["A1","A1","A1"], r"Positive cubic with $y$-intercept $(0,2)$, $x$-intercept $(-2,0)$, a local maximum between $x=-2$ and $x=-1$, and a local minimum touching the axis at $(-1,0)$.")],
 final=r"(a) $125$, $60$ &nbsp; (b)(i) $b=3a-7$ &nbsp; (iii) $(x+2)(x+1)^2$", ms_notes=r"In (b)(i), comparing coefficients in $(x^2+3x+2)(x+d)$ or polynomial division is equivalent.")

Q12 = problem(**B, qnum=12, marks=18, subtopic="AHL 1.15", difficulty="Hard", pdf_page=13, secondary=["AHL 1.13", "SL 3.9"],
 statement=r"Let $z_n$ be the complex number defined as $z_n=(n^2+n+1)+i$ for $n\in\mathbb{N}$. Let $w_n=z_0z_1z_2z_3\dots z_{n-1}z_n$ for $n\in\mathbb{N}$.",
 parts=[P("(a)", 3, r"(i) Find $\arg(z_0)$. (ii) Write down an expression for $\arg(z_n)$ in terms of $n$."),
        P("(b)", 5, r"(i) Show that $\arctan(a)+\arctan(b)=\arctan\left(\dfrac{a+b}{1-ab}\right)$ for $a,b\in\mathbb{R}^+$, $ab<1$. (ii) Hence or otherwise, show that $\arg(w_1)=\arctan(2)$."),
        P("(c)", 10, r"Prove by mathematical induction that $\arg(w_n)=\arctan(n+1)$ for $n\in\mathbb{N}$.")],
 steps=[step("(a)(i)", r"$z_0=1+i$", ["(A1)","A1"], r"$\arg(z_0)=\arctan1=\dfrac\pi4$"),
        step("(a)(ii)", r"General argument", ["A1"], r"$\arg(z_n)=\arctan\left(\dfrac1{n^2+n+1}\right)$"),
        step("(b)(i)", r"Compound angle formula", ["M1","A1","AG"], r"$\tan(\arctan a+\arctan b)=\dfrac{a+b}{1-ab}$, so $\arctan a+\arctan b=\arctan\left(\dfrac{a+b}{1-ab}\right)$"),
        step("(b)(ii)", r"Add arguments", ["M1","(A1)","A1","AG"], r"$\arg(w_1)=\arg(z_0)+\arg(z_1)=\arctan1+\arctan\frac13=\arctan\left(\dfrac{1+\frac13}{1-\frac13}\right)=\arctan2$"),
        step("(c)", r"Base case $n=0$", ["R1"], r"$\arg(w_0)=\arg(z_0)=\arctan1$, which equals $\arctan(0+1)$."),
        step("(c)", r"Assume true for $n=k$", ["M1"], r"$\arg(w_k)=\arctan(k+1)$"),
        step("(c)", r"Consider $n=k+1$", ["(M1)","A1"], r"$\arg(w_{k+1})=\arg(w_k)+\arg(z_{k+1})=\arctan(k+1)+\arctan\left(\dfrac1{k^2+3k+3}\right)$"),
        step("(c)", r"Apply (b)(i)", ["M1","(A1)"], r"$=\arctan\left(\dfrac{(k+1)+\frac1{k^2+3k+3}}{1-\frac{k+1}{k^2+3k+3}}\right)=\arctan\left(\dfrac{(k+1)(k^2+3k+3)+1}{k^2+3k+3-(k+1)}\right)$"),
        step("(c)", r"Simplify", ["A1","A1","A1"], r"$=\arctan\left(\dfrac{k^3+4k^2+6k+4}{k^2+2k+2}\right)=\arctan\left(\dfrac{(k+2)(k^2+2k+2)}{k^2+2k+2}\right)=\arctan(k+2)$"),
        step("(c)", r"Conclude", ["R1"], r"True for $n=0$, and true for $n=k+1$ whenever true for $n=k$, so true for all $n\in\mathbb{N}$ by induction.")],
 final=r"(a) $\frac\pi4$; $\arctan\frac1{n^2+n+1}$", ms_notes=r"Starting the induction at $n=1$ using (b)(ii) is also accepted. The final R1 requires at least four previous marks.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
