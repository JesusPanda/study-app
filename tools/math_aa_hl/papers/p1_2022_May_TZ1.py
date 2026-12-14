from common import *
A = dict(year=2022, session="May", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2022, session="May", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2022-May-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 5.5", difficulty="Easy", pdf_page=3, parts=[],
 statement=r"Find the value of $\displaystyle\int_1^9\left(\frac{3\sqrt x-5}{\sqrt x}\right)dx$.",
 steps=[step("", r"Simplify the integrand", ["(A1)"], r"$\dfrac{3\sqrt x-5}{\sqrt x}=3-5x^{-\frac12}$"),
        step("", r"Integrate", ["A1","A1"], r"$\displaystyle\int\left(3-5x^{-\frac12}\right)dx=3x-10x^{\frac12}$"),
        step("", r"Apply the limits", ["(M1)","A1"], r"$(27-30)-(3-10)=-3+7=4$")],
 final=r"$4$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=7, subtopic="SL 4.4", difficulty="Easy", pdf_page=4, diagrams=[D+"4.png"], secondary=["SL 4.3"],
 statement=r"A survey at a swimming pool is given to one adult in each family. The age of the adult, $a$ years old, and of their eldest child, $c$ years old, are recorded. The ages of the eldest child are summarized in the box and whisker diagram (minimum $2$, $Q_1=6$, median $7$, $Q_3=10$, maximum $18$).",
 parts=[P("(a)", 3, r"Find the largest value of $c$ that would not be considered an outlier."),
        P("(b)", 4, r"The regression line of $a$ on $c$ is $a=\frac74c+20$. The regression line of $c$ on $a$ is $c=\frac12a-9$. (i) One of the adults surveyed is $42$ years old. Estimate the age of their eldest child. (ii) Find the mean age of all the adults surveyed.")],
 steps=[step("(a)", r"Upper fence", ["(A1)","(M1)","A1"], r"$\mathrm{IQR}=10-6=4$; $Q_3+1.5\times\mathrm{IQR}=10+6=16$"),
        step("(b)(i)", r"Use the line of $c$ on $a$", ["(M1)","A1"], r"$c=\frac12(42)-9=12$ years old"),
        step("(b)(ii)", r"Both regression lines pass through $(\bar c,\bar a)$", ["(M1)","A1"], r"$a=\frac74\left(\frac a2-9\right)+20\Rightarrow\frac a8=\frac{17}4\Rightarrow\bar a=34$ years old")],
 final=r"(a) $16$ &nbsp; (b)(i) $12$ &nbsp; (ii) $34$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 3.8", difficulty="Medium", pdf_page=5, secondary=["SL 2.5"],
 statement=r"Consider the functions $f(x)=\sqrt3\sin x+\cos x$ where $0\le x\le\pi$ and $g(x)=2x$ where $x\in\mathbb{R}$.",
 parts=[P("(a)", 2, r"Find $(f\circ g)(x)$."), P("(b)", 5, r"Solve the equation $(f\circ g)(x)=2\cos2x$ where $0\le x\le\pi$.")],
 steps=[step("(a)", r"Compose", ["(A1)","A1"], r"$(f\circ g)(x)=f(2x)=\sqrt3\sin2x+\cos2x$"),
        step("(b)", r"Rearrange", ["M1","(A1)"], r"$\sqrt3\sin2x=\cos2x\Rightarrow\tan2x=\dfrac1{\sqrt3}$"),
        step("(b)", r"Reference angle", ["(A1)"], r"$\arctan\frac1{\sqrt3}=\frac\pi6$, so $2x=\frac\pi6,\frac{7\pi}6$"),
        step("(b)", r"Solutions", ["A1","A1"], r"$$x=\frac\pi{12},\ \frac{7\pi}{12}$$")],
 final=r"(a) $\sqrt3\sin2x+\cos2x$ &nbsp; (b) $x=\dfrac\pi{12},\dfrac{7\pi}{12}$", ms_notes=r"Final A1 not awarded if extra solutions are given; A1A0 for answers in degrees.")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 5.6", difficulty="Medium", pdf_page=6, secondary=["SL 5.4"], parts=[],
 statement=r"Consider the curve with equation $y=(2x-1)e^{kx}$, where $x\in\mathbb{R}$ and $k\in\mathbb{Q}$. The tangent to the curve at the point where $x=1$ is parallel to the line $y=5e^kx$. Find the value of $k$.",
 steps=[step("", r"Product rule", ["(M1)","A1"], r"$\dfrac{dy}{dx}=(2x-1)ke^{kx}+2e^{kx}$"),
        step("", r"Gradient at $x=1$", ["A1"], r"$\dfrac{dy}{dx}\Big|_{x=1}=ke^k+2e^k$"),
        step("", r"Parallel lines have equal gradient", ["(M1)","A1"], r"$ke^k+2e^k=5e^k\Rightarrow k=3$")],
 final=r"$k=3$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 3.7", difficulty="Medium", pdf_page=7, secondary=["SL 2.11"],
 statement=r"Consider $f(x)=4\sin x+2.5$ and $g(x)=4\sin\left(x-\dfrac{3\pi}2\right)+2.5+q$, where $x\in\mathbb{R}$ and $q>0$. The graph of $g$ is obtained by two transformations of the graph of $f$.",
 parts=[P("(a)", 2, r"Describe these two transformations."),
        P("(b)", 5, r"The $y$-intercept of the graph of $g$ is at $(0,r)$. Given that $g(x)\ge7$, find the smallest value of $r$.")],
 steps=[step("(a)", r"Transformations", ["A1","A1"], r"Horizontal translation by $\frac{3\pi}2$ to the right and vertical translation by $q$ upwards, i.e. translation by $\begin{pmatrix}\frac{3\pi}2\\q\end{pmatrix}$."),
        step("(b)", r"Minimum of $g$", ["(M1)","A1"], r"The minimum of $4\sin\left(x-\frac{3\pi}2\right)$ is $-4$, so $-4+2.5+q\ge7\Rightarrow q\ge8.5$."),
        step("(b)", r"$y$-intercept", ["(M1)","(A1)"], r"$r=g(0)=4\sin\left(-\frac{3\pi}2\right)+2.5+q=4+2.5+q$"),
        step("(b)", r"Smallest value", ["A1"], r"$r=4+2.5+8.5=15$")],
 final=r"(b) $15$", ms_notes=r"Do not accept 'move' for translation. Alternatively note $g(x)=4\cos x+2.5+q$, whose $y$-intercept is a maximum: $r=2(4)+7=15$.")

