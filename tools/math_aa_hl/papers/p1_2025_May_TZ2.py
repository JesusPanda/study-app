from common import *
A = dict(year=2025, session="May", paper="P1", tz="TZ2", section="A", calculator=False)
B = dict(year=2025, session="May", paper="P1", tz="TZ2", section="B", calculator=False)
D = "assets/pages/math-aa/2025-May-P1-TZ2_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 2.8", difficulty="Easy", pdf_page=3, diagrams=[D+"3.png"], secondary=["SL 2.11"],
 statement=r"The function $f$ is defined by $f(x)=\dfrac{3x-2}{2x+1}$ for $x\in\mathbb{R}$, $x\ne-\frac12$. The diagram shows part of the graph of $y=f(x)$.",
 parts=[P("(a)", 1, r"Write down the value of $f(0)$."), P("(b)", 1, r"Write down the equation of the horizontal asymptote."),
        P("(c)", 3, r"The function $g$ is defined by $g(x)=-f(x)$ for $x\ge0$. Find the range of $g$.")],
 steps=[step("(a)", r"Substitute", ["A1"], r"$f(0)=-2$"),
        step("(b)", r"Ratio of leading coefficients", ["A1"], r"$y=\frac32$"),
        step("(c)", r"Reflect in the $x$-axis", ["(M1)","A1"], r"$g(0)=2$, and $g(x)\to-\frac32$ as $x\to\infty$"),
        step("(c)", r"Range", ["A1"], r"$-\frac32<y\le2$")],
 final=r"(a) $-2$ &nbsp; (b) $y=\frac32$ &nbsp; (c) $-\frac32<g(x)\le2$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="AHL 3.14", difficulty="Easy", pdf_page=5,
 statement=r"The line $L_1$ is defined by the Cartesian equation $\dfrac{x-1}2=\dfrac{y+2}3=z$. A second line $L_2$ is defined by $\boldsymbol r=\begin{pmatrix}0\\4\\-8\end{pmatrix}+t\begin{pmatrix}1\\0\\2\end{pmatrix}$, where $t\in\mathbb{R}$.",
 parts=[P("(a)", 2, r"Find a vector equation of $L_1$."), P("(b)", 3, r"Find the coordinates of the point where $L_1$ and $L_2$ intersect.")],
 steps=[step("(a)", r"Set equal to a parameter", ["(M1)","A1"], r"$\boldsymbol r=\begin{pmatrix}1\\-2\\0\end{pmatrix}+\lambda\begin{pmatrix}2\\3\\1\end{pmatrix}$"),
        step("(b)", r"Equate components", ["(M1)","(A1)"], r"$-2+3\lambda=4\Rightarrow\lambda=2$; then $t=1+2\lambda=5$ (check: $z$: $2=-8+10$)"),
        step("(b)", r"Point", ["A1"], r"$(5,4,2)$")],
 final=r"(b) $(5,4,2)$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 3.5", difficulty="Medium", pdf_page=6, diagrams=[D+"6.png"], secondary=["SL 3.6", "SL 3.2"],
 statement=r"The diagram shows a non-right angled triangle ABC with $\mathrm{AB}=5$, $\mathrm{BC}=6\sqrt2$, $\mathrm{A\hat CB}=\theta$ and $\mathrm{B\hat AC}=2\theta$, where $0<\theta<\frac\pi2$.",
 parts=[P("(a)", 3, r"Using the sine rule, show that $\cos\theta=\dfrac{3\sqrt2}5$."), P("(b)", 2, r"Hence, find $\sin\theta$."),
        P("(c)", 2, r"Point D is located on [AC] such that the area of triangle BCD is $2\sqrt{14}$. Find DC.")],
 steps=[step("(a)", r"Sine rule", ["(A1)"], r"$\dfrac{\sin\theta}5=\dfrac{\sin2\theta}{6\sqrt2}$"),
        step("(a)", r"Double angle", ["(M1)","A1","AG"], r"$6\sqrt2\sin\theta=10\sin\theta\cos\theta\Rightarrow\cos\theta=\dfrac{6\sqrt2}{10}=\dfrac{3\sqrt2}5$"),
        step("(b)", r"Pythagorean identity", ["(M1)","A1"], r"$\sin^2\theta=1-\frac{18}{25}=\frac7{25}\Rightarrow\sin\theta=\dfrac{\sqrt7}5$"),
        step("(c)", r"Area of BCD", ["(A1)","A1"], r"$\frac12\cdot6\sqrt2\cdot\mathrm{DC}\cdot\frac{\sqrt7}5=2\sqrt{14}\Rightarrow\mathrm{DC}=\dfrac{10}3$")],
 final=r"(b) $\frac{\sqrt7}5$ &nbsp; (c) $\frac{10}3$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 4.6", difficulty="Medium", pdf_page=7,
 statement=r"Events $A$ and $B$ are such that $\mathrm P(A\cup B)=\dfrac58$ and $\mathrm P(A\cap B')=\dfrac7{24}$.",
 parts=[P("(a)", 3, r"Find $\mathrm P(B)$."), P("(b)", 4, r"Given that events $A$ and $B$ are independent, find $\mathrm P(A'\mid B)$.")],
 steps=[step("(a)", r"Venn diagram / addition", ["(M1)","(A1)"], r"$\mathrm P(A\cup B)=\mathrm P(A\cap B')+\mathrm P(B)$"),
        step("(a)", r"Solve", ["A1"], r"$\mathrm P(B)=\frac58-\frac7{24}=\frac8{24}=\frac13$"),
        step("(b)", r"Find $\mathrm P(A)$ using independence", ["M1","(A1)"], r"$\mathrm P(A)\cdot\frac23=\frac7{24}\Rightarrow\mathrm P(A)=\frac7{16}$"),
        step("(b)", r"Independence gives $\mathrm P(A'\mid B)=\mathrm P(A')$", ["(A1)","A1"], r"$\mathrm P(A'\mid B)=1-\frac7{16}=\frac9{16}$")],
 final=r"(a) $\frac13$ &nbsp; (b) $\frac9{16}$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 2.7", difficulty="Medium", pdf_page=8,
 statement=r"The quadratic equation $x^2+kx+15-k=0$ has two distinct real roots.",
 parts=[P("(a)", 5, r"Find the possible values of $k$."),
        P("(b)", 2, r"Find the possible values of $k$ in the case where the two distinct real roots are both positive or both negative.")],
 steps=[step("(a)", r"Discriminant positive", ["(M1)","A1"], r"$k^2-4(15-k)>0\Rightarrow k^2+4k-60>0$"),
        step("(a)", r"Critical values", ["(M1)","A1"], r"$(k+10)(k-6)=0\Rightarrow k=-10,\ 6$"),
        step("(a)", r"Solve", ["A1"], r"$k<-10$ or $k>6$"),
        step("(b)", r"Same sign needs positive product of roots", ["(M1)","A1"], r"$15-k>0\Rightarrow k<15$, so $k<-10$ or $6<k<15$")],
 final=r"(a) $k<-10$ or $k>6$ &nbsp; (b) $k<-10$ or $6<k<15$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="SL 5.8", difficulty="Hard", pdf_page=9, secondary=["SL 5.6"],
 statement=r"Consider the function $f(x)=\sqrt{x^2\ln x+4-x^2}$, where $x\in\mathbb{R}$, $x>0$.",
 parts=[P("(a)", 1, r"Show that the distance, $l$, between the origin and any point on the graph of $f$ is given by $l=\sqrt{x^2\ln x+4}$."),
        P("(b)", 6, r"Hence, find the $x$-coordinate of the point on the graph of $f$ which is closest to the origin.")],
 steps=[step("(a)", r"Distance formula", ["A1","AG"], r"$l^2=x^2+\left(x^2\ln x+4-x^2\right)=x^2\ln x+4$"),
        step("(b)", r"Set $\frac{dl}{dx}=0$", ["(M1)"], r"$\dfrac{dl}{dx}=\frac12\left(x^2\ln x+4\right)^{-\frac12}\cdot\dfrac{d}{dx}\left(x^2\ln x+4\right)$"),
        step("(b)", r"Chain and product rules", ["(M1)","(M1)","A1"], r"$\dfrac{d}{dx}\left(x^2\ln x+4\right)=x^2\cdot\frac1x+2x\ln x=x+2x\ln x$"),
        step("(b)", r"Solve", ["A1","A1"], r"$x(1+2\ln x)=0\Rightarrow\ln x=-\frac12\Rightarrow x=e^{-\frac12}=\dfrac1{\sqrt e}$")],
 final=r"$x=e^{-\frac12}$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 2.12", difficulty="Medium", pdf_page=10, parts=[],
 statement=r"It is given that $x^4+px^3-2x^2+qx-3$ is exactly divisible by $(x+1)^2$. Find the value of $p$ and the value of $q$, where $p,q\in\mathbb{R}$.",
 steps=[step("", r"Write as a product of quadratics", ["(M1)","A1"], r"$x^4+px^3-2x^2+qx-3=(x^2+2x+1)(x^2+bx-3)$"),
        step("", r"Compare coefficients", ["(M1)","(A1)"], r"$x^2$: $-2=2b+1-3\Rightarrow b=0$"),
        step("", r"Values", ["A1"], r"$p=b+2=2$, $q=b-6=-6$")],
 final=r"$p=2$, $q=-6$", ms_notes=r"Alternatively use $f(-1)=0$ and $f'(-1)=0$.")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 3.9", difficulty="Hard", pdf_page=11, secondary=["AHL 3.10"],
 statement=r"Consider the function $f(x)=\arccos x$ for $-1\le x\le1$.",
 parts=[P("(a)", 2, r"Sketch the graph of $y=f(x)$. On your sketch clearly indicate the $y$-intercept and coordinates of the end points."),
        P("(b)", 6, r"Solve $\arccos(x)+\arccos\left(x\sqrt3\right)=\dfrac{3\pi}2$, for $-\dfrac1{\sqrt3}\le x\le\dfrac1{\sqrt3}$.")],
 steps=[step("(a)", r"Sketch", ["A2"], r"Decreasing curve from $(-1,\pi)$ to $(1,0)$ with $y$-intercept $\frac\pi2$."),
        step("(b)", r"Take cosine of both sides; compound angle", ["(M1)","(M1)"], r"$\cos(\arccos x)\cos\left(\arccos x\sqrt3\right)-\sin(\arccos x)\sin\left(\arccos x\sqrt3\right)=\cos\frac{3\pi}2$"),
        step("(b)", r"Use $\sin(\arccos u)=\sqrt{1-u^2}$", ["A1","(A1)"], r"$\sqrt3x^2-\sqrt{1-x^2}\sqrt{1-3x^2}=0$"),
        step("(b)", r"Square", ["(M1)"], r"$3x^4=1-4x^2+3x^4\Rightarrow x=\pm\frac12$"),
        step("(b)", r"Reject", ["A1"], r"For $x=\frac12$ both arccos values are below $\frac\pi2$, so the sum is less than $\pi$. Hence $x=-\frac12$ (check: $\frac{2\pi}3+\frac{5\pi}6=\frac{3\pi}2$).")],
 final=r"(b) $x=-\frac12$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=6, subtopic="AHL 1.15", difficulty="Medium", pdf_page=12, parts=[],
 statement=r"Prove by contradiction that $\dfrac1{x(1-x)}\ge4$ for $x\in\mathbb{R}$, $0<x<1$.",
 steps=[step("", r"Assume the opposite", ["M1"], r"Assume $\dfrac1{x(1-x)}<4$ for some $0<x<1$."),
        step("", r"Sign of the denominator", ["R1"], r"$x>0$ and $1-x>0$, so $x(1-x)>0$"),
        step("", r"Form a quadratic inequality", ["(M1)","A1"], r"$1<4x(1-x)\Rightarrow4x^2-4x+1<0$"),
        step("", r"Contradiction", ["A1","R1","AG"], r"$(2x-1)^2<0$, which is impossible. Hence $\dfrac1{x(1-x)}\ge4$.")],
 final=r"Proof by contradiction", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=17, subtopic="SL 2.5", difficulty="Medium", pdf_page=13, diagrams=[D+"13.png"], secondary=["SL 1.5", "SL 2.11", "SL 5.11"],
 statement=r"The function $f$ is defined by $f(x)=4^x$, where $x\in\mathbb{R}$. The function $g$ is defined by $g(x)=1+\log_2x$, where $x\in\mathbb{R}^+$. The function $h$ is defined by $h(x)=\dfrac{4x^2}{2x+1}$, $x\ne-\frac12$. Let $R$ be the region enclosed by the graph of $h$ and the $x$-axis, between the lines $x=1$ and $x=3$.",
 parts=[P("(a)", 3, r"Find $f^{-1}(8)$. Express your answer in the form $\frac pq$ where $p,q\in\mathbb{Z}$."),
        P("(b)", 4, r"(i) Find an expression for $g^{-1}(x)$. (ii) Describe a sequence of transformations that transforms the graph of $y=g^{-1}(x)$ to the graph of $y=f(x)$."),
        P("(c)", 3, r"Show that $(f\circ g)(x)=4x^2$."),
        P("(d)", 7, r"(i) Show that $2x-1+\dfrac1{2x+1}=\dfrac{4x^2}{2x+1}$. (ii) Hence or otherwise, find the area of $R$, giving your answer in the form $p+q\ln r$, where $p,q,r\in\mathbb{Q}^+$.")],
 steps=[step("(a)", r"Solve $4^x=8$", ["(A1)","(M1)","A1"], r"$2^{2x}=2^3\Rightarrow f^{-1}(8)=\frac32$"),
        step("(b)(i)", r"Interchange $x$ and $y$", ["(M1)","A1"], r"$x=1+\log_2y\Rightarrow g^{-1}(x)=2^{x-1}$"),
        step("(b)(ii)", r"Transformations", ["A1","A1"], r"Translate $1$ unit left (giving $2^x$), then stretch horizontally with scale factor $\frac12$ (giving $2^{2x}=4^x$)."),
        step("(c)", r"Composite", ["M1","(A1)","A1","AG"], r"$f(1+\log_2x)=4\cdot4^{\log_2x}=4\cdot2^{2\log_2x}=4\cdot2^{\log_2x^2}=4x^2$"),
        step("(d)(i)", r"Common denominator", ["(A1)","A1","AG"], r"$\dfrac{(2x-1)(2x+1)+1}{2x+1}=\dfrac{4x^2-1+1}{2x+1}=\dfrac{4x^2}{2x+1}$"),
        step("(d)(ii)", r"Integrate", ["(M1)","A1","A1"], r"$\displaystyle\int_1^3\left(2x-1+\frac1{2x+1}\right)dx=\left[x^2-x+\tfrac12\ln(2x+1)\right]_1^3$"),
        step("(d)(ii)", r"Substitute limits", ["(M1)","A1"], r"$\left(6+\frac12\ln7\right)-\left(0+\frac12\ln3\right)=6+\frac12\ln\frac73$")],
 final=r"(a) $\frac32$ &nbsp; (b)(i) $2^{x-1}$ &nbsp; (d)(ii) $6+\frac12\ln\frac73$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=17, subtopic="AHL 1.10", difficulty="Hard", pdf_page=14,
 statement=r"Consider the expression $(1+px)(1+qx)^{-1}$, where $p,q\in\mathbb{Q}$.",
 parts=[P("(a)", 4, r"Find the first four terms in the binomial expansion of $\sqrt{1+5x}$ in ascending powers of $x$."),
        P("(b)", 3, r"Find the expansion of $(1+px)(1+qx)^{-1}$ in ascending powers of $x$, up to and including the term in $x^2$."),
        P("(c)", 4, r"The expansions found in parts (a) and (b) are identical up to the first three terms, for a value of $p$ and a value of $q$. Show that $q=\frac54$."),
        P("(d)", 6, r"The expression $\dfrac{1+px}{1+qx}$, with $p=\frac{15}4$ and $q=\frac54$, can be used as an approximation for $\sqrt{1+5x}$ where $|x|<\frac15$. (i) Hence, by finding a suitable value for $x$, find the approximation for $\sqrt{1.2}$ in the form $\frac mn$, where $m,n\in\mathbb{Z}$. (ii) Now consider the approximation for $\frac{\sqrt5}2$. Explain why the approximation for $\frac{\sqrt5}2$ is not as accurate as the approximation for $\sqrt{1.2}$.")],
 steps=[step("(a)", r"Binomial with $n=\frac12$", ["(M1)","(A1)"], r"$1+\frac12(5x)+\dfrac{\frac12\left(-\frac12\right)}{2!}(5x)^2+\dfrac{\frac12\left(-\frac12\right)\left(-\frac32\right)}{3!}(5x)^3$"),
        step("(a)", r"Simplify", ["A1","A1"], r"$1+\frac52x-\frac{25}8x^2+\frac{125}{16}x^3$"),
        step("(b)", r"Expand $(1+qx)^{-1}$", ["A1"], r"$1-qx+q^2x^2+\dots$"),
        step("(b)", r"Multiply", ["(M1)","A1"], r"$1+(p-q)x+\left(q^2-pq\right)x^2+\dots$"),
        step("(c)", r"Equate coefficients", ["(M1)","A1"], r"$p-q=\frac52$ and $q^2-pq=-\frac{25}8$"),
        step("(c)", r"Solve", ["(M1)","A1","AG"], r"$q(q-p)=-\frac52q=-\frac{25}8\Rightarrow q=\frac54$"),
        step("(d)(i)", r"Choose $x$", ["(M1)","A1"], r"$1+5x=1.2\Rightarrow x=\frac1{25}$"),
        step("(d)(i)", r"Substitute", ["(M1)","A1"], r"$\dfrac{1+\frac{15}4\cdot\frac1{25}}{1+\frac54\cdot\frac1{25}}=\dfrac{115}{105}=\dfrac{23}{21}$"),
        step("(d)(ii)", r"Compare values of $x$", ["A1","R1","AG"], r"$\frac{\sqrt5}2=\sqrt{1.25}$ needs $x=\frac1{20}$, and $\frac1{20}>\frac1{25}$ is further from $0$, so the approximation is less accurate.")],
 final=r"(a) $1+\frac52x-\frac{25}8x^2+\frac{125}{16}x^3$ &nbsp; (b) $1+(p-q)x+(q^2-pq)x^2$ &nbsp; (d)(i) $\frac{23}{21}$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=19, subtopic="AHL 1.14", difficulty="Hard", pdf_page=15, secondary=["AHL 1.12", "AHL 1.13", "AHL 2.12"],
 statement=r"Let $z_1$ and $z_2$ be the square roots of $-1-\sqrt3i$, where $\mathrm{Re}(z_1)>0$. Let $z_3$ and $z_4$ be the square roots of $-1+\sqrt3i$, where $\mathrm{Re}(z_3)>0$.",
 parts=[P("(a)", 4, r"Solve $z^2=-1-\sqrt3i$, giving your answers in the form $z=r(\cos\theta+i\sin\theta)$."),
        P("(b)", 4, r"Expressing your answers in the form $z=a+bi$, where $a,b\in\mathbb{R}$, (i) find $z_1$ and $z_2$; (ii) deduce $z_3$ and $z_4$."),
        P("(c)", 4, r"The four roots $z_1,z_2,z_3$ and $z_4$ are represented by the points A, B, C and D respectively on an Argand diagram. (i) Plot the points A, B, C and D on an Argand diagram. (ii) Find the area of the polygon formed by these four points."),
        P("(d)", 3, r"The four roots $z_1,z_2,z_3$ and $z_4$ satisfy the equation $z^4+2z^2+4=0$. The four roots $\frac1{z_1},\frac1{z_2},\frac1{z_3}$ and $\frac1{z_4}$ satisfy the equation $pw^4+qw^2+r=0$ where $p,q,r\in\mathbb{Z}$. Find the value of $p$, $q$ and $r$."),
        P("(e)", 4, r"The four roots $\frac1{z_1},\frac1{z_2},\frac1{z_3}$ and $\frac1{z_4}$ are represented by the points E, F, G and H respectively on an Argand diagram. (i) Find $\frac1{z_1}$ in the form $z=a+bi$, where $a,b\in\mathbb{R}$. (ii) Hence, deduce the area of the polygon formed by these four points.")],
 steps=[step("(a)", r"Modulus-argument form", ["A1"], r"$z^2=2\operatorname{cis}\left(-\frac{2\pi}3+2k\pi\right)$"),
        step("(a)", r"De Moivre", ["M1","A1","A1"], r"$z=\sqrt2\operatorname{cis}\left(-\frac\pi3\right)$ or $z=\sqrt2\operatorname{cis}\left(\frac{2\pi}3\right)$"),
        step("(b)(i)", r"Cartesian form", ["A1","A1"], r"$z_1=\frac{\sqrt2}2-\frac{\sqrt6}2i$, $z_2=-\frac{\sqrt2}2+\frac{\sqrt6}2i$"),
        step("(b)(ii)", r"Conjugates", ["A1","A1"], r"$z_3=z_1^*=\frac{\sqrt2}2+\frac{\sqrt6}2i$, $z_4=z_2^*=-\frac{\sqrt2}2-\frac{\sqrt6}2i$"),
        step("(c)(i)", r"Plot", ["A2"], r"The four points form a rectangle centred at the origin."),
        step("(c)(ii)", r"Side lengths", ["(M1)","A1"], r"Width $2\cdot\frac{\sqrt2}2=\sqrt2$, length $2\cdot\frac{\sqrt6}2=\sqrt6$; area $\sqrt{12}=2\sqrt3$"),
        step("(d)", r"Substitute $z=\frac1w$", ["(M1)","(A1)"], r"$\dfrac1{w^4}+\dfrac2{w^2}+4=0\Rightarrow4w^4+2w^2+1=0$"),
        step("(d)", r"Values", ["A1"], r"$p=4$, $q=2$, $r=1$"),
        step("(e)(i)", r"Reciprocal via conjugate", ["M1","A1"], r"$\dfrac1{z_1}=\dfrac{z_1^*}{|z_1|^2}=\dfrac{\frac{\sqrt2}2+\frac{\sqrt6}2i}2=\dfrac{\sqrt2}4+\dfrac{\sqrt6}4i$"),
        step("(e)(ii)", r"Enlargement by scale factor $\frac12$", ["(M1)","A1"], r"Area $=\frac{2\sqrt3}4=\frac{\sqrt3}2$")],
 final=r"(c)(ii) $2\sqrt3$ &nbsp; (d) $p=4,q=2,r=1$ &nbsp; (e) $\frac{\sqrt2}4+\frac{\sqrt6}4i$; $\frac{\sqrt3}2$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
