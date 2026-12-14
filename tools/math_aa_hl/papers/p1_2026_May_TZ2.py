from common import *
A = dict(year=2026, session="May", paper="P1", tz="TZ2", section="A", calculator=False)
B = dict(year=2026, session="May", paper="P1", tz="TZ2", section="B", calculator=False)
D = "assets/pages/math-aa/2026-May-P1-TZ2_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.4", difficulty="Easy", pdf_page=3, diagrams=[D+"3.png"],
 statement=r"A sector AOB of radius $r$ cm, where $\mathrm{A\hat OB}=1.5$ radians, is shown in the diagram.",
 parts=[P("(a)", 2, r"(i) Find an expression for the length of arc AB in terms of $r$. (ii) Hence, find an expression for the perimeter of sector AOB in terms of $r$."),
        P("(b)", 2, r"Given that the perimeter of the sector AOB is $14$ cm, find the value of $r$."),
        P("(c)", 2, r"Hence, find the area of sector AOB.")],
 steps=[step("(a)", r"Arc and perimeter", ["A1","A1"], r"Arc $=1.5r$; perimeter $=2r+1.5r=3.5r$"),
        step("(b)", r"Solve", ["(M1)","A1"], r"$3.5r=14\Rightarrow r=4$ cm"),
        step("(c)", r"Sector area", ["(M1)","A1"], r"$\frac12\cdot4^2\cdot1.5=12\ \text{cm}^2$")],
 final=r"(a) $1.5r$; $3.5r$ &nbsp; (b) $4$ cm &nbsp; (c) $12\ \text{cm}^2$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 5.11", difficulty="Medium", pdf_page=5, diagrams=[D+"5.png"], secondary=["SL 3.7"],
 statement=r"Consider the function $f(x)=3+\cos bx$ for $0\le x\le2\pi$, where $b\in\mathbb{R}^+$. The points $(0,4)$ and $(2\pi,2)$ are the maximum and minimum points, respectively, on the graph of $y=f(x)$.",
 parts=[P("(a)", 1, r"Show that $b=\frac12$."), P("(b)", 5, r"Find the area enclosed by the graph of $y=f(x)$, the coordinate axes and the line $x=2\pi$.")],
 steps=[step("(a)", r"Half a period is $2\pi$", ["A1","AG"], r"$\dfrac{2\pi}b=4\pi\Rightarrow b=\frac12$"),
        step("(b)", r"Integrate", ["(M1)","A1"], r"$\displaystyle\int_0^{2\pi}\left(3+\cos\tfrac x2\right)dx=\left[3x+2\sin\tfrac x2\right]_0^{2\pi}$"),
        step("(b)", r"Substitute limits", ["(M1)","A1","A1"], r"$(6\pi+2\sin\pi)-0=6\pi$")],
 final=r"(b) $6\pi$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 2.5", difficulty="Medium", pdf_page=6, secondary=["SL 1.7"], parts=[],
 statement=r"The functions $f$ and $g$ are defined by $f(x)=x^2+5x$, $x\in\mathbb{R}$ and $g(x)=e^x-10$, $x\in\mathbb{R}$. Find the value of $x$ for which $(f\circ g)(x)=50$.",
 steps=[step("", r"Form the composite", ["(M1)"], r"$(e^x-10)^2+5(e^x-10)=50$"),
        step("", r"Expand and simplify", ["(M1)","A1"], r"$e^{2x}-15e^x=0$"),
        step("", r"Solve", ["(M1)","(A1)","A1"], r"$e^x(e^x-15)=0\Rightarrow e^x=15\Rightarrow x=\ln15$")],
 final=r"$x=\ln15$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 2.11", difficulty="Medium", pdf_page=7, diagrams=[D+"7.png"], secondary=["AHL 2.12"],
 statement=r"Consider the function $f(x)=x^3+3x^2-2$, where $x\in\mathbb{R}$. The diagram shows part of the curve $y=f(x)$. One root of the equation $f(x)=0$ is $x=-1$.",
 parts=[P("(a)", 4, r"Find the values of the other two roots of the equation $f(x)=0$."), P("(b)", 2, r"Hence, write down the three roots of the equation $f\left(\frac x2\right)=0$.")],
 steps=[step("(a)", r"Factorise using $(x+1)$", ["(M1)","A1"], r"$f(x)=(x+1)(x^2+2x-2)$"),
        step("(a)", r"Solve the quadratic", ["(M1)","A1"], r"$x=-1\pm\sqrt3$"),
        step("(b)", r"Horizontal stretch by factor $2$", ["A1","A1"], r"$x=-2,\ -2\pm2\sqrt3$")],
 final=r"(a) $-1\pm\sqrt3$ &nbsp; (b) $-2,\ -2\pm2\sqrt3$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 1.7", difficulty="Medium", pdf_page=8, secondary=["SL 1.2"],
 statement=r"Consider $\displaystyle\sum_{n=2}^{8}\ln\left(1-\frac1n\right)=\ln\left(1-\frac12\right)+\ln\left(1-\frac13\right)+\dots+\ln\left(1-\frac18\right)$, where $n\in\mathbb{Z}^+$.",
 parts=[P("(a)", 5, r"Show that $\displaystyle\sum_{n=2}^{8}\ln\left(1-\frac1n\right)=-\ln a$, where $a$ is a constant to be determined, $a\in\mathbb{Z}^+$."),
        P("(b)", 1, r"Hence, write down the value of $\displaystyle\sum_{n=2}^{2026}\ln\left(1-\frac1n\right)$.")],
 steps=[step("(a)", r"Simplify each term", ["(A1)"], r"$\ln\frac12+\ln\frac23+\dots+\ln\frac78$"),
        step("(a)", r"Log laws", ["(M1)","(M1)"], r"$\ln\left(\frac12\times\frac23\times\dots\times\frac78\right)$ (telescoping)"),
        step("(a)", r"Cancel", ["(A1)","A1"], r"$=\ln\frac18=-\ln8$, so $a=8$"),
        step("(b)", r"Same pattern", ["A1"], r"$-\ln2026$")],
 final=r"(a) $a=8$ &nbsp; (b) $-\ln2026$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="AHL 1.10", difficulty="Medium", pdf_page=9, parts=[],
 statement=r"A committee of $3$ teachers and $2$ students is to be selected from $5$ teachers and $4$ students. Find the number of possible committees that can be formed, if $2$ particular students cannot be on the committee together.",
 steps=[step("", r"Choose teachers", ["(M1)","(A1)"], r"${}^5C_3=10$"),
        step("", r"Choose students, excluding the forbidden pair", ["(A1)","(A1)"], r"${}^4C_2-1=5$"),
        step("", r"Multiply", ["A1"], r"$10\times5=50$")],
 final=r"$50$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 1.15", difficulty="Medium", pdf_page=10, parts=[],
 statement=r"Prove by mathematical induction that $n^3+5n$ is a multiple of $6$ for $n\in\mathbb{Z}^+$.",
 steps=[step("", r"Base case", ["A1"], r"$n=1$: $1+5=6$, true"),
        step("", r"Assume true for $n=k$", ["M1"], r"$k^3+5k=6p$, $p\in\mathbb{Z}$"),
        step("", r"Consider $n=k+1$", ["M1","A1"], r"$(k+1)^3+5(k+1)=k^3+3k^2+8k+6=(k^3+5k)+3k^2+3k+6$"),
        step("", r"Use the assumption", ["A1","R1"], r"$=6p+6+3k(k+1)$; one of $k$, $k+1$ is even, so $3k(k+1)$ is a multiple of $6$"),
        step("", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb{Z}^+$.")],
 final=r"Proof by induction", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 5.14", difficulty="Medium", pdf_page=11,
 statement=r"A curve $C$ is given by $2y+3xy^2-2x^2+4=0$, for $x\ge\sqrt2$.",
 parts=[P("(a)", 4, r"Find $\dfrac{dy}{dx}$ in terms of $x$ and $y$."),
        P("(b)", 3, r"The point $\mathrm P(2,-1)$ lies on $C$. A particle travels along $C$ such that, at P, the instantaneous rate of change of the $y$-coordinate with respect to time is $-6$ units per second. Find the rate of change of the $x$-coordinate with respect to time at P.")],
 steps=[step("(a)", r"Implicit differentiation", ["(M1)","A1","A1"], r"$2\dfrac{dy}{dx}+3y^2+6xy\dfrac{dy}{dx}-4x=0$"),
        step("(a)", r"Rearrange", ["A1"], r"$\dfrac{dy}{dx}=\dfrac{4x-3y^2}{2+6xy}$"),
        step("(b)", r"Related rates", ["(M1)","(M1)"], r"At P: $\dfrac{dy}{dx}=\dfrac{8-3}{2-12}=-\dfrac12$; $\dfrac{dx}{dt}=\dfrac{dy/dt}{dy/dx}=\dfrac{-6}{-1/2}$"),
        step("(b)", r"Value", ["A1"], r"$12$ units per second")],
 final=r"(a) $\frac{4x-3y^2}{2+6xy}$ &nbsp; (b) $12$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 5.18", difficulty="Medium", pdf_page=12, parts=[],
 statement=r"Solve the differential equation $xy\dfrac{dy}{dx}=1+y^2$, given that $y=0$ when $x=2$. Give your answer in the form $y^2=f(x)$.",
 steps=[step("", r"Separate variables", ["M1"], r"$\displaystyle\int\frac y{1+y^2}\,dy=\int\frac1x\,dx$"),
        step("", r"Integrate", ["A1","A1"], r"$\frac12\ln(1+y^2)=\ln x+c$"),
        step("", r"Initial condition", ["(M1)","(A1)"], r"$0=\ln2+c\Rightarrow c=-\ln2$"),
        step("", r"Rearrange", ["(A1)","A1"], r"$\sqrt{1+y^2}=\dfrac x2\Rightarrow y^2=\dfrac{x^2}4-1$")],
 final=r"$y^2=\dfrac{x^2}4-1$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 5.8", difficulty="Medium", pdf_page=13, diagrams=[D+"13.png"], secondary=["SL 3.5", "SL 3.6"],
 statement=r"A trapezoid ABCD is inscribed in a semicircle centred at O, of radius $2$ cm. The longer parallel side [AD] is along the diameter of the semicircle. The trapezoid is defined by the angle $\theta$, when the radius is rotated anticlockwise (counterclockwise) from the positive $x$-axis, where $0<\theta<\frac\pi2$. The area of the trapezoid can be considered as the sum of the area of three triangles.",
 parts=[P("(a)", 4, r"Find the area of the trapezoid when $\theta=\frac\pi6$."),
        P("(b)", 3, r"Find an expression for the area of the trapezoid $A(\theta)$, in terms of $\theta$. Give your answer in the form $a\sin\theta+b\sin2\theta$, where $a,b\in\mathbb{Z}^+$."),
        P("(c)", 6, r"(i) Find $A'(\theta)$. (ii) Hence, find the maximum possible area of the trapezoid."),
        P("(d)", 2, r"Consider the case when $\theta$ approaches $\frac\pi2$. (i) Describe the effect on the shape of ABCD. (ii) The area of ABCD approaches the value $k$. Find the value of $k$.")],
 steps=[step("(a)", r"Three triangles", ["(M1)","(A1)","(A1)"], r"$2\times\frac12\cdot2^2\sin\frac\pi6+\frac12\cdot2^2\sin\frac{2\pi}3=4\cdot\frac12+2\cdot\frac{\sqrt3}2$"),
        step("(a)", r"Area", ["A1"], r"$2+\sqrt3\ \text{cm}^2$"),
        step("(b)", r"General angle", ["M1","A1","A1"], r"$A(\theta)=2\cdot\frac12\cdot4\sin\theta+\frac12\cdot4\sin(\pi-2\theta)=4\sin\theta+2\sin2\theta$"),
        step("(c)(i)", r"Differentiate", ["A1","A1"], r"$A'(\theta)=4\cos\theta+4\cos2\theta$"),
        step("(c)(ii)", r"Set to zero", ["M1","M1"], r"$4\cos\theta+4(2\cos^2\theta-1)=0\Rightarrow(\cos\theta+1)(2\cos\theta-1)=0$"),
        step("(c)(ii)", r"Maximum", ["A1","A1"], r"$\theta=\frac\pi3$: $A_{\max}=4\cdot\frac{\sqrt3}2+2\cdot\frac{\sqrt3}2=3\sqrt3$"),
        step("(d)", r"Limit", ["A1","A1"], r"B and C meet at the top of the semicircle, so ABCD becomes a triangle; $k=4\sin\frac\pi2+2\sin\pi=4$")],
 final=r"(a) $2+\sqrt3$ &nbsp; (b) $4\sin\theta+2\sin2\theta$ &nbsp; (c) $3\sqrt3$ &nbsp; (d) $k=4$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=17, subtopic="AHL 1.11", difficulty="Hard", pdf_page=14, secondary=["AHL 1.10", "SL 5.11", "AHL 5.16"],
 statement=r"Consider the function $f(x)=\dfrac{-x-7}{x^2+4x+3}$, where $x\in\mathbb{R}$, $x\ne-3$, $x\ne-1$. The value of $\ln\frac92$ correct to three significant figures is $1.50$.",
 parts=[P("(a)", 3, r"Use partial fractions to show that $f(x)$ can be expressed as $\dfrac2{3+x}-\dfrac3{1+x}$."),
        P("(b)", 5, r"Show that the area of the region enclosed by the graph of $y=f(x)$, the $x$-axis and the lines $x=0$ and $x=1$ is $\ln\frac92$."),
        P("(c)", 4, r"Show that the binomial expansion of $f(x)$ up to and including the $x^2$ term is $-\frac73+\frac{25}9x-\frac{79}{27}x^2$."),
        P("(d)", 3, r"(i) Use the result from part (c) to find an approximation of $\displaystyle\int_0^1f(x)\,dx$. (ii) Hence, write down the area enclosed by the $x$-axis, the graph of $y=-\frac73+\frac{25}9x-\frac{79}{27}x^2$ and the lines $x=0$ and $x=1$."),
        P("(e)", 2, r"Determine whether the binomial expansion approximation is an underestimate or an overestimate of the area found in part (b). Justify your answer.")],
 steps=[step("(a)", r"Set up and compare", ["M1","(M1)","A1","AG"], r"$-x-7\equiv A(1+x)+B(3+x)$: $x=-1\Rightarrow B=-3$; $x=-3\Rightarrow A=2$"),
        step("(b)", r"Integrate", ["(M1)","A1"], r"$\left[2\ln(3+x)-3\ln(1+x)\right]_0^1$"),
        step("(b)", r"Evaluate", ["(M1)","A1"], r"$(2\ln4-3\ln2)-2\ln3=\ln\frac{16}{8\cdot9}=\ln\frac29$"),
        step("(b)", r"Region lies below the axis", ["R1","AG"], r"Area $=-\ln\frac29=\ln\frac92$"),
        step("(c)", r"Expand each fraction", ["(M1)","A1","A1"], r"$\frac23\left(1+\frac x3\right)^{-1}=\frac23-\frac29x+\frac2{27}x^2$; $\ 3(1+x)^{-1}=3-3x+3x^2$"),
        step("(c)", r"Subtract", ["A1","AG"], r"$-\frac73+\frac{25}9x-\frac{79}{27}x^2$"),
        step("(d)(i)", r"Integrate the polynomial", ["(M1)","A1"], r"$\left[-\frac73x+\frac{25}{18}x^2-\frac{79}{81}x^3\right]_0^1=-\dfrac{311}{162}$"),
        step("(d)(ii)", r"Area", ["A1"], r"$\dfrac{311}{162}$"),
        step("(e)", r"Compare", ["M1","A1"], r"$\dfrac{311}{162}\approx1.92>1.50$, so it is an overestimate.")],
 final=r"(d) $-\frac{311}{162}$; $\frac{311}{162}$ &nbsp; (e) overestimate", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=22, subtopic="AHL 1.14", difficulty="Hard", pdf_page=15, secondary=["AHL 1.12", "AHL 1.13", "AHL 2.12"],
 statement=r"Consider the quadratic polynomial $Q(z)=z^2-2\sqrt3z+4$, where $z\in\mathbb{C}$. Now consider the polynomial $P(z)=z^6+64$, where $z\in\mathbb{C}$.",
 parts=[P("(a)", 6, r"Find the roots of $Q(z)=0$, (i) in Cartesian form; (ii) in modulus-argument form."),
        P("(b)", 5, r"Solve $P(z)=0$. Give your answers in modulus-argument form."),
        P("(c)", 2, r"Plot the roots of the equation $P(z)=0$ on an Argand diagram. Clearly label each root $z_1,z_2,\dots,z_6$, where $z_2$ is the root located on the positive imaginary axis."),
        P("(d)", 2, r"Verify that $z^2+4$ is a factor of $P(z)$."),
        P("(e)", 4, r"The polynomial $P(z)$ can be written as the product of three quadratic factors with real coefficients. Find the other two quadratic factors of $P(z)$."),
        P("(f)", 3, r"Line segments are drawn from $z_2$ to each of the other roots. Find the sum of the lengths of these line segments.")],
 steps=[step("(a)(i)", r"Quadratic formula", ["(M1)","A1","A1"], r"$z=\dfrac{2\sqrt3\pm\sqrt{-4}}2=\sqrt3\pm i$"),
        step("(a)(ii)", r"Modulus and argument", ["(M1)","A1","A1"], r"$|z|=2$, $\arg z=\pm\frac\pi6$: $z=2\operatorname{cis}\left(\pm\frac\pi6\right)$"),
        step("(b)", r"De Moivre", ["(M1)","(A1)","(M1)"], r"$z^6=64\operatorname{cis}\pi\Rightarrow z=2\operatorname{cis}\left(\frac\pi6+\frac{k\pi}3\right)$"),
        step("(b)", r"Roots", ["A1","A1"], r"$2\operatorname{cis}\frac\pi6,\ 2\operatorname{cis}\frac\pi2,\ 2\operatorname{cis}\frac{5\pi}6,\ 2\operatorname{cis}\left(-\frac{5\pi}6\right),\ 2\operatorname{cis}\left(-\frac\pi2\right),\ 2\operatorname{cis}\left(-\frac\pi6\right)$"),
        step("(c)", r"Argand diagram", ["A1","A1"], r"Six points on the circle of radius $2$, separated by $\frac\pi3$, with $z_2=2i$."),
        step("(d)", r"Substitute $z^2=-4$", ["M1","R1"], r"$(-4)^3+64=0$, so $z^2+4$ is a factor"),
        step("(e)", r"Conjugate pairs", ["(M1)","(M1)"], r"Pair $\sqrt3\pm i$ and $-\sqrt3\pm i$"),
        step("(e)", r"Factors", ["A1","A1"], r"$z^2-2\sqrt3z+4$ and $z^2+2\sqrt3z+4$"),
        step("(f)", r"Chord lengths from $2i$", ["(M1)","A1"], r"Two at angle $\frac\pi3$ (length $2$), two at $\frac{2\pi}3$ (length $2\sqrt3$), one opposite (length $4$)"),
        step("(f)", r"Sum", ["A1"], r"$4+2+2+2\sqrt3+2\sqrt3=8+4\sqrt3$")],
 final=r"(a) $\sqrt3\pm i=2\operatorname{cis}(\pm\frac\pi6)$ &nbsp; (e) $z^2\pm2\sqrt3z+4$ &nbsp; (f) $8+4\sqrt3$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