Q6 = problem(**A, qnum=6, marks=5, subtopic="SL 1.9", difficulty="Medium", pdf_page=8, parts=[],
 statement=r"Consider the expansion of $\left(8x^3-\dfrac1{2x}\right)^n$ where $n\in\mathbb{Z}^+$. Determine all possible values of $n$ for which the expansion has a non-zero constant term.",
 steps=[step("", r"General term", ["(M1)"], r"$T_{r+1}=\binom nr(8x^3)^{n-r}\left(-\dfrac1{2x}\right)^r$, with power of $x$ equal to $3(n-r)-r=3n-4r$."),
        step("", r"Constant term needs power zero", ["(M1)","A1"], r"$3n-4r=0\Rightarrow r=\dfrac{3n}4$"),
        step("", r"Integer condition", ["(A1)","A1"], r"$r$ must be an integer, so $n$ is a multiple of $4$: $n=4k$, $k\in\mathbb{Z}^+$ (i.e. $n=4,8,12,\dots$)")],
 final=r"$n=4k$, $k\in\mathbb{Z}^+$", ms_notes=r"Do not accept a finite list $n=4,8,12$ without indicating the pattern continues.")

Q7 = problem(**A, qnum=7, marks=8, subtopic="AHL 4.14", difficulty="Hard", pdf_page=9, secondary=["AHL 5.16"],
 statement=r"The continuous random variable $X$ has probability density function $f(x)=\dfrac k{\sqrt{4-3x^2}}$ for $0\le x\le1$, and $f(x)=0$ otherwise.",
 parts=[P("(a)", 4, r"Find the value of $k$."), P("(b)", 4, r"Find $\mathrm E(X)$.")],
 steps=[step("(a)", r"Integrate", ["(M1)","A1"], r"$\displaystyle\int\frac k{\sqrt{4-3x^2}}dx=\frac k{\sqrt3}\arcsin\left(\frac{\sqrt3}2x\right)$"),
        step("(a)", r"Total probability $1$", ["M1","A1"], r"$\dfrac k{\sqrt3}\left(\arcsin\frac{\sqrt3}2-0\right)=\dfrac k{\sqrt3}\cdot\dfrac\pi3=1\Rightarrow k=\dfrac{3\sqrt3}\pi$"),
        step("(b)", r"Set up", ["A1"], r"$\mathrm E(X)=\dfrac{3\sqrt3}\pi\displaystyle\int_0^1\frac x{\sqrt{4-3x^2}}dx$"),
        step("(b)", r"Integrate by inspection", ["(M1)","A1"], r"$=\dfrac{3\sqrt3}\pi\left[-\frac13\sqrt{4-3x^2}\right]_0^1=\dfrac{3\sqrt3}\pi\cdot\dfrac13(2-1)$"),
        step("(b)", r"Result", ["A1"], r"$$\mathrm E(X)=\frac{\sqrt3}\pi$$")],
 final=r"(a) $\dfrac{3\sqrt3}\pi$ &nbsp; (b) $\dfrac{\sqrt3}\pi$", ms_notes=r"A substitution such as $u=4-3x^2$ may be used in (b).")

