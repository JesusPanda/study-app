from common import *
A = dict(year=2025, session="Nov", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2025, session="Nov", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2025-Nov-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 1.2", difficulty="Easy", pdf_page=3,
 statement=r"The $1$st and $5$th terms of an arithmetic sequence are $36$ and $12$ respectively.",
 parts=[P("(a)", 4, r"Find the $13$th term of this arithmetic sequence."),
        P("(b)", 2, r"The sum of the first $n$ terms of this arithmetic sequence is zero. Find the value of $n$.")],
 steps=[step("(a)", r"Common difference", ["(M1)","(A1)"], r"$12=36+4d\Rightarrow d=-6$"),
        step("(a)", r"Term formula", ["(M1)","A1"], r"$u_{13}=36+12(-6)=-36$"),
        step("(b)", r"Set $S_n=0$", ["(M1)","A1"], r"$\frac n2\left(72+(n-1)(-6)\right)=0\Rightarrow78-6n=0\Rightarrow n=13$")],
 final=r"(a) $-36$ &nbsp; (b) $n=13$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 1.7", difficulty="Medium", pdf_page=4, secondary=["SL 1.5"],
 statement=r"",
 parts=[P("(a)", 2, r"Given that $x>7$, show that $\dfrac x{x^2-8x+7}\times\dfrac{x^2-1}{x+1}\equiv\dfrac x{x-7}$."),
        P("(b)", 4, r"Hence, or otherwise, solve $\log_2\left[x(x^2-1)\right]-1=\log_2\left[(x^2-8x+7)(x+1)\right]$.")],
 steps=[step("(a)", r"Factorise", ["M1","A1","AG"], r"$\dfrac x{(x-7)(x-1)}\times\dfrac{(x-1)(x+1)}{x+1}=\dfrac x{x-7}$"),
        step("(b)", r"Combine logarithms", ["M1","A1"], r"$\log_2\left[\dfrac{x(x^2-1)}{(x^2-8x+7)(x+1)}\right]=1\Rightarrow\log_2\dfrac x{x-7}=1$"),
        step("(b)", r"Remove logs and solve", ["M1","A1"], r"$\dfrac x{x-7}=2\Rightarrow x=14$")],
 final=r"(b) $x=14$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 5.11", difficulty="Easy", pdf_page=5, diagrams=[D+"5.png", D+"5b.png"], secondary=["SL 2.6"],
 statement=r"A line with equation $y=-3x+9$ intersects the axes at the points $\mathrm P(0,9)$ and $\mathrm Q(3,0)$. A parabola of the form $y=ax^2+c$, where $a,c\in\mathbb{Z}$, also passes through the points P and Q.",
 parts=[P("(a)", 3, r"(i) Write down the value of $c$. (ii) Find the value of $a$."),
        P("(b)", 4, r"The region enclosed by the line and the parabola is shaded in the second diagram. Find the area of the shaded region.")],
 steps=[step("(a)(i)", r"$y$-intercept", ["A1"], r"$c=9$"),
        step("(a)(ii)", r"Substitute Q", ["(M1)","A1"], r"$9a+9=0\Rightarrow a=-1$"),
        step("(b)", r"Area between curves", ["(M1)","(A1)"], r"$\displaystyle\int_0^3\left((9-x^2)-(9-3x)\right)dx=\int_0^3\left(3x-x^2\right)dx=\left[\tfrac32x^2-\tfrac13x^3\right]_0^3$"),
        step("(b)", r"Evaluate", ["(M1)","A1"], r"$\dfrac{27}2-9=\dfrac92$")],
 final=r"(a) $c=9$, $a=-1$ &nbsp; (b) $\frac92$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=8, subtopic="SL 2.6", difficulty="Medium", pdf_page=7,
 statement=r"For $x\in\mathbb{R}$, the functions $f$ and $g$ are defined by $f(x)=-x^2+4x+p$ and $g(x)=x^2+qx-1$, where $p$ and $q$ are non-zero constants. The graph of $y=f(x)$ has a vertex at A and the graph of $y=g(x)$ has a vertex at B. Points A and B both lie on the line $y=2x-1$.",
 parts=[P("(a)", 3, r"Show that $p=-1$."), P("(b)", 5, r"Find the value of $q$.")],
 steps=[step("(a)", r"Vertex of $f$", ["(A1)","(M1)"], r"$x_{\mathrm A}=2$, and on the line $y=2(2)-1=3$"),
        step("(a)", r"Substitute", ["A1","AG"], r"$3=-4+8+p\Rightarrow p=-1$"),
        step("(b)", r"Vertex of $g$", ["(A1)"], r"$x_{\mathrm B}=-\dfrac q2$, $y_{\mathrm B}=-\dfrac{q^2}4-1$"),
        step("(b)", r"B lies on the line", ["(M1)","(M1)","(A1)"], r"$-\dfrac{q^2}4-1=2\left(-\dfrac q2\right)-1\Rightarrow q^2-4q=0$"),
        step("(b)", r"Solve", ["A1"], r"$q=4$ (since $q\ne0$)")],
 final=r"(b) $q=4$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="AHL 5.19", difficulty="Medium", pdf_page=8, secondary=["SL 1.4"],
 statement=r"The first four terms of the Maclaurin series expansion of $(1-x)^{-4}$ are $1+ax+bx^2+20x^3$, $a,b\in\mathbb{Z}^+$.",
 parts=[P("(a)", 5, r"(i) Show that $a=4$. (ii) Find the value of $b$."),
        P("(b)", 2, r"A car was purchased four years ago. The car depreciated in value by $10\%$ each year. The value of the car today is $\$1000$. Using the results of part (a), estimate the value of the car four years ago.")],
 steps=[step("(a)(i)", r"First derivative at $0$", ["A1","M1","AG"], r"$f'(x)=4(1-x)^{-5}$, $f'(0)=4$, so $a=4$"),
        step("(a)(ii)", r"Second derivative at $0$", ["(A1)","(A1)","A1"], r"$f''(x)=20(1-x)^{-6}$, $f''(0)=20$, so $b=\dfrac{20}{2!}=10$"),
        step("(b)", r"Original value $=1000(0.9)^{-4}=1000(1-0.1)^{-4}$", ["(M1)","A1"], r"$1000\left(1+0.4+0.1+0.02\right)=1000(1.52)=\$1520$")],
 final=r"(a)(ii) $b=10$ &nbsp; (b) $\$1520$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="AHL 1.16", difficulty="Medium", pdf_page=9, parts=[],
 statement=r"A linear system of equations is given by $x-z=4$, $\ 2x+2y+z=14$, $\ x+2y+\alpha z=\beta$. Find the value of $\alpha$ and the value of $\beta$, where $\alpha,\beta\in\mathbb{Z}$, for which the system has an infinite number of solutions.",
 steps=[step("", r"Eliminate $x$", ["(M1)","A1","A1"], r"$R_2-2R_1$: $2y+3z=6$; $\ R_3-R_1$: $2y+(1+\alpha)z=\beta-4$"),
        step("", r"Eliminate $y$", ["A1"], r"$(\alpha-2)z=\beta-10$"),
        step("", r"Infinitely many solutions", ["(M1)","A1"], r"$\alpha-2=0$ and $\beta-10=0$: $\alpha=2$, $\beta=10$")],
 final=r"$\alpha=2$, $\beta=10$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=8, subtopic="AHL 5.18", difficulty="Medium", pdf_page=10, secondary=["SL 3.6"],
 statement=r"Consider the differential equation $\dfrac{dy}{dx}=y^2\cos^2x$, $y\ne0$. The solutions to this differential equation can be expressed in the form $y=\dfrac a{2x+\sin2x+b}$, where $a$ and $b$ are constants such that $a\in\mathbb{Z}$ and $b\in\mathbb{R}$.",
 parts=[P("(a)", 6, r"By solving the differential equation, find the value of $a$."),
        P("(b)", 2, r"Given that $y=1$ when $x=\frac\pi2$, find the value of $b$.")],
 steps=[step("(a)", r"Separate variables", ["(M1)"], r"$\displaystyle\int\frac{dy}{y^2}=\int\cos^2x\,dx$"),
        step("(a)", r"Double-angle identity", ["(M1)"], r"$\cos^2x=\frac12(1+\cos2x)$"),
        step("(a)", r"Integrate", ["A1","A1"], r"$-\dfrac1y=\dfrac12\left(x+\dfrac12\sin2x\right)+C$"),
        step("(a)", r"Rearrange", ["(A1)","A1"], r"$-\dfrac1y=\dfrac{2x+\sin2x}4+C\Rightarrow y=\dfrac{-4}{2x+\sin2x+b}$, so $a=-4$"),
        step("(b)", r"Initial condition", ["(M1)","A1"], r"$1=\dfrac{-4}{\pi+0+b}\Rightarrow b=-4-\pi$")],
 final=r"(a) $a=-4$ &nbsp; (b) $b=-4-\pi$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 3.10", difficulty="Hard", pdf_page=11, secondary=["SL 2.11", "SL 3.7"],
 statement=r"",
 parts=[P("(a)", 4, r"Show that $\sin3\theta\equiv3\sin\theta-4\sin^3\theta$."),
        P("(b)", 4, r"Hence, describe a sequence of transformations that maps the graph of $y=\sin\theta$ onto the graph of $y=6\sin\left(\theta+\frac\pi6\right)-8\sin^3\left(\theta+\frac\pi6\right)$.")],
 steps=[step("(a)", r"Angle sum", ["M1","A1"], r"$\sin3\theta=\sin2\theta\cos\theta+\cos2\theta\sin\theta$"),
        step("(a)", r"Double angle and Pythagorean identities", ["M1","A1","AG"], r"$=2\sin\theta(1-\sin^2\theta)+(1-2\sin^2\theta)\sin\theta=3\sin\theta-4\sin^3\theta$"),
        step("(b)", r"Rewrite using part (a)", ["(M1)"], r"$y=2\sin3\left(\theta+\frac\pi6\right)=2\sin\left(3\theta+\frac\pi2\right)$"),
        step("(b)", r"Transformations", ["A1","A2"], r"Vertical stretch with scale factor $2$; horizontal stretch with scale factor $\frac13$, followed by a horizontal translation of $\frac\pi6$ to the left.")],
 final=r"(b) Vertical stretch $\times2$; horizontal stretch $\times\frac13$ then translate $\frac\pi6$ left", ms_notes=r"")

