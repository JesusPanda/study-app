from common import *
A = dict(year=2024, session="Nov", paper="P1", tz="", section="A", calculator=False)
B = dict(year=2024, session="Nov", paper="P1", tz="", section="B", calculator=False)
D = "assets/pages/math-aa/2024-Nov-P1_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 3.4", difficulty="Easy", pdf_page=3, diagrams=[D+"3.png"],
 statement=r"Points A and B lie on a circle with centre O and radius $r$ cm, where $\mathrm{A\hat OB}=1.5$ radians. The area of sector OAB is $48\ \text{cm}^2$.",
 parts=[P("(a)", 3, r"Find the value of $r$."), P("(b)", 2, r"Hence, find the perimeter of sector OAB.")],
 steps=[step("(a)", r"Sector area", ["(A1)"], r"$\frac12r^2(1.5)=48$"),
        step("(a)", r"Solve", ["(M1)","A1"], r"$r^2=64\Rightarrow r=8$ cm"),
        step("(b)", r"Two radii plus arc", ["(M1)","A1"], r"$2r+r\theta=16+8(1.5)=28$ cm")],
 final=r"(a) $r=8$ &nbsp; (b) $28$ cm", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 4.6", difficulty="Easy", pdf_page=5,
 statement=r"Two events $A$ and $B$ are such that $\mathrm P(A)=0.65$, $\mathrm P(B)=0.45$ and $\mathrm P(A\cup B)=0.85$.",
 parts=[P("(a)", 3, r"Find $\mathrm P(A\cap B)$."), P("(b)", 3, r"Find $\mathrm P(A'\mid B')$.")],
 steps=[step("(a)", r"Addition rule", ["(M1)","(A1)","A1"], r"$\mathrm P(A\cap B)=0.65+0.45-0.85=0.25$"),
        step("(b)", r"Neither event", ["(A1)"], r"$\mathrm P(A'\cap B')=1-0.85=0.15$"),
        step("(b)", r"Conditional probability", ["(M1)","A1"], r"$\mathrm P(A'\mid B')=\dfrac{0.15}{0.55}=\dfrac3{11}$")],
 final=r"(a) $0.25$ &nbsp; (b) $\frac3{11}$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=4, subtopic="SL 1.6", difficulty="Easy", pdf_page=6, parts=[],
 statement=r"Prove that $(3n+2)^2-(3n-2)^2$ is a multiple of $12$ for all $n\in\mathbb{Z}^+$.",
 steps=[step("", r"Expand (or difference of two squares)", ["M1","A1"], r"$9n^2+12n+4-(9n^2-12n+4)$, or $(6n)(4)$"),
        step("", r"Simplify", ["A1"], r"$=24n$"),
        step("", r"Conclude", ["R1","AG"], r"$24n=12(2n)$ with $2n\in\mathbb{Z}^+$, so it is a multiple of $12$.")],
 final=r"$(3n+2)^2-(3n-2)^2=24n=12(2n)$", ms_notes=r"Proof by induction is also accepted.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 3.6", difficulty="Medium", pdf_page=7, diagrams=[D+"7.png"], secondary=["SL 3.3"], parts=[],
 statement=r"Triangle ABC has $\mathrm{AB}=4$ cm, $\mathrm{BC}=6$ cm, $\mathrm{AC}=5$ cm and $\mathrm{A\hat BC}=2\theta$. Find the exact value of $\cos\theta$, giving your answer in the form $\dfrac{p\sqrt2}q$, where $p,q\in\mathbb{Z}^+$.",
 steps=[step("", r"Cosine rule", ["(M1)","(A1)"], r"$\cos2\theta=\dfrac{4^2+6^2-5^2}{2\times4\times6}=\dfrac{27}{48}=\dfrac9{16}$"),
        step("", r"Double-angle identity", ["(M1)","A1"], r"$2\cos^2\theta-1=\frac9{16}\Rightarrow\cos^2\theta=\frac{25}{32}$"),
        step("", r"Take the positive root ($\theta$ acute)", ["(A1)","A1"], r"$\cos\theta=\dfrac5{\sqrt{32}}=\dfrac5{4\sqrt2}=\dfrac{5\sqrt2}8$")],
 final=r"$\cos\theta=\dfrac{5\sqrt2}8$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 1.2", difficulty="Easy", pdf_page=8, parts=[],
 statement=r"For a particular arithmetic sequence, $u_{10}=16$ and $S_{25}=100$. Find the value of $k$ such that $u_k=0$.",
 steps=[step("", r"Set up equations", ["(M1)","(A1)"], r"$u_1+9d=16$ and $\frac{25}2(2u_1+24d)=100\Rightarrow u_1+12d=4$"),
        step("", r"Solve simultaneously", ["(M1)","A1"], r"$3d=-12\Rightarrow d=-4$, $u_1=52$"),
        step("", r"Solve $u_k=0$", ["(M1)","A1"], r"$52-4(k-1)=0\Rightarrow k=14$")],
 final=r"$k=14$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="SL 2.7", difficulty="Medium", pdf_page=9, secondary=["SL 2.2"],
 statement=r"",
 parts=[P("(a)", 3, r"Solve $2x^2-15x+18<0$."),
        P("(b)", 2, r"The function $f$ is defined by $f(x)=\sqrt{2x^2-15x+18}$, where $x\in\mathbb{R}$, $x\le k$. Find the greatest value of $k$ for which $f^{-1}$ exists, justifying your answer.")],
 steps=[step("(a)", r"Critical values", ["(M1)","(A1)"], r"$(2x-3)(x-6)=0\Rightarrow x=\frac32,\ 6$"),
        step("(a)", r"Between the roots", ["A1"], r"$\frac32<x<6$"),
        step("(b)", r"Domain and one-to-one", ["A1","R1"], r"$k=\frac32$: we need $2x^2-15x+18\ge0$, so $x\le\frac32$ on the left branch, where $f$ is decreasing and hence one-to-one.")],
 final=r"(a) $\frac32<x<6$ &nbsp; (b) $k=\frac32$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 5.17", difficulty="Medium", pdf_page=10, secondary=["AHL 3.9", "SL 5.5"],
 statement=r"Consider the function $f(x)=\sec\left(x-\frac\pi4\right)$, for $0\le x\le\frac\pi2$.",
 parts=[P("(a)", 3, r"Determine the range of $f$."),
        P("(b)", 4, r"The region bounded by the graph of $y=f(x)$, the $x$-axis and the lines $x=0$ and $x=\frac\pi2$ is rotated $2\pi$ radians about the $x$-axis. Find the volume of revolution generated.")],
 steps=[step("(a)", r"Endpoints and minimum", ["(M1)"], r"$f(0)=f\left(\frac\pi2\right)=\sqrt2$, $f\left(\frac\pi4\right)=1$"),
        step("(a)", r"Range", ["A1","A1"], r"$1\le f(x)\le\sqrt2$"),
        step("(b)", r"Volume integral", ["M1"], r"$V=\pi\displaystyle\int_0^{\pi/2}\sec^2\left(x-\frac\pi4\right)dx$"),
        step("(b)", r"Integrate", ["A1"], r"$=\pi\left[\tan\left(x-\frac\pi4\right)\right]_0^{\pi/2}$"),
        step("(b)", r"Evaluate", ["(A1)","A1"], r"$=\pi\left(\tan\frac\pi4-\tan\left(-\frac\pi4\right)\right)=\pi(1-(-1))=2\pi$")],
 final=r"(a) $1\le f(x)\le\sqrt2$ &nbsp; (b) $2\pi$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 3.13", difficulty="Hard", pdf_page=11, diagrams=[D+"11.png"], secondary=["AHL 3.12"],
 statement=r"The diagram shows two points A and B such that $\overrightarrow{\mathrm{OA}}=\boldsymbol a$, $\overrightarrow{\mathrm{OB}}=\boldsymbol b$. The point P lies on (AB) so that $\overrightarrow{\mathrm{AP}}=\lambda\overrightarrow{\mathrm{AB}}$, where $0<\lambda<1$.",
 parts=[P("(a)", 1, r"Show that $\overrightarrow{\mathrm{OP}}=(1-\lambda)\boldsymbol a+\lambda\boldsymbol b$."),
        P("(b)", 7, r"It is given that $|\boldsymbol a|=1$, $|\boldsymbol b|=2$ and $\boldsymbol a\cdot\boldsymbol b=\frac14$. In the case that $\overrightarrow{\mathrm{OP}}$ is perpendicular to $\overrightarrow{\mathrm{AB}}$, find the value of $\lambda$.")],
 steps=[step("(a)", r"Vector addition", ["A1","AG"], r"$\overrightarrow{\mathrm{OP}}=\boldsymbol a+\lambda(\boldsymbol b-\boldsymbol a)=(1-\lambda)\boldsymbol a+\lambda\boldsymbol b$"),
        step("(b)", r"Perpendicular condition", ["(M1)","A1"], r"$\big((1-\lambda)\boldsymbol a+\lambda\boldsymbol b\big)\cdot(\boldsymbol b-\boldsymbol a)=0$"),
        step("(b)", r"Expand", ["M1","(A1)"], r"$(1-\lambda)\boldsymbol a\cdot\boldsymbol b+\lambda|\boldsymbol b|^2-(1-\lambda)|\boldsymbol a|^2-\lambda\,\boldsymbol a\cdot\boldsymbol b=0$"),
        step("(b)", r"Substitute", ["(M1)","(A1)"], r"$\frac14(1-\lambda)+4\lambda-(1-\lambda)-\frac\lambda4=0\Rightarrow1-\lambda+16\lambda-4+4\lambda-\lambda=0$"),
        step("(b)", r"Solve", ["A1"], r"$18\lambda=3\Rightarrow\lambda=\frac16$")],
 final=r"(b) $\lambda=\frac16$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=9, subtopic="AHL 3.10", difficulty="Hard", pdf_page=12, secondary=["SL 3.8", "SL 3.6"],
 statement=r"",
 parts=[P("(a)", 6, r"Prove that $\tan\left(\theta-\frac\pi4\right)\equiv\dfrac{\sin2\theta-1}{\cos2\theta}$, where $\theta\ne\dfrac{(2n+1)\pi}4$, $n\in\mathbb{Z}$."),
        P("(b)", 3, r"Hence, or otherwise, solve $\dfrac{\sin x-1}{\cos x}=\sqrt3$ for $0\le x\le2\pi$.")],
 steps=[step("(a)", r"Compound-angle identity", ["M1","A1"], r"$\tan\left(\theta-\frac\pi4\right)=\dfrac{\tan\theta-1}{1+\tan\theta}=\dfrac{\sin\theta-\cos\theta}{\cos\theta+\sin\theta}$"),
        step("(a)", r"Multiply by the conjugate $\cos\theta-\sin\theta$", ["M1","M1","A1"], r"$=\dfrac{-\sin^2\theta-\cos^2\theta+2\sin\theta\cos\theta}{\cos^2\theta-\sin^2\theta}$"),
        step("(a)", r"Double-angle identities", ["A1","AG"], r"$=\dfrac{-(1-\sin2\theta)}{\cos2\theta}=\dfrac{\sin2\theta-1}{\cos2\theta}$"),
        step("(b)", r"Let $x=2\theta$", ["M1"], r"$\tan\left(\frac x2-\frac\pi4\right)=\sqrt3$"),
        step("(b)", r"Solve in range", ["A1","A1"], r"$\frac x2-\frac\pi4=\frac\pi3$ (the next value, $\frac{4\pi}3$, gives $x>2\pi$), so $x=\dfrac{7\pi}6$")],
 final=r"(b) $x=\dfrac{7\pi}6$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=17, subtopic="SL 5.8", difficulty="Medium", pdf_page=13, diagrams=[D+"13.png"], secondary=["SL 3.1", "SL 5.3"],
 statement=r"Consider a cylinder of radius $4r$ and height $h$. A smaller cylinder of radius $r$ is removed from the centre to form a hollow cylinder. All lengths are in centimetres. The total surface area of the hollow cylinder, in $\text{cm}^2$, is $S$; its volume, in $\text{cm}^3$, is $V$.",
 parts=[P("(a)", 3, r"Show that $S=30\pi r^2+10\pi rh$."),
        P("(b)", 6, r"The total surface area of the hollow cylinder is $240\pi\ \text{cm}^2$. Show that $V=360\pi r-45\pi r^3$."),
        P("(c)", 2, r"Find an expression for $\dfrac{dV}{dr}$."),
        P("(d)", 3, r"The hollow cylinder has its maximum volume when $r=p\sqrt{\frac23}$, where $p\in\mathbb{Z}^+$. Find the value of $p$."),
        P("(e)", 3, r"Hence, find this maximum volume, giving your answer in the form $q\pi\sqrt{\frac23}$, where $q\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Curved surfaces and the two annular ends", ["(A1)","(A1)","A1","AG"], r"$S=2\left(\pi(4r)^2-\pi r^2\right)+2\pi(4r)h+2\pi rh=30\pi r^2+10\pi rh$"),
        step("(b)", r"Express $h$", ["(M1)","A1"], r"$30\pi r^2+10\pi rh=240\pi\Rightarrow rh=24-3r^2$"),
        step("(b)", r"Volume", ["(M1)","A1"], r"$V=\pi(4r)^2h-\pi r^2h=15\pi r^2h$"),
        step("(b)", r"Substitute", ["(M1)","A1","AG"], r"$V=15\pi r(24-3r^2)=360\pi r-45\pi r^3$"),
        step("(c)", r"Differentiate", ["A1","A1"], r"$\dfrac{dV}{dr}=360\pi-135\pi r^2$"),
        step("(d)", r"Set the derivative to zero", ["M1","A1","A1"], r"$r^2=\dfrac{360}{135}=\dfrac83\Rightarrow r=\sqrt{\frac83}=2\sqrt{\frac23}$, so $p=2$"),
        step("(e)", r"Substitute", ["M1","(A1)","A1"], r"$V=720\pi\sqrt{\frac23}-45\pi\cdot8\cdot\frac23\sqrt{\frac23}=(720-240)\pi\sqrt{\frac23}=480\pi\sqrt{\frac23}$")],
 final=r"(c) $360\pi-135\pi r^2$ &nbsp; (d) $p=2$ &nbsp; (e) $480\pi\sqrt{\frac23}$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=17, subtopic="AHL 5.19", difficulty="Hard", pdf_page=14, secondary=["AHL 5.13", "AHL 5.14"],
 statement=r"A curve is given by the equation $y=\dfrac{e^{2x}-1}{e^{2x}+1}$, $x\in\mathbb{R}$.",
 parts=[P("(a)", 2, r"By applying l'Hôpital's rule or otherwise, show that $\displaystyle\lim_{x\to\infty}\left(\frac{e^{2x}-1}{e^{2x}+1}\right)=1$."),
        P("(b)", 6, r"(i) Show that $\dfrac{dy}{dx}=\dfrac{4e^{2x}}{(e^{2x}+1)^2}$. (ii) Hence, show that $1-y^2=\dfrac{dy}{dx}$."),
        P("(c)", 5, r"(i) By using implicit differentiation and the result in part (b)(ii), show that $\dfrac{d^2y}{dx^2}=2y^3-2y$. (ii) Hence, find an expression for $\dfrac{d^3y}{dx^3}$ in terms of $y$."),
        P("(d)", 4, r"By using your results from parts (b) and (c), find the Maclaurin series for $\dfrac{e^{2x}-1}{e^{2x}+1}$ up to and including the term in $x^3$.")],
 steps=[step("(a)", r"l'Hôpital ($\frac\infty\infty$) or divide by $e^{2x}$", ["(M1)","A1","AG"], r"$\displaystyle\lim_{x\to\infty}\frac{2e^{2x}}{2e^{2x}}=1$ &nbsp; or &nbsp; $\displaystyle\lim_{x\to\infty}\frac{1-e^{-2x}}{1+e^{-2x}}=1$"),
        step("(b)(i)", r"Quotient rule", ["M1","A1","A1","AG"], r"$\dfrac{dy}{dx}=\dfrac{(e^{2x}+1)2e^{2x}-(e^{2x}-1)2e^{2x}}{(e^{2x}+1)^2}=\dfrac{4e^{2x}}{(e^{2x}+1)^2}$"),
        step("(b)(ii)", r"Single fraction", ["M1","(A1)","A1","AG"], r"$1-y^2=\dfrac{(e^{2x}+1)^2-(e^{2x}-1)^2}{(e^{2x}+1)^2}=\dfrac{e^{4x}+2e^{2x}+1-(e^{4x}-2e^{2x}+1)}{(e^{2x}+1)^2}=\dfrac{4e^{2x}}{(e^{2x}+1)^2}$"),
        step("(c)(i)", r"Differentiate $y'=1-y^2$", ["M1","A1","A1","AG"], r"$y''=-2y\,y'=-2y(1-y^2)=2y^3-2y$"),
        step("(c)(ii)", r"Differentiate again", ["A1","A1"], r"$y'''=(6y^2-2)y'=(6y^2-2)(1-y^2)\ (=8y^2-6y^4-2)$"),
        step("(d)", r"Values at $x=0$", ["(M1)","A1"], r"$y(0)=0$, $y'(0)=1$, $y''(0)=0$, $y'''(0)=-2$"),
        step("(d)", r"Maclaurin series", ["M1","A1"], r"$y\approx x+\dfrac{-2}{3!}x^3=x-\dfrac{x^3}3$")],
 final=r"(c)(ii) $(6y^2-2)(1-y^2)$ &nbsp; (d) $x-\frac{x^3}3$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=20, subtopic="AHL 1.14", difficulty="Hard", pdf_page=15, secondary=["AHL 1.13", "SL 1.3"],
 statement=r"Consider the equation $z^4=16i$, where $z\in\mathbb{C}$. The equation has four roots $z_1,z_2,z_3,z_4$, where $z_j=r(\cos\theta_j+i\sin\theta_j)$, $r>0$ and $0\le\theta_1<\theta_2<\theta_3<\theta_4<2\pi$.",
 parts=[P("(a)", 6, r"Find $z_1$, $z_2$, $z_3$ and $z_4$."),
        P("(b)", 3, r"The roots $z_1,z_2,z_3$ and $z_4$ form a geometric sequence. Find the common ratio of the sequence, expressing your answer in Cartesian form."),
        P("(c)", 3, r"The roots $z_1,z_2,z_3$ and $z_4$ are represented by the points A, B, C and D respectively on an Argand diagram. Plot the points A, B, C and D on an Argand diagram."),
        P("(d)", 3, r"The equation $v^4=a+bi$, where $v\in\mathbb{C}$ and $a,b\in\mathbb{R}$, has roots $z_1^*,z_2^*,z_3^*$ and $z_4^*$. Determine the value of $a$ and the value of $b$."),
        P("(e)", 5, r"The midpoint of [AB] is A$'$, the midpoint of [BC] is B$'$, the midpoint of [CD] is C$'$ and the midpoint of [DA] is D$'$. Consider the equation $w^p=2^q$, where $w\in\mathbb{C}$ and $p,q\in\mathbb{Z}^+$. Four of the roots of $w^p=2^q$ are represented by the points A$'$, B$'$, C$'$ and D$'$. Find the least possible value of $p$ and the corresponding value of $q$.")],
 steps=[step("(a)", r"Modulus and argument", ["(A1)","(M1)"], r"$|16i|=16$, $\arg(16i)=\frac\pi2$; by De Moivre $r=2$"),
        step("(a)", r"Roots", ["A1","(M1)","A1","A1"], r"$z=2\operatorname{cis}\left(\frac\pi8+\frac{k\pi}2\right)$: $z_1=2\operatorname{cis}\frac\pi8$, $z_2=2\operatorname{cis}\frac{5\pi}8$, $z_3=2\operatorname{cis}\frac{9\pi}8$, $z_4=2\operatorname{cis}\frac{13\pi}8$"),
        step("(b)", r"Ratio", ["(M1)","(A1)","A1"], r"$\dfrac{z_2}{z_1}=\operatorname{cis}\frac\pi2=i$"),
        step("(c)", r"Argand diagram", ["A1","A1","A1"], r"A in the first quadrant at angle $\frac\pi8$; all four points at distance $2$ from O, separated by $\frac\pi2$ (a square)."),
        step("(d)", r"Conjugate both sides", ["(A1)","(A1)"], r"$(z^*)^4=(z^4)^*=(16i)^*$"),
        step("(d)", r"Values", ["A1"], r"$v^4=-16i$, so $a=0$, $b=-16$"),
        step("(e)", r"Midpoint A$'$", ["A1","A1"], r"$\arg w_1=\frac\pi8+\frac\pi4=\frac{3\pi}8$; $\mathrm{AB}=2\sqrt2\Rightarrow\mathrm{OA'}=\sqrt{4-2}=\sqrt2$, so $w_1=\sqrt2\operatorname{cis}\frac{3\pi}8$"),
        step("(e)", r"Need $p\cdot\frac{3\pi}8$ a multiple of $2\pi$", ["(M1)","A1","A1"], r"Least $p=16$; then $w_1^{16}=(\sqrt2)^{16}=2^8$, so $q=8$")],
 final=r"(a) $2\operatorname{cis}\frac\pi8,\ 2\operatorname{cis}\frac{5\pi}8,\ 2\operatorname{cis}\frac{9\pi}8,\ 2\operatorname{cis}\frac{13\pi}8$ &nbsp; (b) $i$ &nbsp; (d) $a=0$, $b=-16$ &nbsp; (e) $p=16$, $q=8$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