Q8 = problem(**A, qnum=8, marks=6, subtopic="SL 1.6", difficulty="Medium", pdf_page=10, secondary=["AHL 1.15"], parts=[],
 statement=r"Consider integers $a$ and $b$ such that $a^2+b^2$ is exactly divisible by $4$. Prove by contradiction that $a$ and $b$ cannot both be odd.",
 steps=[step("", r"Assume the opposite", ["M1"], r"Assume that $a$ and $b$ are both odd."),
        step("", r"Write in general form", ["A1"], r"$a=2m+1$, $b=2n+1$ for integers $m,n$"),
        step("", r"Expand", ["A1","(A1)"], r"$a^2+b^2=4m^2+4m+1+4n^2+4n+1=4(m^2+m+n^2+n)+2$"),
        step("", r"Contradiction", ["R1","R1","AG"], r"$4(m^2+m+n^2+n)$ is divisible by $4$ but $2$ is not, so $a^2+b^2$ leaves remainder $2$ on division by $4$, contradicting the hypothesis. Hence $a$ and $b$ cannot both be odd.")],
 final=r"Proof by contradiction.", ms_notes=r"Maximum M1A0A0(A0)R1R1 if identical or consecutive odd numbers are used for $a$ and $b$.")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 1.13", difficulty="Medium", pdf_page=11, secondary=["AHL 1.12"],
 statement=r"Consider the complex numbers $z_1=1+bi$ and $z_2=(1-b^2)-2bi$, where $b\in\mathbb{R}$, $b\ne0$.",
 parts=[P("(a)", 3, r"Find an expression for $z_1z_2$ in terms of $b$."), P("(b)", 3, r"Hence, given that $\arg(z_1z_2)=\dfrac\pi4$, find the value of $b$.")],
 steps=[step("(a)", r"Multiply", ["M1","A1","A1"], r"$z_1z_2=(1-b^2+2b^2)+i(-2b+b-b^3)=(1+b^2)+i(-b-b^3)$"),
        step("(b)", r"Argument", ["(M1)","A1"], r"$\arctan\left(\dfrac{-b(1+b^2)}{1+b^2}\right)=\arctan(-b)=\dfrac\pi4$ (the real part $1+b^2>0$)"),
        step("(b)", r"Solve", ["A1"], r"$-b=1\Rightarrow b=-1$")],
 final=r"(a) $(1+b^2)-i\,b(1+b^2)$ &nbsp; (b) $b=-1$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=18, subtopic="SL 1.8", difficulty="Hard", pdf_page=12, secondary=["SL 1.2", "SL 1.3", "SL 1.7"],
 statement=r"Consider the series $\ln x+p\ln x+\frac13\ln x+\dots$, where $x\in\mathbb{R}$, $x>1$ and $p\in\mathbb{R}$, $p\ne0$.",
 parts=[P("(a)", 6, r"Consider the case where the series is geometric. (i) Show that $p=\pm\dfrac1{\sqrt3}$. (ii) Hence or otherwise, show that the series is convergent. (iii) Given that $p>0$ and $S_\infty=3+\sqrt3$, find the value of $x$."),
        P("(b)", 12, r"Now consider the case where the series is arithmetic with common difference $d$. (i) Show that $p=\dfrac23$. (ii) Write down $d$ in the form $k\ln x$, where $k\in\mathbb{Q}$. (iii) The sum of the first $n$ terms of the series is $\ln\left(\dfrac1{x^3}\right)$. Find the value of $n$.")],
 steps=[step("(a)(i)", r"Common ratio", ["M1","A1","AG"], r"$r=p$ and $r^2=\frac13$, so $p^2=\frac13\Rightarrow p=\pm\dfrac1{\sqrt3}$"),
        step("(a)(ii)", r"Convergence", ["R1","AG"], r"$|p|=\dfrac1{\sqrt3}<1$ for both values, so the geometric series converges."),
        step("(a)(iii)", r"Sum to infinity", ["(A1)","A1","A1"], r"$\dfrac{\ln x}{1-\frac1{\sqrt3}}=3+\sqrt3\Rightarrow\ln x=(3+\sqrt3)\dfrac{\sqrt3-1}{\sqrt3}=\dfrac{2\sqrt3}{\sqrt3}=2\Rightarrow x=e^2$"),
        step("(b)(i)", r"Arithmetic mean", ["M1","A1","A1","AG"], r"$p\ln x=\dfrac{\ln x+\frac13\ln x}2=\dfrac23\ln x\Rightarrow p=\dfrac23$"),
        step("(b)(ii)", r"Common difference", ["A1"], r"$d=\frac23\ln x-\ln x=-\frac13\ln x$"),
        step("(b)(iii)", r"Target sum", ["(A1)","(A1)"], r"$\ln\left(\dfrac1{x^3}\right)=-3\ln x$"),
        step("(b)(iii)", r"Sum formula", ["(M1)","(A1)"], r"$S_n=\dfrac n2\left[2\ln x+(n-1)\left(-\frac13\ln x\right)\right]=-3\ln x$"),
        step("(b)(iii)", r"Remove $\ln x$ (non-zero since $x>1$)", ["A1"], r"$\dfrac n2\cdot\dfrac{7-n}3=-3\Rightarrow n(7-n)=-18$"),
        step("(b)(iii)", r"Solve the quadratic", ["(M1)","(M1)","A1"], r"$n^2-7n-18=0\Rightarrow(n-9)(n+2)=0\Rightarrow n=9$")],
 final=r"(a)(iii) $x=e^2$ &nbsp; (b)(ii) $d=-\frac13\ln x$ &nbsp; (iii) $n=9$", ms_notes=r"In (b)(iii), listing terms is also valid: the first $7$ terms sum to $0$ and the $8$th and $9$th terms sum to $-3\ln x$.")

