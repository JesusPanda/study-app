from common import *
A = dict(year=2025, session="May", paper="P1", tz="TZ3", section="A", calculator=False)
B = dict(year=2025, session="May", paper="P1", tz="TZ3", section="B", calculator=False)
D = "assets/pages/math-aa/2025-May-P1-TZ3_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 1.7", difficulty="Easy", pdf_page=4,
 statement=r"Let $\log_{10}2=p$ and $\log_{10}3=q$.",
 parts=[P("(a)", 3, r"Find an expression for $\log_{10}24$ in terms of $p$ and $q$."), P("(b)", 2, r"Find an expression for $\log_38$ in terms of $p$ and $q$.")],
 steps=[step("(a)", r"Laws of logarithms", ["(M1)","(A1)","A1"], r"$\log_{10}24=\log_{10}(2^3\times3)=3\log_{10}2+\log_{10}3=3p+q$"),
        step("(b)", r"Change of base", ["(A1)","A1"], r"$\log_38=\dfrac{\log_{10}8}{\log_{10}3}=\dfrac{3p}q$")],
 final=r"(a) $3p+q$ &nbsp; (b) $\frac{3p}q$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 2.5", difficulty="Easy", pdf_page=5, diagrams=[D+"5.png"],
 statement=r"The diagram shows the graph of $y=f(x)$, for $-6\le x\le5$. It consists of straight-line segments from $(-6,5)$ to $(-3,-1)$ and from $(-3,-1)$ to $(5,-3)$.",
 parts=[P("(a)", 1, r"Write down the value of $f(-3)$."), P("(b)", 1, r"State the domain of $f^{-1}$, the inverse function of $f$."),
        P("(c)", 3, r"Find the value of $x$ that satisfies $f^{-1}(2x-7)=-3$.")],
 steps=[step("(a)", r"Read from the graph", ["A1"], r"$f(-3)=-1$"),
        step("(b)", r"Domain of $f^{-1}$ is the range of $f$", ["A1"], r"$-3\le x\le5$"),
        step("(c)", r"Apply $f$ to both sides", ["(M1)","(A1)","A1"], r"$2x-7=f(-3)=-1\Rightarrow x=3$")],
 final=r"(a) $-1$ &nbsp; (b) $-3\le x\le5$ &nbsp; (c) $x=3$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 3.8", difficulty="Medium", pdf_page=6, secondary=["SL 3.6"], parts=[],
 statement=r"Solve the equation $2\cos2\theta-5\cos\theta+2=0$, where $\pi\le\theta\le2\pi$.",
 steps=[step("", r"Double-angle identity", ["(M1)","A1"], r"$2(2\cos^2\theta-1)-5\cos\theta+2=0\Rightarrow4\cos^2\theta-5\cos\theta=0$"),
        step("", r"Factorise", ["(M1)","(A1)"], r"$\cos\theta(4\cos\theta-5)=0$; $\cos\theta=\frac54$ is impossible, so $\cos\theta=0$"),
        step("", r"Solve in range", ["A1"], r"$\theta=\dfrac{3\pi}2$")],
 final=r"$\theta=\frac{3\pi}2$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 2.7", difficulty="Medium", pdf_page=7,
 statement=r"Consider the curve $y=x^2-x-1$ and the line $y=mx-3$, where $m\in\mathbb{R}$.",
 parts=[P("(a)", 2, r"Show that the curve and the line meet when $x^2-(m+1)x+2=0$."), P("(b)", 5, r"Hence, find the values of $m$ when the line is tangent to the curve.")],
 steps=[step("(a)", r"Equate", ["M1","A1","AG"], r"$x^2-x-1=mx-3\Rightarrow x^2-(m+1)x+2=0$"),
        step("(b)", r"Discriminant equals zero", ["(A1)","A1","A1"], r"$(m+1)^2-4(1)(2)=0$"),
        step("(b)", r"Solve", ["A1","A1"], r"$(m+1)^2=8\Rightarrow m=-1\pm2\sqrt2$")],
 final=r"(b) $m=-1-2\sqrt2,\ -1+2\sqrt2$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 4.9", difficulty="Easy", pdf_page=8,
 statement=r"The random variables $X$ and $Y$ are normally distributed with $X\sim\mathrm N(7,a^2)$ and $Y\sim\mathrm N(19,a^2)$, where $a>0$.",
 parts=[P("(a)", 2, r"Find $b$ such that $\mathrm P(X>b)=\mathrm P(Y>22)$."),
        P("(b)", 1, r"Write down the approximate value of $\mathrm P(7-a<X<7+a)$, correct to two significant figures."),
        P("(c)", 3, r"Given that $a=3$, calculate the approximate value of $\mathrm P(Y<22)$, correct to two significant figures.")],
 steps=[step("(a)", r"Same standard deviation, shifted mean", ["(M1)","A1"], r"$b-7=22-19\Rightarrow b=10$"),
        step("(b)", r"Within one standard deviation", ["A1"], r"$\approx0.68$"),
        step("(c)", r"$22$ is one standard deviation above the mean", ["(M1)","(A1)","A1"], r"$\mathrm P(Y<22)\approx0.5+0.34=0.84$")],
 final=r"(a) $10$ &nbsp; (b) $0.68$ &nbsp; (c) $0.84$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="AHL 2.16", difficulty="Hard", pdf_page=9, diagrams=[D+"9.png"],
 statement=r"Consider the function $f$. The graph of $f$ has a local maximum at $\mathrm A\left(-1,-\frac52\right)$, a local minimum at $\mathrm B\left(0,\frac{15}2\right)$, a vertical asymptote at $x=-\frac12$ and an oblique asymptote $y=5x+5$, as shown in the diagram.",
 parts=[P("(a)", 4, r"Sketch the graph of $y=|f(x)|$, clearly indicating any asymptotes."),
        P("(b)", 3, r"Sketch the graph of $y=\dfrac{15}{f(x)}$, clearly indicating any asymptotes and intercepts with the axes.")],
 steps=[step("(a)", r"Right branch unchanged", ["A1","A1"], r"For $x>-\frac12$ the graph is unchanged: minimum at $\left(0,\frac{15}2\right)$, asymptotic to $y=5x+5$ and to $x=-\frac12$."),
        step("(a)", r"Reflect the left branch in the $x$-axis", ["M1","A1"], r"For $x<-\frac12$ the branch is reflected: local minimum at $\left(-1,\frac52\right)$, asymptotic to $y=-5x-5$ and to $x=-\frac12$."),
        step("(b)", r"Reciprocal graph", ["A1","A1","A1"], r"Passes through $\left(-\frac12,0\right)$ and $(0,2)$; local minimum $(-1,-6)$ and local maximum $(0,2)$; horizontal asymptote $y=0$ on both sides.")],
 final=r"See sketch descriptions", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 5.17", difficulty="Medium", pdf_page=11, diagrams=[D+"11.png"], parts=[],
 statement=r"The curve $x^2+y^4=r^4$, where $0\le x\le r^2$, is shown in the diagram. The region enclosed by the curve and the $y$-axis is rotated through $2\pi$ radians about the $y$-axis to form a solid of revolution. Find an expression for the volume of the solid in the form $V=a\pi r^b$, where $a,b\in\mathbb{Q}^+$.",
 steps=[step("", r"Express $x^2$", ["(A1)"], r"$x^2=r^4-y^4$"),
        step("", r"Volume about the $y$-axis", ["(M1)","(A1)"], r"$V=\pi\displaystyle\int_{-r}^{r}\left(r^4-y^4\right)dy=2\pi\int_0^r\left(r^4-y^4\right)dy$"),
        step("", r"Integrate", ["A1"], r"$=2\pi\left[r^4y-\frac{y^5}5\right]_0^r$"),
        step("", r"Evaluate", ["(A1)","A1"], r"$=2\pi\left(r^5-\frac{r^5}5\right)=\dfrac85\pi r^5$")],
 final=r"$V=\frac85\pi r^5$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 1.14", difficulty="Hard", pdf_page=12, secondary=["AHL 1.13"],
 statement=r"Consider the complex number $z_1=\sqrt3-3i$.",
 parts=[P("(a)", 3, r"Express $z_1$ in the form $re^{i\theta}$, where $r>0$ and $-\pi<\theta\le\pi$."),
        P("(b)", 5, r"Consider the complex number $z_2=2\sqrt3e^{i\frac{5\pi}6}$. The cube roots of $\dfrac{z_2}{z_1}$ are denoted by $u$, $v$ and $w$. Find $u$, $v$ and $w$.")],
 steps=[step("(a)", r"Modulus and argument", ["(M1)","A1"], r"$r=\sqrt{3+9}=2\sqrt3$, $\theta=\arctan\left(\frac{-3}{\sqrt3}\right)=-\frac\pi3$"),
        step("(a)", r"Exponential form", ["A1"], r"$z_1=2\sqrt3e^{-i\frac\pi3}$"),
        step("(b)", r"Divide", ["(A1)"], r"$\dfrac{z_2}{z_1}=e^{i\frac{7\pi}6}=e^{-i\frac{5\pi}6}$"),
        step("(b)", r"General argument", ["(M1)"], r"$\dfrac{z_2}{z_1}=e^{i\left(-\frac{5\pi}6+2\pi k\right)}$"),
        step("(b)", r"De Moivre", ["(M1)","(A1)","A1"], r"Cube roots $e^{i\left(-\frac{5\pi}{18}+\frac{2\pi k}3\right)}$: $e^{-i\frac{17\pi}{18}},\ e^{-i\frac{5\pi}{18}},\ e^{i\frac{7\pi}{18}}$")],
 final=r"(a) $2\sqrt3e^{-i\pi/3}$ &nbsp; (b) $e^{-i\frac{17\pi}{18}},\ e^{-i\frac{5\pi}{18}},\ e^{i\frac{7\pi}{18}}$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 5.13", difficulty="Medium", pdf_page=13, parts=[],
 statement=r"Determine the value of $\displaystyle\lim_{x\to0}\left(\frac{x\sin x}{1-\cos x}\right)$.",
 steps=[step("", r"$\frac00$: apply l'Hôpital", ["R1","A1"], r"$\displaystyle\lim_{x\to0}\frac{\sin x+x\cos x}{\sin x}$"),
        step("", r"Still $\frac00$: apply again", ["(M1)","A1"], r"$\displaystyle\lim_{x\to0}\frac{\cos x+\cos x-x\sin x}{\cos x}$"),
        step("", r"Substitute $x=0$", ["(M1)","A1"], r"$\dfrac{1+1-0}1=2$")],
 final=r"$2$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 1.3", difficulty="Medium", pdf_page=14, secondary=["SL 1.2", "SL 1.8"],
 statement=r"Consider the sequence $\{u_n\}$, with $n$th term given by $u_n$. The first three terms are $u_1=k-5$, $u_2=3-2k$ and $u_3=5k+3$, where $k\in\mathbb{R}$.",
 parts=[P("(a)", 5, r"Consider the case when $\{u_n\}$ is arithmetic. (i) Find the value of $k$. (ii) Hence, or otherwise, find $u_3$."),
        P("(b)", 4, r"Consider the case where $k=12$. (i) Show that the first three terms of $\{u_n\}$ form a geometric sequence. (ii) Given that $\{u_n\}$ is geometric, state a reason why the sum of an infinite number of terms of this sequence does not exist."),
        P("(c)", 7, r"The sequence $\{u_n\}$ is geometric for a second value of $k$. (i) Show that $k^2-10k-24=0$. (ii) Find the first three terms of $\{u_n\}$ for this second value of $k$. (iii) Hence, write down the value of $S_{2m}$, the sum of the first $2m$ terms, for this second value of $k$.")],
 steps=[step("(a)(i)", r"Equal differences", ["(M1)","A1","A1"], r"$(3-2k)-(k-5)=(5k+3)-(3-2k)\Rightarrow8-3k=7k\Rightarrow k=\frac45$"),
        step("(a)(ii)", r"Substitute", ["(A1)","A1"], r"$u_3=5\cdot\frac45+3=7$"),
        step("(b)(i)", r"Terms and ratio", ["(M1)","(A1)","R1","AG"], r"$u_1=7$, $u_2=-21$, $u_3=63$; $\dfrac{-21}7=\dfrac{63}{-21}=-3$"),
        step("(b)(ii)", r"Convergence", ["R1"], r"$|r|=3>1$, so the series does not converge."),
        step("(c)(i)", r"Equal ratios", ["(M1)","A1","AG"], r"$(3-2k)^2=(k-5)(5k+3)\Rightarrow9-12k+4k^2=5k^2-22k-15\Rightarrow k^2-10k-24=0$"),
        step("(c)(ii)", r"Solve", ["(M1)","A1"], r"$(k+2)(k-12)=0\Rightarrow k=-2$"),
        step("(c)(ii)", r"Terms", ["(M1)","A1"], r"$u_1=-7$, $u_2=7$, $u_3=-7$"),
        step("(c)(iii)", r"Terms cancel in pairs", ["A1"], r"$S_{2m}=0$")],
 final=r"(a) $k=\frac45$, $u_3=7$ &nbsp; (c) $-7,7,-7$; $S_{2m}=0$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=18, subtopic="AHL 3.17", difficulty="Hard", pdf_page=15, secondary=["AHL 3.16", "AHL 3.18"],
 statement=r"The points $\mathrm A(1,-4,0)$, $\mathrm B(-3,-6,2)$, $\mathrm C(-1,-2,4)$ and D form a parallelogram, ABCD, where D is diagonally opposite B.",
 parts=[P("(a)", 2, r"Find the coordinates of D."),
        P("(b)", 2, r"The diagonals of the parallelogram, [AC] and [BD], intersect at point E. Find the coordinates of E."),
        P("(c)", 4, r"(i) Given that $\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AD}}=m\begin{pmatrix}-1\\1\\-1\end{pmatrix}$, where $m\in\mathbb{Z}^+$, find the value of $m$. (ii) Hence, find the area of parallelogram ABCD."),
        P("(d)", 2, r"The plane $\Pi_1$ contains the parallelogram ABCD. Find the Cartesian equation of $\Pi_1$."),
        P("(e)", 3, r"A second plane, $\Pi_2$, has Cartesian equation $5x+y-7z=1$. The acute angle between $\Pi_1$ and $\Pi_2$ is $\theta$. Show that $\cos\theta=\frac15$."),
        P("(f)", 5, r"The line $L$ passes through E and is perpendicular to $\Pi_1$. The line $L$ intersects the plane $\Pi_2$ at point F. Find the coordinates of F.")],
 steps=[step("(a)", r"$\overrightarrow{\mathrm{AD}}=\overrightarrow{\mathrm{BC}}$", ["(A1)","A1"], r"$\overrightarrow{\mathrm{BC}}=(2,4,2)$, so $\mathrm D=(3,0,2)$"),
        step("(b)", r"Midpoint of [AC]", ["(M1)","A1"], r"$\mathrm E=(0,-3,2)$"),
        step("(c)(i)", r"Cross product", ["A1","A1"], r"$(-4,-2,2)\times(2,4,2)=(-12,12,-12)$, so $m=12$"),
        step("(c)(ii)", r"Magnitude", ["(A1)","A1"], r"Area $=12\sqrt3$"),
        step("(d)", r"Plane through A", ["(M1)","A1"], r"$-x+y-z=-5$"),
        step("(e)", r"Angle between normals", ["(M1)","A1","A1","AG"], r"$\cos\theta=\dfrac{|-5+1+7|}{\sqrt3\sqrt{75}}=\dfrac3{15}=\dfrac15$"),
        step("(f)", r"Line through E", ["(M1)","A1"], r"$\boldsymbol r=(0,-3,2)+\lambda(-1,1,-1)$"),
        step("(f)", r"Substitute into $\Pi_2$", ["(M1)","A1"], r"$-5\lambda+(-3+\lambda)-7(2-\lambda)=1\Rightarrow3\lambda=18\Rightarrow\lambda=6$"),
        step("(f)", r"Point", ["A1"], r"$\mathrm F=(-6,3,-4)$")],
 final=r"(a) $(3,0,2)$ &nbsp; (b) $(0,-3,2)$ &nbsp; (c) $12$; $12\sqrt3$ &nbsp; (d) $-x+y-z=-5$ &nbsp; (f) $(-6,3,-4)$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 1.13", difficulty="Hard", pdf_page=16, secondary=["AHL 1.12", "AHL 2.12"],
 statement=r"Consider the complex number $z=x+yi$, where $x,y\in\mathbb{R}$, such that $|z-(2+i)|=3$.",
 parts=[P("(a)", 3, r"Show that $x^2+y^2-4x-2y-4=0$."),
        P("(b)", 7, r"The argument of $\dfrac{z+p}{z-1}$ is $\dfrac\pi4$, where $p\in\mathbb{R}$. Show that $x^2+y^2+(p-1)x+(p+1)y-p=0$."),
        P("(c)", 7, r"Two roots of the equation $z^4+az^3+bz^2+cz+d=0$ are $z_1$ and $z_2$, where $z\in\mathbb{C}$ and $a,b,c,d\in\mathbb{R}$. Both $z_1$ and $z_2$ satisfy the conditions $|z-(2+i)|=3$ and $\mathrm{Re}\left(\dfrac{z+4}{z-1}\right)=\mathrm{Im}\left(\dfrac{z+4}{z-1}\right)$. Use the results from parts (a) and (b) to find $z_1$ and $z_2$."),
        P("(d)", 4, r"Find the value of $a$.")],
 steps=[step("(a)", r"Modulus", ["(M1)","(A1)","A1","AG"], r"$\sqrt{(x-2)^2+(y-1)^2}=3\Rightarrow x^2-4x+4+y^2-2y+1=9\Rightarrow x^2+y^2-4x-2y-4=0$"),
        step("(b)", r"Multiply by the conjugate of the denominator", ["(M1)","A1","(M1)"], r"$\dfrac{(x+p)+iy}{(x-1)+iy}\cdot\dfrac{(x-1)-iy}{(x-1)-iy}$"),
        step("(b)", r"Real and imaginary parts of the numerator", ["A1","A1"], r"$\left(x^2+y^2+(p-1)x-p\right)+i\left(-(p+1)y\right)$"),
        step("(b)", r"Argument $\frac\pi4$: real part equals imaginary part", ["M1","A1","AG"], r"$x^2+y^2+(p-1)x-p=-(p+1)y\Rightarrow x^2+y^2+(p-1)x+(p+1)y-p=0$"),
        step("(c)", r"Use $p=4$", ["A1"], r"$x^2+y^2+3x+5y-4=0$"),
        step("(c)", r"Subtract from part (a)", ["(M1)","A1"], r"$7x+7y=0\Rightarrow y=-x$"),
        step("(c)", r"Substitute and solve", ["(M1)","(M1)","A1"], r"$2x^2-2x-4=0\Rightarrow x^2-x-2=0\Rightarrow x=-1,\ 2$"),
        step("(c)", r"Roots", ["A1"], r"$z_1=-1+i$, $z_2=2-2i$"),
        step("(d)", r"Real coefficients: conjugates are roots too", ["(A1)","(M1)","A1"], r"Roots $-1\pm i$, $2\pm2i$; $a=-(\text{sum of roots})$"),
        step("(d)", r"Evaluate", ["A1"], r"$a=-\left((-1)\cdot2+2\cdot2\right)=-2$")],
 final=r"(c) $-1+i$, $2-2i$ &nbsp; (d) $a=-2$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
