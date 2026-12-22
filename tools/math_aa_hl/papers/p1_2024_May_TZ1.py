from common import *
A = dict(year=2024, session="May", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2024, session="May", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2024-May-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 4.3", difficulty="Easy", pdf_page=3,
 statement=r"Claire rolls a six-sided die $16$ times. The scores $1,2,3,4,5,6$ occur with frequencies $p,q,4,2,0,3$ respectively. It is given that the mean score is $3$.",
 parts=[P("(a)", 5, r"Find the value of $p$ and the value of $q$."),
        P("(b)", 1, r"Each of Claire's scores is multiplied by $10$ in order to determine the final score for a game she is playing. Write down the mean final score.")],
 steps=[step("(a)", r"Sum of frequencies", ["(M1)","A1"], r"$p+q+4+2+0+3=16\Rightarrow p+q=7$"),
        step("(a)", r"Mean", ["A1"], r"$\dfrac{p+2q+12+8+18}{16}=3\Rightarrow p+2q=10$"),
        step("(a)", r"Solve", ["(M1)","A1"], r"$q=3$, $p=4$"),
        step("(b)", r"Scaling", ["A1"], r"$30$")],
 final=r"(a) $p=4$, $q=3$ &nbsp; (b) $30$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 1.5", difficulty="Easy", pdf_page=4, secondary=["SL 1.7"],
 statement=r"It is given that $\log_{10}a=\frac13$, where $a>0$. Find the value of",
 parts=[P("(a)", 2, r"$\log_{10}\left(\dfrac1a\right)$;"), P("(b)", 3, r"$\log_{1000}a$.")],
 steps=[step("(a)", r"Log of a reciprocal", ["(A1)","A1"], r"$\log_{10}\frac1a=-\log_{10}a=-\frac13$"),
        step("(b)", r"Change of base", ["(A1)","(A1)","A1"], r"$\log_{1000}a=\dfrac{\log_{10}a}{\log_{10}1000}=\dfrac{1/3}3=\dfrac19$")],
 final=r"(a) $-\frac13$ &nbsp; (b) $\frac19$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=8, subtopic="SL 3.4", difficulty="Medium", pdf_page=5, diagrams=[D+"5.png"], secondary=["SL 2.7"],
 statement=r"Points A and B lie on the circumference of a circle of radius $r$ cm with centre O. The sector OAB is shown in the diagram; angle $\mathrm A\hat{\mathrm O}\mathrm B=\theta$, measured in radians. The perimeter of the sector is $10$ cm and the area of the sector is $6.25\ \text{cm}^2$.",
 parts=[P("(a)", 4, r"Show that $4r^2-20r+25=0$."), P("(b)", 4, r"Hence, or otherwise, find the value of $r$ and the value of $\theta$.")],
 steps=[step("(a)", r"Two equations", ["A1","A1"], r"$2r+r\theta=10$ and $\frac12r^2\theta=6.25$"),
        step("(a)", r"Eliminate $\theta$", ["M1","A1","AG"], r"$r\theta=10-2r\Rightarrow\frac12r(10-2r)=6.25\Rightarrow5r-r^2=6.25\Rightarrow4r^2-20r+25=0$"),
        step("(b)", r"Solve", ["(M1)","A1"], r"$(2r-5)^2=0\Rightarrow r=\frac52$"),
        step("(b)", r"Find $\theta$", ["(M1)","A1"], r"$\theta=\dfrac{10-5}{5/2}=2$")],
 final=r"(b) $r=\frac52$, $\theta=2$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 5.11", difficulty="Medium", pdf_page=6, diagrams=[D+"6.png"], secondary=["SL 3.8"],
 statement=r"Consider the functions $f(x)=\cos x$ and $g(x)=\sin2x$, where $0\le x\le\pi$. The graph of $f$ intersects the graph of $g$ at the point A, the point $\mathrm B\left(\frac\pi2,0\right)$ and the point C. The shaded region R is enclosed by the graphs of $f$ and $g$ between B and C.",
 parts=[P("(a)", 3, r"Find the $x$-coordinate of point A and the $x$-coordinate of point C."), P("(b)", 4, r"Find the area of R.")],
 steps=[step("(a)", r"Equate", ["(M1)","(A1)"], r"$\cos x=2\sin x\cos x$; away from $\cos x=0$, $\sin x=\frac12$"),
        step("(a)", r"Solutions", ["A1"], r"A: $x=\frac\pi6$; C: $x=\frac{5\pi}6$"),
        step("(b)", r"Integrate $f-g$ (with $f\ge g$ on the interval)", ["(M1)","A1"], r"$\displaystyle\int_{\pi/2}^{5\pi/6}(\cos x-\sin2x)\,dx=\left[\sin x+\tfrac12\cos2x\right]_{\pi/2}^{5\pi/6}$"),
        step("(b)", r"Evaluate", ["M1","A1"], r"$\left(\frac12+\frac14\right)-\left(1-\frac12\right)=\frac14$")],
 final=r"(a) $\frac\pi6$, $\frac{5\pi}6$ &nbsp; (b) $\frac14$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 1.3", difficulty="Medium", pdf_page=7,
 statement=r"Consider a geometric sequence with first term $1$ and common ratio $10$. $S_n$ is the sum of the first $n$ terms of the sequence.",
 parts=[P("(a)", 1, r"Find an expression for $S_n$ in the form $\dfrac{a^n-1}b$, where $a,b\in\mathbb{Z}^+$."),
        P("(b)", 4, r"Hence, show that $S_1+S_2+S_3+\dots+S_n=\dfrac{10(10^n-1)-9n}{81}$.")],
 steps=[step("(a)", r"Geometric sum", ["A1"], r"$S_n=\dfrac{10^n-1}9$"),
        step("(b)", r"Write the sum", ["(A1)","M1"], r"$\displaystyle\sum_{i=1}^n\frac{10^i-1}9=\frac19\left(\sum_{i=1}^n10^i-n\right)$"),
        step("(b)", r"Geometric series of powers of $10$", ["A1","A1","AG"], r"$\displaystyle\sum_{i=1}^n10^i=\frac{10(10^n-1)}9$, so the total is $\dfrac19\left(\dfrac{10(10^n-1)}9-n\right)=\dfrac{10(10^n-1)-9n}{81}$")],
 final=r"(a) $\dfrac{10^n-1}9$", ms_notes=r"A proof by induction is also accepted for (b).")