Q11 = problem(**B, qnum=11, marks=15, subtopic="AHL 3.17", difficulty="Hard", pdf_page=12, secondary=["AHL 3.18", "AHL 3.16"],
 statement=r"Consider the three planes $$\Pi_1:2x-y+z=4,\qquad\Pi_2:x-2y+3z=5,\qquad\Pi_3:-9x+3y-2z=32$$",
 parts=[P("(a)", 4, r"Show that the three planes do not intersect."),
        P("(b)", 5, r"(i) Verify that the point $\mathrm P(1,-2,0)$ lies on both $\Pi_1$ and $\Pi_2$. (ii) Find a vector equation of $L$, the line of intersection of $\Pi_1$ and $\Pi_2$."),
        P("(c)", 6, r"Find the distance between $L$ and $\Pi_3$.")],
 steps=[step("(a)", r"Eliminate a variable", ["M1","A1","A1"], r"$\Pi_1$ and $\Pi_2$: $2\times\Pi_1-\Pi_2$ gives... more simply, eliminating $y$: $2\Pi_1-\Pi_2\Rightarrow3x-z=3$, while $3\Pi_1+\Pi_3\Rightarrow-3x+z=44$, i.e. $3x-z=-44$."),
        step("(a)", r"Contradiction", ["R1","AG"], r"$3x-z=3$ and $3x-z=-44$ cannot both hold, so the three planes have no common point."),
        step("(b)(i)", r"Substitute", ["A1"], r"$\Pi_1$: $2+2+0=4$ ✓; $\Pi_2$: $1+4+0=5$ ✓"),
        step("(b)(ii)", r"Direction from the cross product of the normals", ["M1","A1"], r"$\begin{pmatrix}2\\-1\\1\end{pmatrix}\times\begin{pmatrix}1\\-2\\3\end{pmatrix}=\begin{pmatrix}-1\\-5\\-3\end{pmatrix}$"),
        step("(b)(ii)", r"Line", ["A1","A1"], r"$$L:\ \boldsymbol r=\begin{pmatrix}1\\-2\\0\end{pmatrix}+\lambda\begin{pmatrix}1\\5\\3\end{pmatrix}$$"),
        step("(c)", r"$L\parallel\Pi_3$; drop a perpendicular from P", ["(M1)","A1"], r"Line through P along the normal of $\Pi_3$: $\boldsymbol s=\begin{pmatrix}1\\-2\\0\end{pmatrix}+t\begin{pmatrix}-9\\3\\-2\end{pmatrix}$"),
        step("(c)", r"Meet $\Pi_3$", ["M1","A1"], r"$-9(1-9t)+3(-2+3t)-2(-2t)=32\Rightarrow94t=47\Rightarrow t=\frac12$"),
        step("(c)", r"Distance", ["(M1)","A1"], r"$d=\frac12\left|\begin{pmatrix}-9\\3\\-2\end{pmatrix}\right|=\dfrac{\sqrt{94}}2$ $\left(=\dfrac{47}{\sqrt{94}}\right)$")],
 final=r"(b)(ii) $\boldsymbol r=(1,-2,0)+\lambda(1,5,3)$ &nbsp; (c) $\dfrac{\sqrt{94}}2$", ms_notes=r"Any multiple of the direction vector is accepted. The final R1 in (a) needs at least the initial M1.")