Q9 = problem(**B, qnum=9, marks=14, subtopic="SL 5.7", difficulty="Medium", pdf_page=12, secondary=["SL 5.5", "SL 5.6"],
 statement=r"The function $f$ has a derivative given by $f'(x)=3x^2+12x-15$. The graph of $y=f(x)$ has horizontal tangents at the points where $x=a$ and $x=b$, $a<b$. A sign diagram of $f'$ shows $f'>0$ for $x<a$, $f'<0$ for $a<x<b$ and $f'>0$ for $x>b$. The second derivative $f''(x)$ is zero at $x=c$; a sign diagram of $f''$ shows $f''<0$ for $x<c$ and $f''>0$ for $x>c$.",
 parts=[P("(a)", 3, r"Find the value of $a$ and the value of $b$."),
        P("(b)", 2, r"State, with a reason, whether there is a local maximum point or a local minimum point on the graph of $y=f(x)$ at $x=a$."),
        P("(c)", 3, r"Find the value of $c$."),
        P("(d)", 2, r"State, with a reason, whether there is a point of inflexion on the graph of $y=f(x)$ at $x=c$."),
        P("(e)", 4, r"Given that $f(-2)=36$, find $f(x)$.")],
 steps=[step("(a)", r"Solve $f'(x)=0$", ["(M1)","(M1)","A1"], r"$3(x+5)(x-1)=0\Rightarrow a=-5$, $b=1$"),
        step("(b)", r"Sign change of $f'$", ["A1","R1"], r"Local maximum: $f'$ changes from positive to negative at $x=a$."),
        step("(c)", r"Second derivative", ["(A1)","(A1)","A1"], r"$f''(x)=6x+12=0\Rightarrow c=-2$"),
        step("(d)", r"Concavity changes", ["A1","R1"], r"Yes: $f''$ changes sign at $x=c$."),
        step("(e)", r"Integrate", ["(M1)","(A1)"], r"$f(x)=x^3+6x^2-15x+C$"),
        step("(e)", r"Use $f(-2)=36$", ["(M1)","A1"], r"$36=-8+24+30+C\Rightarrow C=-10$, so $f(x)=x^3+6x^2-15x-10$")],
 final=r"(a) $a=-5$, $b=1$ &nbsp; (b) maximum &nbsp; (c) $c=-2$ &nbsp; (e) $x^3+6x^2-15x-10$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=18, subtopic="AHL 1.10", difficulty="Hard", pdf_page=13, secondary=["SL 1.9", "AHL 5.16"],
 statement=r"Consider the expression $\dfrac1{1+x^2}$, where $|x|<1$.",
 parts=[P("(a)", 5, r"(i) Show that the first four terms in the binomial expansion of $\dfrac1{1+x^2}$ are $1-x^2+x^4-x^6$. (ii) Hence, find an approximation for $\displaystyle\int\frac1{1+x^2}\,dx$ up to and including the term in $x^7$."),
        P("(b)", 5, r"Now consider the expression $\dfrac1{\sqrt{1-x^2}}$, where $|x|<1$. (i) Expand $\dfrac1{\sqrt{1-x^2}}$ up to and including the term in $x^4$. (ii) Hence, find a polynomial expression for $\displaystyle\int\frac1{\sqrt{1-x^2}}\,dx$ up to and including the term in $x^5$."),
        P("(c)", 4, r"The expression $\dfrac{25}{48}+\dfrac k{1280}$, where $k\in\mathbb{Z}^+$, can be used to approximate $\arcsin\frac12$. Use the result from part (b)(ii) to find the value of $k$."),
        P("(d)", 4, r"Hence, find an approximation for $\pi$ in the form $\dfrac p{640}$ where $p\in\mathbb{Z}^+$.")],
 steps=[step("(a)(i)", r"Binomial with $n=-1$", ["(M1)","A1","A1","AG"], r"$1+(-1)x^2+\dfrac{(-1)(-2)}2(x^2)^2+\dfrac{(-1)(-2)(-3)}6(x^2)^3=1-x^2+x^4-x^6$"),
        step("(a)(ii)", r"Integrate term by term", ["A2"], r"$x-\frac13x^3+\frac15x^5-\frac17x^7+C$"),
        step("(b)(i)", r"Binomial with $n=-\frac12$", ["(M1)","(A1)","(A1)","A1"], r"$1+\left(-\frac12\right)(-x^2)+\dfrac{\left(-\frac12\right)\left(-\frac32\right)}{2!}(-x^2)^2=1+\frac12x^2+\frac38x^4$"),
        step("(b)(ii)", r"Integrate", ["A1"], r"$x+\frac16x^3+\frac3{40}x^5+C$"),
        step("(c)", r"$\arcsin x=\int\frac{dx}{\sqrt{1-x^2}}$; substitute $x=\frac12$", ["(A1)","(M1)","A1"], r"$\arcsin\frac12\approx\frac12+\frac16\cdot\frac18+\frac3{40}\cdot\frac1{32}=\frac{25}{48}+\frac3{1280}$"),
        step("(c)", r"Value", ["A1"], r"$k=3$"),
        step("(d)", r"$\arcsin\frac12=\frac\pi6$", ["(A1)","(M1)"], r"$\pi\approx6\left(\frac{25}{48}+\frac3{1280}\right)$"),
        step("(d)", r"Simplify", ["(A1)","A1"], r"$=\frac{4000}{1280}+\frac{18}{1280}=\dfrac{2009}{640}$")],
 final=r"(a)(ii) $x-\frac{x^3}3+\frac{x^5}5-\frac{x^7}7$ &nbsp; (b) $1+\frac12x^2+\frac38x^4$; $x+\frac16x^3+\frac3{40}x^5$ &nbsp; (c) $k=3$ &nbsp; (d) $\frac{2009}{640}$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=22, subtopic="AHL 1.14", difficulty="Hard", pdf_page=14, secondary=["AHL 1.12", "AHL 1.13", "AHL 3.10"],
 statement=r"Consider the complex number $w=\dfrac{4i}{1+i\sqrt3}$.",
 parts=[P("(a)", 2, r"Show that $w=\sqrt3+i$."),
        P("(b)", 3, r"Find (i) $|w|$; (ii) $\arg w$."),
        P("(c)", 4, r"Use De Moivre's theorem to find the two square roots of $w$. Give your answers in the form $re^{i\theta}$, where $r>0$ and $-\pi<\theta\le\pi$."),
        P("(d)", 8, r"The complex number $w$ can be expressed in the form $(a+bi)^2$, where $a,b\in\mathbb{R}^+$. (i) Show that $a^2=\dfrac{\sqrt3}2+1$. (ii) Find the value of $b^2$."),
        P("(e)", 5, r"Hence, express $\tan\dfrac\pi{12}$ in the form $p+q\sqrt3$, where $p,q\in\mathbb{Z}$.")],
 steps=[step("(a)", r"Multiply by the conjugate", ["M1","A1","AG"], r"$\dfrac{4i}{1+i\sqrt3}\cdot\dfrac{1-i\sqrt3}{1-i\sqrt3}=\dfrac{4i+4\sqrt3}4=\sqrt3+i$"),
        step("(b)(i)", r"Modulus", ["(M1)","A1"], r"$|w|=\sqrt{3+1}=2$"),
        step("(b)(ii)", r"Argument", ["A1"], r"$\arg w=\frac\pi6$"),
        step("(c)", r"De Moivre with $n=\frac12$", ["(M1)","A1"], r"$\sqrt2e^{i\frac\pi{12}}$"),
        step("(c)", r"Second root", ["(M1)","A1"], r"$\sqrt2e^{-i\frac{11\pi}{12}}$"),
        step("(d)(i)", r"Expand and equate", ["(M1)","A1"], r"$a^2-b^2+2abi=\sqrt3+i$: $a^2-b^2=\sqrt3$, $2ab=1$"),
        step("(d)(i)", r"Substitute $b=\frac1{2a}$", ["(M1)","A1"], r"$a^2-\dfrac1{4a^2}=\sqrt3\Rightarrow4a^4-4\sqrt3a^2-1=0$"),
        step("(d)(i)", r"Quadratic in $a^2$", ["M1","R1","AG"], r"$a^2=\dfrac{4\sqrt3\pm\sqrt{48+16}}8=\dfrac{\sqrt3}2\pm1$; since $a^2>0$, $a^2=\dfrac{\sqrt3}2+1$"),
        step("(d)(ii)", r"Use $a^2-b^2=\sqrt3$", ["(M1)","A1"], r"$b^2=\dfrac{\sqrt3}2+1-\sqrt3=1-\dfrac{\sqrt3}2$"),
        step("(e)", r"$\arg(a+bi)=\frac\pi{12}$", ["(M1)","(A1)"], r"$\tan^2\dfrac\pi{12}=\dfrac{b^2}{a^2}$"),
        step("(e)", r"Substitute", ["M1","A1"], r"$\dfrac{1-\frac{\sqrt3}2}{1+\frac{\sqrt3}2}=\dfrac{2-\sqrt3}{2+\sqrt3}=(2-\sqrt3)^2$"),
        step("(e)", r"Positive root", ["A1"], r"$\tan\dfrac\pi{12}=2-\sqrt3$")],
 final=r"(b) $2$, $\frac\pi6$ &nbsp; (c) $\sqrt2e^{i\pi/12}$, $\sqrt2e^{-11i\pi/12}$ &nbsp; (d)(ii) $1-\frac{\sqrt3}2$ &nbsp; (e) $2-\sqrt3$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11]