Q6 = problem(**A, qnum=6, marks=6, subtopic="SL 5.11", difficulty="Medium", pdf_page=8, diagrams=[D+"8.png"], secondary=["AHL 5.17", "AHL 5.16"], parts=[],
 statement=r"The function $f$ is defined as $f(x)=\sqrt{x\sin(x^2)}$, where $0\le x\le\sqrt\pi$. Consider the shaded region R enclosed by the graph of $f$, the $x$-axis and the line $x=\frac{\sqrt\pi}2$. The region R is rotated by $2\pi$ radians about the $x$-axis to form a solid. Show that the volume of the solid is $\dfrac{\pi(2-\sqrt2)}4$.",
 steps=[step("", r"Volume of revolution", ["M1","A1"], r"$V=\pi\displaystyle\int_0^{\sqrt\pi/2}x\sin(x^2)\,dx$"),
        step("", r"Substitute $u=x^2$", ["M1","A1"], r"$=\dfrac\pi2\displaystyle\int_0^{\pi/4}\sin u\,du=\dfrac\pi2\Big[-\cos u\Big]_0^{\pi/4}$"),
        step("", r"Evaluate", ["(A1)","A1","AG"], r"$=\dfrac\pi2\left(1-\dfrac{\sqrt2}2\right)=\dfrac{\pi(2-\sqrt2)}4$")],
 final=r"Shown.", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 1.15", difficulty="Medium", pdf_page=9, secondary=["SL 1.9"], parts=[],
 statement=r"Using mathematical induction and the definition ${}^nC_r=\dfrac{n!}{r!(n-r)!}$, prove that $\displaystyle\sum_{r=1}^n{}^rC_1={}^{n+1}C_2$ for all $n\in\mathbb{Z}^+$.",
 steps=[step("", r"Base case", ["R1"], r"$n=1$: LHS ${}^1C_1=1$, RHS ${}^2C_2=1$."),
        step("", r"Assume true for $n=k$", ["M1"], r"$\displaystyle\sum_{r=1}^k{}^rC_1={}^{k+1}C_2$"),
        step("", r"Consider $n=k+1$", ["(M1)","A1"], r"$\displaystyle\sum_{r=1}^{k+1}{}^rC_1={}^{k+1}C_2+{}^{k+1}C_1=\frac{(k+1)k}2+(k+1)$"),
        step("", r"Simplify", ["M1","A1"], r"$=\dfrac{(k+1)(k+2)}2=\dfrac{(k+2)!}{2!\,k!}={}^{k+2}C_2$"),
        step("", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb{Z}^+$.")],
 final=r"Proof by induction.", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 5.19", difficulty="Medium", pdf_page=10,
 parts=[P("(a)", 5, r"Find the first two non-zero terms in the Maclaurin series of (i) $\sin(x^2)$; (ii) $\sin^2(x^2)$."),
        P("(b)", 2, r"Hence, or otherwise, find the first two non-zero terms in the Maclaurin series of $4x\sin(x^2)\cos(x^2)$.")],
 statement="",
 steps=[step("(a)(i)", r"Substitute $x^2$", ["A1","A1"], r"$\sin(x^2)=x^2-\dfrac{x^6}6+\dots$"),
        step("(a)(ii)", r"Square", ["(M1)","A1","A1"], r"$\left(x^2-\dfrac{x^6}6\right)^2=x^4-\dfrac{x^8}3+\dots$"),
        step("(b)", r"Differentiate (a)(ii)", ["(M1)","A1"], r"$\dfrac d{dx}\sin^2(x^2)=4x\sin(x^2)\cos(x^2)$, so the series is $4x^3-\dfrac{8x^7}3+\dots$")],
 final=r"(a) $x^2-\frac{x^6}6$; $x^4-\frac{x^8}3$ &nbsp; (b) $4x^3-\frac{8x^7}3$", ms_notes=r"In (b), $2x\sin(2x^2)$ expanded directly is also valid.")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 2.16", difficulty="Medium", pdf_page=11, diagrams=[D+"11.png"], secondary=["SL 2.10", "SL 5.5"],
 statement=r"The graph of $y=f(|x|)$ for $-6\le x\le6$ is shown in the diagram. It is given that $f$ is an odd function, and that $\displaystyle\int_0^4f(|x|)\,dx=1.6$.",
 parts=[P("(a)", 2, r"Sketch the graph of $y=\big|f(|x|)\big|$ for $-6\le x\le6$."),
        P("(b)", 2, r"Sketch the graph of $y=f(x)$ for $-6\le x\le6$."),
        P("(c)", 2, r"Write down the value of (i) $\displaystyle\int_{-4}^0f(x)\,dx$; (ii) $\displaystyle\int_{-4}^4\big(f(|x|)+f(x)\big)\,dx$.")],
 steps=[step("(a)", r"Reflect negative parts in the $x$-axis", ["(M1)","A1"], r"The parts below the axis (near the origin and beyond the outer $x$-intercepts) are reflected upward, giving sharp points (cusps) at each $x$-intercept."),
        step("(b)", r"Odd function: rotate the right half by $180^\circ$ about O", ["A1","A1"], r"For $x\ge0$ keep the given graph; for $x<0$ use $f(x)=-f(-x)$, so the left half is the right half rotated about the origin."),
        step("(c)(i)", r"Odd symmetry", ["A1"], r"$\displaystyle\int_{-4}^0f(x)\,dx=-\int_0^4f(x)\,dx=-1.6$"),
        step("(c)(ii)", r"Add", ["A1"], r"$\displaystyle\int_{-4}^4f(|x|)dx=2(1.6)=3.2$ and $\displaystyle\int_{-4}^4f(x)dx=0$, so the total is $3.2$.")],
 final=r"(c) $-1.6$; $3.2$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 2.8", difficulty="Medium", pdf_page=12, secondary=["SL 2.6", "AHL 2.12", "SL 2.4"],
 statement=r"Consider the function $f(x)=\dfrac{4x+2}{x-2}$, $x\ne2$. Consider also the function $g(x)=x^2+bx+c$. The graph of $g$ has an axis of symmetry at $x=2$. The two roots of $g(x)=0$ are $-\frac12$ and $p$, where $p\in\mathbb{Q}$.",
 parts=[P("(a)", 5, r"Sketch the graph of $y=f(x)$. On your sketch, indicate the values of any axis intercepts and label any asymptotes with their equations."),
        P("(b)", 1, r"Write down the range of $f$."), P("(c)", 1, r"Show that $p=\frac92$."),
        P("(d)", 3, r"Find the value of $b$ and the value of $c$."),
        P("(e)", 2, r"Find the $y$-coordinate of the vertex of the graph of $y=g(x)$."),
        P("(f)", 4, r"Find the product of the solutions of the equation $f(x)=g(x)$.")],
 steps=[step("(a)", r"Asymptotes and intercepts", ["A1","A1","A1","A1","A1"], r"Vertical asymptote $x=2$, horizontal asymptote $y=4$; intercepts $x=-\frac12$ and $y=-1$; two branches in opposite quadrants formed by the asymptotes."),
        step("(b)", r"Range", ["A1"], r"$y\ne4$"),
        step("(c)", r"Symmetry about $x=2$", ["A1","AG"], r"$2+\left(2-\left(-\frac12\right)\right)=\frac92$"),
        step("(d)", r"Expand", ["(M1)","A1","A1"], r"$\left(x+\frac12\right)\left(x-\frac92\right)=x^2-4x-\frac94$, so $b=-4$, $c=-\frac94$"),
        step("(e)", r"Vertex at $x=2$", ["(M1)","A1"], r"$g(2)=4-8-\frac94=-\frac{25}4$"),
        step("(f)", r"Form a cubic", ["(M1)","(A1)","(A1)"], r"$4x+2=(x-2)\left(x^2-4x-\frac94\right)\Rightarrow x^3-6x^2+\frac{7}{4}x+\frac52=0$"),
        step("(f)", r"Product of roots $=-\frac{d}{a}$", ["A1"], r"$-\frac52$")],
 final=r"(b) $y\ne4$ &nbsp; (d) $b=-4$, $c=-\frac94$ &nbsp; (e) $-\frac{25}4$ &nbsp; (f) $-\frac52$", ms_notes=r"In (f), alternatively note $x=-\frac12$ is a common solution and the remaining quadratic has product of roots $5$.")

Q11 = problem(**B, qnum=11, marks=17, subtopic="AHL 2.12", difficulty="Hard", pdf_page=12, secondary=["AHL 1.11", "AHL 5.16", "AHL 5.13"],
 statement=r"Consider the polynomial $P(x)=3x^3+5x^2+x-1$, and the polynomial $Q(x)=(x+1)(2x+1)$.",
 parts=[P("(a)", 2, r"Show that $(x+1)$ is a factor of $P(x)$."),
        P("(b)", 3, r"Hence, express $P(x)$ as a product of three linear factors."),
        P("(c)", 3, r"Express $\dfrac1{Q(x)}$ in the form $\dfrac A{x+1}+\dfrac B{2x+1}$, where $A,B\in\mathbb{Z}$."),
        P("(d)", 2, r"Hence, or otherwise, show that $\dfrac1{(x+1)Q(x)}\equiv\dfrac4{2x+1}-\dfrac2{x+1}-\dfrac1{(x+1)^2}$."),
        P("(e)", 4, r"Hence, find $\displaystyle\int\frac1{(x+1)^2(2x+1)}\,dx$."),
        P("(f)", 3, r"Consider the function $f(x)=\dfrac{P(x)}{(x+1)Q(x)}$, where $x\ne-1$, $x\ne-\frac12$. Find (i) $\displaystyle\lim_{x\to-1}f(x)$; (ii) $\displaystyle\lim_{x\to\infty}f(x)$.")],
 steps=[step("(a)", r"Factor theorem", ["M1","A1"], r"$P(-1)=-3+5-1-1=0$"),
        step("(b)", r"Divide and factorise", ["(M1)","(A1)","A1"], r"$P(x)=(x+1)(3x^2+2x-1)=(x+1)^2(3x-1)$"),
        step("(c)", r"Partial fractions", ["(M1)","A1","A1"], r"$1\equiv A(2x+1)+B(x+1)$: $x=-1\Rightarrow A=-1$, $x=-\frac12\Rightarrow B=2$. So $\dfrac1{Q(x)}=-\dfrac1{x+1}+\dfrac2{2x+1}$."),
        step("(d)", r"Divide by $(x+1)$ and reuse (c)", ["(A1)","A1","AG"], r"$\dfrac1{(x+1)Q(x)}=-\dfrac1{(x+1)^2}+\dfrac2{(x+1)(2x+1)}=-\dfrac1{(x+1)^2}+2\left(-\dfrac1{x+1}+\dfrac2{2x+1}\right)$"),
        step("(e)", r"Integrate term by term", ["(M1)","A1","A1","A1"], r"$2\ln|2x+1|-2\ln|x+1|+\dfrac1{x+1}+c$"),
        step("(f)(i)", r"Cancel factors", ["(M1)","A1"], r"$f(x)=\dfrac{(x+1)^2(3x-1)}{(x+1)^2(2x+1)}=\dfrac{3x-1}{2x+1}\to\dfrac{-4}{-1}=4$"),
        step("(f)(ii)", r"Leading coefficients", ["A1"], r"$\dfrac32$")],
 final=r"(b) $(x+1)^2(3x-1)$ &nbsp; (c) $A=-1$, $B=2$ &nbsp; (e) $2\ln|2x+1|-2\ln|x+1|+\frac1{x+1}+c$ &nbsp; (f) $4$; $\frac32$", ms_notes=r"Condone the absence of $+c$ in (e).")

Q12 = problem(**B, qnum=12, marks=20, subtopic="AHL 1.14", difficulty="Hard", pdf_page=13, secondary=["AHL 1.13", "AHL 1.12"],
 statement=r"Consider $\varphi=(a+bi)^3$, where $a,b\in\mathbb{R}$. The roots of the equation $z^3=-8$ are $u$, $v$ and $w$, where $u=1+\sqrt3i$ and $v\in\mathbb{R}$. On an Argand diagram, $u$, $v$ and $w$ are represented by the points U, V and W.",
 parts=[P("(a)", 3, r"In terms of $a$ and $b$, find (i) the real part of $\varphi$; (ii) the imaginary part of $\varphi$."),
        P("(b)", 2, r"Hence, or otherwise, show that $(1+\sqrt3i)^3=-8$."),
        P("(c)", 2, r"Write down $v$ and $w$, giving your answers in Cartesian form."),
        P("(d)", 3, r"Find the area of the triangle UVW."),
        P("(e)", 4, r"Each of U, V and W is rotated anticlockwise about $0$ through an angle of $\frac\pi4$ to form U$'$, V$'$, W$'$, representing $u'$, $v'$, $w'$. Find $u'$, $v'$ and $w'$, giving your answers in the form $re^{i\theta}$, where $-\pi<\theta\le\pi$."),
        P("(f)", 3, r"Given that $u'$, $v'$ and $w'$ are the solutions of $z^3=c+di$, where $c,d\in\mathbb{R}$, find the value of $c$ and the value of $d$."),
        P("(g)", 3, r"It is given that $u,v,w,u',v'$ and $w'$ are all solutions of $z^n=\alpha$ for some $\alpha\in\mathbb{R}$, where $n\in\mathbb{Z}^+$. Find the smallest positive value of $n$.")],
 steps=[step("(a)", r"Expand", ["(M1)","A1","A1"], r"$(a+bi)^3=a^3+3a^2bi-3ab^2-b^3i$: real part $a^3-3ab^2$, imaginary part $3a^2b-b^3$"),
        step("(b)", r"Substitute $a=1$, $b=\sqrt3$", ["M1","A1","AG"], r"Real: $1-9=-8$; imaginary: $3\sqrt3-3\sqrt3=0$"),
        step("(c)", r"Other roots", ["A1","A1"], r"$v=-2$, $w=1-\sqrt3i$"),
        step("(d)", r"Base and height", ["(A1)","(M1)","A1"], r"Base UW $=2\sqrt3$, height $=1-(-2)=3$: area $=\frac12(2\sqrt3)(3)=3\sqrt3$"),
        step("(e)", r"Add $\frac\pi4$ to each argument", ["(M1)","A1","A1","A1"], r"$u'=2e^{\frac{7\pi}{12}i}$, $v'=2e^{-\frac{3\pi}4i}$, $w'=2e^{-\frac\pi{12}i}$"),
        step("(f)", r"Cube one root", ["(M1)","(A1)","A1"], r"$(w')^3=8e^{-\frac\pi4i}=8\left(\frac1{\sqrt2}-\frac1{\sqrt2}i\right)=4\sqrt2-4\sqrt2i$, so $c=4\sqrt2$, $d=-4\sqrt2$"),
        step("(g)", r"Arguments in degrees", ["(M1)","(A1)"], r"$-135^\circ,-60^\circ,-15^\circ,60^\circ,105^\circ,180^\circ$: consecutive gaps of $45^\circ$ and $75^\circ$, so roots of $z^n=\alpha$ must be spaced by a divisor of $15^\circ$."),
        step("(g)", r"Smallest $n$", ["A1"], r"$\dfrac{360^\circ}n\mid15^\circ\Rightarrow n$ is a multiple of $24$; $n=24$ works since $(-2)^{24}$ is real. So $n=24$.")],
 final=r"(c) $v=-2$, $w=1-\sqrt3i$ &nbsp; (d) $3\sqrt3$ &nbsp; (f) $c=4\sqrt2$, $d=-4\sqrt2$ &nbsp; (g) $24$", ms_notes=r"In (g), $n=12$ fails because $12\theta$ is not a multiple of $2\pi$ for all six roots (e.g. $-9\pi,-4\pi,\dots$).")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