Q11["steps"][0]["contentLatex"] = r"Eliminate $y$: $2\Pi_1-\Pi_2$ gives $3x-z=3$, while $3\Pi_1+\Pi_3$ gives $-3x+z=44$, i.e. $3x-z=-44$."

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 5.19", difficulty="Hard", pdf_page=13, secondary=["AHL 5.13"],
 statement=r"The function $f$ is defined by $f(x)=e^x\sin x$, where $x\in\mathbb{R}$. The function $g$ is defined by $g(x)=e^x\cos x$, where $x\in\mathbb{R}$.",
 parts=[P("(a)", 4, r"Find the Maclaurin series for $f(x)$ up to and including the $x^3$ term."),
        P("(b)", 4, r"Hence, find an approximate value for $\displaystyle\int_0^1e^{x^2}\sin(x^2)\,dx$."),
        P("(c)", 5, r"(i) Show that $g(x)$ satisfies the equation $g''(x)=2(g'(x)-g(x))$. (ii) Hence, deduce that $g^{(4)}(x)=2(g'''(x)-g''(x))$."),
        P("(d)", 5, r"Using the result from part (c), find the Maclaurin series for $g(x)$ up to and including the $x^4$ term."),
        P("(e)", 3, r"Hence, or otherwise, determine the value of $\displaystyle\lim_{x\to0}\frac{e^x\cos x-1-x}{x^3}$.")],
 steps=[step("(a)", r"Multiply the known series", ["(M1)","(M1)"], r"$\left(1+x+\frac{x^2}2+\dots\right)\left(x-\frac{x^3}6+\dots\right)$"),
        step("(a)", r"Collect terms", ["(A1)","A1"], r"$x+x^2+\frac{x^3}2-\frac{x^3}6=x+x^2+\frac13x^3+\dots$"),
        step("(b)", r"Replace $x$ by $x^2$", ["(A1)","M1"], r"$e^{x^2}\sin(x^2)\approx x^2+x^4+\frac13x^6$"),
        step("(b)", r"Integrate", ["A1","A1"], r"$\left[\dfrac{x^3}3+\dfrac{x^5}5+\dfrac{x^7}{21}\right]_0^1=\dfrac{35+21+5}{105}=\dfrac{61}{105}$"),
        step("(c)(i)", r"Product rule", ["M1","A1","A1"], r"$g'(x)=e^x\cos x-e^x\sin x$, $g''(x)=-2e^x\sin x$"),
        step("(c)(i)", r"Compare", ["A1","AG"], r"$2(g'-g)=2(e^x\cos x-e^x\sin x-e^x\cos x)=-2e^x\sin x=g''(x)$"),
        step("(c)(ii)", r"Differentiate the identity", ["A1","AG"], r"$g'''(x)=2(g''(x)-g'(x))$ and again $g^{(4)}(x)=2(g'''(x)-g''(x))$"),
        step("(d)", r"Values at $0$", ["(M1)","A1","(A1)"], r"$g(0)=1$, $g'(0)=1$, $g''(0)=0$, $g'''(0)=2(0-1)=-2$, $g^{(4)}(0)=2(-2-0)=-4$"),
        step("(d)", r"Maclaurin series", ["(M1)","A1"], r"$g(x)=1+x-\dfrac2{3!}x^3-\dfrac4{4!}x^4+\dots=1+x-\dfrac13x^3-\dfrac16x^4+\dots$"),
        step("(e)", r"Substitute the series", ["M1","(A1)"], r"$\dfrac{-\frac13x^3-\frac16x^4+\dots}{x^3}=-\dfrac13-\dfrac16x+\dots$"),
        step("(e)", r"Limit", ["A1"], r"$$-\frac13$$")],
 final=r"(a) $x+x^2+\frac13x^3$ &nbsp; (b) $\frac{61}{105}$ &nbsp; (d) $1+x-\frac13x^3-\frac16x^4$ &nbsp; (e) $-\frac13$", ms_notes=r"In (e), l'Hôpital's rule applied three times is also accepted.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
