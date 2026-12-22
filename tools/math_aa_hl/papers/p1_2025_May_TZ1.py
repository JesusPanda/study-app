from common import *
A = dict(year=2025, session="May", paper="P1", tz="TZ1", section="A", calculator=False)
B = dict(year=2025, session="May", paper="P1", tz="TZ1", section="B", calculator=False)
D = "assets/pages/math-aa/2025-May-P1-TZ1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 5.7", difficulty="Easy", pdf_page=3, parts=[],
 statement=r"Consider the function $f(x)=\dfrac{4x^3}3-16x$, where $x\in\mathbb{R}$. The graph of $y=f(x)$ has a local minimum point at $(p,q)$ where $p>0$. Find the value of $p$ and the value of $q$.",
 steps=[step("", r"Differentiate", ["A1"], r"$f'(x)=4x^2-16$"),
        step("", r"Set to zero", ["(M1)","A1"], r"$4x^2-16=0\Rightarrow x=\pm2$, so $p=2$"),
        step("", r"Substitute", ["(M1)","A1"], r"$q=\dfrac{4(8)}3-32=-\dfrac{64}3$")],
 final=r"$p=2$, $q=-\frac{64}3$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=7, subtopic="SL 1.9", difficulty="Easy", pdf_page=4, secondary=["SL 1.4"],
 statement=r"Bob invests $1000$ dinar in an account which pays a nominal annual interest rate of $4\%$ compounded quarterly. The amount of money in the account after one complete year can be written as $1000(1+k)^4$ where $k\in\mathbb{Q}$.",
 parts=[P("(a)", 1, r"Write down the value of $k$."), P("(b)", 2, r"Expand and simplify $(1+x)^4$."),
        P("(c)", 4, r"Hence or otherwise, find the amount of money in the account after one complete year, giving your answer correct to the nearest dinar.")],
 steps=[step("(a)", r"Quarterly rate", ["A1"], r"$k=\dfrac4{400}=0.01$"),
        step("(b)", r"Binomial expansion", ["(M1)","A1"], r"$(1+x)^4=1+4x+6x^2+4x^3+x^4$"),
        step("(c)", r"Use $x=0.01$", ["(M1)","(A1)"], r"$(1.01)^4=1+0.04+0.0006+\dots$"),
        step("(c)", r"Multiply by $1000$", ["(M1)","A1"], r"$1000+40+0.6+\dots=1040.6\ldots\approx1041$ dinar")],
 final=r"(a) $0.01$ &nbsp; (b) $1+4x+6x^2+4x^3+x^4$ &nbsp; (c) $1041$ dinar", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=4, subtopic="SL 5.11", difficulty="Easy", pdf_page=5, parts=[],
 statement=r"Find the area completely enclosed by the curves $y=e^x$, $y=-e^x$, and the lines $x=-1$ and $x=1$.",
 steps=[step("", r"Set up the integral", ["(M1)"], r"$\displaystyle\int_{-1}^1\left(e^x-(-e^x)\right)dx=2\int_{-1}^1e^x\,dx$"),
        step("", r"Integrate", ["(A1)"], r"$=2\left[e^x\right]_{-1}^1$"),
        step("", r"Substitute limits", ["(M1)","A1"], r"$=2\left(e-\frac1e\right)=2e-\frac2e$")],
 final=r"$2\left(e-\frac1e\right)$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 4.6", difficulty="Medium", pdf_page=6,
 statement=r"Consider events $A$ and $B$ such that $\mathrm P(A')=\mathrm P(A\cup B)=\dfrac34$ and $\mathrm P(B\mid A)=\dfrac23$.",
 parts=[P("(a)", 3, r"Find $\mathrm P(A\cap B)$."), P("(b)", 3, r"Show that events $A$ and $B$ are independent.")],
 steps=[step("(a)", r"Complement", ["(A1)"], r"$\mathrm P(A)=\frac14$"),
        step("(a)", r"Conditional probability", ["(M1)","A1"], r"$\mathrm P(A\cap B)=\mathrm P(B\mid A)\mathrm P(A)=\frac23\cdot\frac14=\frac16$"),
        step("(b)", r"Addition rule", ["M1","A1"], r"$\frac34=\frac14+\mathrm P(B)-\frac16\Rightarrow\mathrm P(B)=\frac23$"),
        step("(b)", r"Independence", ["R1"], r"$\mathrm P(B\mid A)=\frac23=\mathrm P(B)$ (equivalently $\mathrm P(A)\mathrm P(B)=\frac16=\mathrm P(A\cap B)$), so $A$ and $B$ are independent.")],
 final=r"(a) $\frac16$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=8, subtopic="SL 1.3", difficulty="Medium", pdf_page=7, secondary=["SL 4.3"],
 statement=r"Consider a sequence of ten rectangular picture frames $F_1,F_2,\dots,F_{10}$. Picture frame $F_1$ has width $4$ cm and height $5$ cm. The width and height of picture frame $F_n$ are each increased by $50\%$ to generate the width and height of the next picture frame $F_{n+1}$, for $n\in\mathbb{Z}^+$, $1\le n\le9$.",
 parts=[P("(a)", 5, r"(i) Show that the area of picture frame $F_n$ is $20\left(\frac94\right)^{n-1}\ \text{cm}^2$. (ii) Hence, find the mean area of the ten picture frames, giving your answer in the form $p\left(\left(\frac94\right)^a-1\right)\text{cm}^2$, where $p\in\mathbb{Q}^+$, $a\in\mathbb{Z}^+$."),
        P("(b)", 3, r"Find the median area of the ten picture frames, giving your answer in the form $q\left(\frac94\right)^4\ \text{cm}^2$, where $q\in\mathbb{Q}^+$.")],
 steps=[step("(a)(i)", r"Geometric areas", ["M1","A1","AG"], r"Width and height each have ratio $\frac32$, so area has first term $20$ and ratio $\frac94$: $4\left(\frac32\right)^{n-1}\times5\left(\frac32\right)^{n-1}=20\left(\frac94\right)^{n-1}$"),
        step("(a)(ii)", r"Sum of ten terms", ["(M1)","(A1)"], r"$S_{10}=\dfrac{20\left(\left(\frac94\right)^{10}-1\right)}{\frac94-1}=16\left(\left(\frac94\right)^{10}-1\right)$"),
        step("(a)(ii)", r"Mean", ["A1"], r"$\dfrac{S_{10}}{10}=\dfrac85\left(\left(\frac94\right)^{10}-1\right)$"),
        step("(b)", r"Median is the mean of the 5th and 6th areas", ["(M1)","(A1)"], r"$\dfrac{20\left(\frac94\right)^4+20\left(\frac94\right)^5}2=10\left(\frac94\right)^4\left(1+\frac94\right)$"),
        step("(b)", r"Simplify", ["A1"], r"$=\dfrac{65}2\left(\frac94\right)^4$")],
 final=r"(a)(ii) $\frac85\left(\left(\frac94\right)^{10}-1\right)$ &nbsp; (b) $\frac{65}2\left(\frac94\right)^4$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="AHL 3.14", difficulty="Medium", pdf_page=8, secondary=["AHL 3.13"], parts=[],
 statement=r"The line $L_1$ has vector equation $\boldsymbol r=4\boldsymbol i-\boldsymbol k+\lambda(a\boldsymbol j+\boldsymbol k)$, where $a,\lambda\in\mathbb{R}$. The line $L_2$ has vector equation $\boldsymbol r=\boldsymbol i-b\boldsymbol k+\mu(\boldsymbol i+2\boldsymbol j+3\boldsymbol k)$, where $b,\mu\in\mathbb{R}$. The lines $L_1$ and $L_2$ are perpendicular and intersect at a unique point. Find the value of $a$ and the value of $b$.",
 steps=[step("", r"Direction vectors perpendicular", ["(A1)","(M1)","A1"], r"$(0,a,1)\cdot(1,2,3)=2a+3=0\Rightarrow a=-\frac32$"),
        step("", r"Equate components", ["(A1)"], r"$4=1+\mu$, $\ -\frac32\lambda=2\mu$, $\ -1+\lambda=-b+3\mu$"),
        step("", r"Solve", ["(M1)","A1"], r"$\mu=3$, $\lambda=-4$, so $-5=-b+9\Rightarrow b=14$")],
 final=r"$a=-\frac32$, $b=14$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 1.13", difficulty="Medium", pdf_page=9,
 statement=r"Consider the complex number $z=3^{i-1}$.",
 parts=[P("(a)", 1, r"Write the integer $3$ in the form $e^a$ where $a\in\mathbb{R}$."),
        P("(b)", 4, r"Hence, giving your answers in the form $p\cos(\ln q)$ where $p,q\in\mathbb{Q}^+$, find (i) $\mathrm{Re}(z)$; (ii) $\mathrm{Re}\left(\dfrac1z\right)$.")],
 steps=[step("(a)", r"Exponential form", ["A1"], r"$3=e^{\ln3}$"),
        step("(b)(i)", r"Euler form", ["(A1)","A1"], r"$z=3^{-1}\cdot3^i=\frac13e^{i\ln3}$, so $\mathrm{Re}(z)=\frac13\cos(\ln3)$"),
        step("(b)(ii)", r"Reciprocal", ["(A1)","A1"], r"$\dfrac1z=3e^{-i\ln3}$, so $\mathrm{Re}\left(\frac1z\right)=3\cos(-\ln3)=3\cos(\ln3)$")],
 final=r"(a) $e^{\ln3}$ &nbsp; (b) $\frac13\cos(\ln3)$; $3\cos(\ln3)$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 1.15", difficulty="Medium", pdf_page=10, secondary=["SL 1.5"],
 statement=r"Seema claims that $n>\log_2n$ for $n\in\mathbb{Z}^+$.",
 parts=[P("(a)", 2, r"Show that $1+\log_2n\ge\log_2(n+1)$ for $n\in\mathbb{Z}^+$."),
        P("(b)", 5, r"Use mathematical induction and the result from part (a) to prove that Seema's claim is valid.")],
 steps=[step("(a)", r"Combine logs", ["A1","R1","AG"], r"$1+\log_2n=\log_2(2n)$, and $2n\ge n+1$ for $n\ge1$; since $\log_2$ is increasing, $\log_2(2n)\ge\log_2(n+1)$."),
        step("(b)", r"Base case", ["R1"], r"$n=1$: $\log_21=0<1$, so true for $n=1$."),
        step("(b)", r"Assume true for $n=k$", ["M1"], r"$k>\log_2k$"),
        step("(b)", r"Inductive step", ["M1","A1"], r"$k+1>1+\log_2k\ge\log_2(k+1)$ by part (a)"),
        step("(b)", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb{Z}^+$.")],
 final=r"Proof by induction", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 5.18", difficulty="Hard", pdf_page=11, parts=[],
 statement=r"Consider the homogeneous differential equation $\dfrac{dy}{dx}=\dfrac{x-y}{x+y}$, where $x>0$ and $y\ne-x$. It is given that $y=0$ when $x=2$. By using the substitution $y=vx$, show that the solution of the differential equation is $x^2-2xy-y^2=4$.",
 steps=[step("", r"Substitute $y=vx$", ["(A1)"], r"$v+x\dfrac{dv}{dx}=\dfrac{1-v}{1+v}\Rightarrow x\dfrac{dv}{dx}=\dfrac{1-2v-v^2}{1+v}$"),
        step("", r"Separate variables", ["(M1)","A1"], r"$\displaystyle\int\frac{1+v}{1-2v-v^2}\,dv=\int\frac1x\,dx=\ln x+c$"),
        step("", r"Integrate the left side", ["(M1)","A1"], r"$-\frac12\ln\left|1-2v-v^2\right|=\ln x+c$"),
        step("", r"Use $x=2$, $v=0$", ["(M1)","A1"], r"$c=-\ln2$, so $x^2\left(1-2v-v^2\right)=4$"),
        step("", r"Back-substitute $v=\frac yx$", ["A1","AG"], r"$x^2\left(1-\frac{2y}x-\frac{y^2}{x^2}\right)=4\Rightarrow x^2-2xy-y^2=4$")],
 final=r"$x^2-2xy-y^2=4$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=18, subtopic="SL 2.6", difficulty="Medium", pdf_page=12, secondary=["SL 2.5", "SL 2.9", "SL 2.7"],
 statement=r"The function $f$ is defined by $f(x)=5(x+1)(x+3)$, where $x\in\mathbb{R}$. The function $g$ is defined by $g(x)=\ln x$, where $x\in\mathbb{R}$, $x>0$.",
 parts=[P("(a)", 4, r"Write $f(x)$ in the form $a(x-h)^2+k$, where $a,h,k\in\mathbb{Z}$."),
        P("(b)", 4, r"Sketch the graph of $y=f(x)$, showing the values of any intercepts with the axes and the coordinates of the vertex."),
        P("(c)", 4, r"Solve the inequality $f(x)\le40$."),
        P("(d)", 3, r"(i) Write down an expression for $(f\circ g)(x)$. (ii) Solve the inequality $(f\circ g)(x)\le40$."),
        P("(e)", 3, r"Find the domain of $g\circ f$.")],
 steps=[step("(a)", r"Vertex from symmetry of the roots", ["(A1)","(M1)","(A1)","A1"], r"$a=5$, $h=\frac{-1-3}2=-2$, $f(-2)=-5$: $f(x)=5(x+2)^2-5$"),
        step("(b)", r"Sketch", ["M1","A1","A1","A1"], r"Concave-up parabola with $x$-intercepts $-3$ and $-1$, $y$-intercept $15$, vertex $(-2,-5)$."),
        step("(c)", r"Rearrange", ["(A1)","(M1)"], r"$5(x+2)^2-5\le40\Rightarrow(x+2)^2\le9$"),
        step("(c)", r"Solve", ["(A1)","A1"], r"Critical values $x=-5,\ 1$, so $-5\le x\le1$"),
        step("(d)(i)", r"Composite", ["A1"], r"$(f\circ g)(x)=5(\ln x+1)(\ln x+3)$"),
        step("(d)(ii)", r"Use part (c)", ["(M1)","A1"], r"$-5\le\ln x\le1\Rightarrow e^{-5}\le x\le e$"),
        step("(e)", r"Need $f(x)>0$", ["(M1)","A1","A1"], r"$(x+1)(x+3)>0\Rightarrow x<-3$ or $x>-1$")],
 final=r"(a) $5(x+2)^2-5$ &nbsp; (c) $-5\le x\le1$ &nbsp; (d) $e^{-5}\le x\le e$ &nbsp; (e) $x<-3$ or $x>-1$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=17, subtopic="AHL 3.18", difficulty="Hard", pdf_page=13, diagrams=[D+"13.png"], secondary=["AHL 3.10", "SL 3.5"],
 statement=r"The plane $\Pi_1$ has equation $x+2y+z=0$ and the plane $\Pi_2$ has equation $x-y-2z=0$. The acute angle between the planes $\Pi_1$ and $\Pi_2$ is $\theta$.",
 parts=[P("(a)", 6, r"Show that $\theta=60^\circ$."),
        P("(b)", 4, r"A third plane $\Pi_3$ is perpendicular to both $\Pi_1$ and $\Pi_2$. The unique point of intersection of all three planes is the point $\mathrm R(5,-5,5)$. Find the Cartesian equation of $\Pi_3$."),
        P("(c)", 7, r"Each of the planes $\Pi_1$ and $\Pi_2$ contains a mirror. A ray of light is directed towards the mirror in $\Pi_1$. The ray of light forms an angle of $45^\circ$ with $\Pi_1$ and meets it at the point P. The ray of light is then reflected towards the mirror in $\Pi_2$, and meets $\Pi_2$ at the point Q. The points P and Q are contained in $\Pi_3$. It is given that $\mathrm{PR}=5$ cm, as shown in the diagram. (i) Using an appropriate compound angle identity, show that $\sin75^\circ=\dfrac{\sqrt2+\sqrt6}4$. (ii) Find QR, giving your answer in the form $p\left(\sqrt q-1\right)$ cm where $p,q\in\mathbb{Z}$.")],
 steps=[step("(a)", r"Normals", ["(A1)"], r"$\boldsymbol n_1=(1,2,1)$, $\boldsymbol n_2=(1,-1,-2)$"),
        step("(a)", r"Scalar product", ["M1","A1","A1"], r"$\boldsymbol n_1\cdot\boldsymbol n_2=1-2-2=-3=\sqrt6\sqrt6\cos\theta$"),
        step("(a)", r"Angle", ["A1","A1","AG"], r"$\cos\theta=-\frac12\Rightarrow120^\circ$ between the normals, so the acute angle between the planes is $60^\circ$."),
        step("(b)", r"Normal of $\Pi_3$", ["M1","(A1)"], r"$\boldsymbol n_1\times\boldsymbol n_2=(-3,3,-3)\parallel(1,-1,1)$"),
        step("(b)", r"Use R", ["(M1)","A1"], r"$x-y+z=5+5+5$, so $x-y+z=15$"),
        step("(c)(i)", r"Compound angle", ["(M1)","A1","AG"], r"$\sin(30^\circ+45^\circ)=\frac12\cdot\frac{\sqrt2}2+\frac{\sqrt3}2\cdot\frac{\sqrt2}2=\dfrac{\sqrt2+\sqrt6}4$"),
        step("(c)(ii)", r"Sine rule in triangle PQR ($\hat R=60^\circ$, $\hat P=45^\circ$, $\hat Q=75^\circ$)", ["(M1)","A1"], r"$\dfrac{\mathrm{QR}}{\sin45^\circ}=\dfrac5{\sin75^\circ}\Rightarrow\mathrm{QR}=\dfrac{5\cdot\frac{\sqrt2}2\cdot4}{\sqrt2+\sqrt6}=\dfrac{10}{1+\sqrt3}$"),
        step("(c)(ii)", r"Rationalise", ["(M1)","A1"], r"$\mathrm{QR}=\dfrac{10(\sqrt3-1)}{3-1}=5\left(\sqrt3-1\right)$ cm")],
 final=r"(b) $x-y+z=15$ &nbsp; (c)(ii) $5\left(\sqrt3-1\right)$ cm", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=19, subtopic="AHL 5.16", difficulty="Hard", pdf_page=15, diagrams=[D+"15.png"], secondary=["AHL 5.17", "AHL 5.19"],
 statement=r"Consider the family of functions $f_n(x)=\cos^nx$, where $x\in\mathbb{R}$ and $n\in\mathbb{N}$.",
 parts=[P("(a)", 4, r"By writing $\cos^nx$ as $\cos^{n-1}x\cos x$, show that $\displaystyle\int\cos^nx\,dx=\cos^{n-1}x\sin x+(n-1)\int\cos^{n-2}x\,dx-(n-1)\int\cos^nx\,dx$ for $n>1$."),
        P("(b)", 2, r"Hence, show that $\displaystyle\int f_n(x)\,dx=\frac1n\cos^{n-1}x\sin x+\frac{n-1}n\int f_{n-2}(x)\,dx$ for $n>1$."),
        P("(c)", 4, r"Hence, find an expression for $\displaystyle\int\cos^4x\,dx$, giving your answer in the form $p\cos^3x\sin x+q\cos x\sin x+rx+c$ where $p,q,r\in\mathbb{Q}^+$."),
        P("(d)", 4, r"The region R is enclosed by the graph of $y=\cos^2x$ and the $x$-axis where $-\frac\pi2\le x\le\frac\pi2$, as shown in the diagram. The region R is rotated by $2\pi$ radians around the $x$-axis to form a solid of revolution. Find the volume of the solid."),
        P("(e)", 5, r"(i) Find the Maclaurin series of $f_n(x)$ up to the term in $x^2$. (ii) Hence or otherwise, find $\displaystyle\lim_{x\to0}\frac{f_n(x)-1}{x^2}$ in terms of $n$.")],
 steps=[step("(a)", r"Integration by parts", ["M1"], r"$u=\cos^{n-1}x$, $v'=\cos x$: $u'=-(n-1)\cos^{n-2}x\sin x$, $v=\sin x$"),
        step("(a)", r"Apply", ["A1","A1"], r"$\displaystyle\int\cos^nx\,dx=\cos^{n-1}x\sin x+(n-1)\int\cos^{n-2}x\sin^2x\,dx$"),
        step("(a)", r"Use $\sin^2x=1-\cos^2x$", ["A1","AG"], r"$=\cos^{n-1}x\sin x+(n-1)\displaystyle\int\cos^{n-2}x\,dx-(n-1)\int\cos^nx\,dx$"),
        step("(b)", r"Collect the $\int\cos^nx\,dx$ terms", ["M1","A1","AG"], r"$n\displaystyle\int f_n\,dx=\cos^{n-1}x\sin x+(n-1)\int f_{n-2}\,dx$; divide by $n$."),
        step("(c)", r"Apply with $n=4$", ["(M1)"], r"$\displaystyle\int\cos^4x\,dx=\frac14\cos^3x\sin x+\frac34\int\cos^2x\,dx$"),
        step("(c)", r"Apply with $n=2$", ["(M1)","(A1)"], r"$\displaystyle\int\cos^2x\,dx=\frac12\cos x\sin x+\frac12x$"),
        step("(c)", r"Combine", ["A1"], r"$\dfrac14\cos^3x\sin x+\dfrac38\cos x\sin x+\dfrac38x+c$"),
        step("(d)", r"Volume integral", ["(M1)","(A1)"], r"$V=\pi\displaystyle\int_{-\pi/2}^{\pi/2}\cos^4x\,dx$"),
        step("(d)", r"Use part (c); the sine terms vanish at $\pm\frac\pi2$", ["(M1)","A1"], r"$V=\pi\left(\frac38\cdot\frac\pi2-\frac38\cdot\left(-\frac\pi2\right)\right)=\dfrac{3\pi^2}8$"),
        step("(e)(i)", r"Raise the series for $\cos x$ to the power $n$", ["(M1)","A2"], r"$f_n(x)=\left(1-\frac{x^2}2+\dots\right)^n=1-\dfrac{nx^2}2+\dots$"),
        step("(e)(ii)", r"Limit", ["(M1)","A1"], r"$\displaystyle\lim_{x\to0}\frac{-\frac{nx^2}2+\dots}{x^2}=-\frac n2$")],
 final=r"(c) $\frac14\cos^3x\sin x+\frac38\cos x\sin x+\frac38x+c$ &nbsp; (d) $\frac{3\pi^2}8$ &nbsp; (e) $1-\frac{nx^2}2$; $-\frac n2$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
