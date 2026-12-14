from common import *
A = dict(year=2022, session="May", paper="P1", tz="TZ2", section="A", calculator=False)
B = dict(year=2022, session="May", paper="P1", tz="TZ2", section="B", calculator=False)
D = "assets/pages/math-aa/2022-May-P1-TZ2_p"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 1.2", difficulty="Easy", pdf_page=3,
 statement=r"The $n^{\text{th}}$ term of an arithmetic sequence is given by $u_n=15-3n$.",
 parts=[P("(a)", 1, r"State the value of the first term, $u_1$."), P("(b)", 2, r"Given that the $n^{\text{th}}$ term of this sequence is $-33$, find the value of $n$."), P("(c)", 2, r"Find the common difference, $d$.")],
 steps=[step("(a)", r"Substitute $n=1$", ["A1"], r"$u_1=12$"),
        step("(b)", r"Solve", ["(A1)","A1"], r"$15-3n=-33\Rightarrow n=16$"),
        step("(c)", r"Difference of consecutive terms", ["(M1)","A1"], r"$u_2-u_1=9-12\Rightarrow d=-3$")],
 final=r"(a) $12$ &nbsp; (b) $16$ &nbsp; (c) $-3$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 1.6", difficulty="Easy", pdf_page=4,
 statement=r"Consider any three consecutive integers, $n-1$, $n$ and $n+1$.",
 parts=[P("(a)", 2, r"Prove that the sum of these three integers is always divisible by $3$."), P("(b)", 4, r"Prove that the sum of the squares of these three integers is never divisible by $3$.")],
 steps=[step("(a)", r"Add", ["(A1)","A1","AG"], r"$(n-1)+n+(n+1)=3n$, which is always divisible by $3$."),
        step("(b)", r"Expand the squares", ["A1","(M1)","A1"], r"$(n-1)^2+n^2+(n+1)^2=n^2-2n+1+n^2+n^2+2n+1=3n^2+2$"),
        step("(b)", r"Conclude", ["R1","AG"], r"$3n^2$ is divisible by $3$ but $2$ is not, so $3n^2+2$ is never divisible by $3$.")],
 final=r"(a) $3n$ &nbsp; (b) $3n^2+2$", ms_notes=r"Do not accept $n^2-1$ or $n^2+1$ as expansions.")

Q3 = problem(**A, qnum=3, marks=8, subtopic="SL 2.8", difficulty="Medium", pdf_page=5, secondary=["AHL 2.16"],
 statement=r"A function $f$ is defined by $f(x)=\dfrac{2x-1}{x+1}$, where $x\in\mathbb{R}$, $x\ne-1$.",
 parts=[P("(a)", 2, r"The graph of $y=f(x)$ has a vertical asymptote and a horizontal asymptote. Write down the equation of (i) the vertical asymptote; (ii) the horizontal asymptote."),
        P("(b)", 3, r"Sketch the graph of $y=f(x)$, clearly indicating the asymptotes and the position of any points of intersection with the axes."),
        P("(c)", 1, r"Hence, solve the inequality $0<\dfrac{2x-1}{x+1}<2$."),
        P("(d)", 2, r"Solve the inequality $0<\dfrac{2|x|-1}{|x|+1}<2$.")],
 steps=[step("(a)", r"Asymptotes", ["A1","A1"], r"(i) $x=-1$ &nbsp; (ii) $y=2$"),
        step("(b)", r"Sketch", ["A1","A1","A1"], r"Two branches in opposite quadrants formed by the asymptotes $x=-1$ and $y=2$; intercepts at $x=\frac12$ and $y=-1$. The right branch rises from $-\infty$ near $x=-1$ through $(0,-1)$ and $\left(\frac12,0\right)$ towards $y=2$; the left branch lies above $y=2$."),
        step("(c)", r"Read from the graph", ["A1"], r"The curve lies between $0$ and $2$ exactly when $x>\frac12$."),
        step("(d)", r"Replace $x$ by $|x|$", ["(M1)","A1"], r"From (c), $|x|>\frac12$, so $x<-\frac12$ or $x>\frac12$.")],
 final=r"(a) $x=-1$, $y=2$ &nbsp; (c) $x>\frac12$ &nbsp; (d) $x<-\frac12$ or $x>\frac12$", ms_notes=r"In (b), A1 for shape with asymptotic behaviour and A1A1 for the intercepts $x=\frac12$ and $y=-1$.")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 3.8", difficulty="Medium", pdf_page=7, parts=[],
 statement=r"Find the least positive value of $x$ for which $\cos\left(\dfrac x2+\dfrac\pi3\right)=\dfrac1{\sqrt2}$.",
 steps=[step("", r"Reference angle", ["(A1)"], r"$\cos\frac\pi4=\frac1{\sqrt2}$"),
        step("", r"Consider the possible angles", ["(M1)","(R1)"], r"$\frac x2+\frac\pi3=\frac\pi4$ gives $x<0$, so it is rejected; the next solution is $\frac x2+\frac\pi3=2\pi-\frac\pi4=\frac{7\pi}4$."),
        step("", r"Solve", ["A1","A1"], r"$\dfrac x2=\dfrac{7\pi}4-\dfrac\pi3=\dfrac{17\pi}{12}\Rightarrow x=\dfrac{17\pi}6$")],
 final=r"$x=\dfrac{17\pi}6$", ms_notes=r"The answer must be in radians.")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 1.9", difficulty="Medium", pdf_page=8, secondary=["SL 2.7"],
 statement=r"Consider the binomial expansion $(x+1)^7=x^7+ax^6+bx^5+35x^4+\dots+1$ where $x\ne0$ and $a,b\in\mathbb{Z}^+$.",
 parts=[P("(a)", 2, r"Show that $b=21$."), P("(b)", 5, r"The third term in the expansion is the mean of the second term and the fourth term in the expansion. Find the possible values of $x$.")],
 steps=[step("(a)", r"Binomial coefficient", ["(M1)","A1","AG"], r"$b=\binom72=\dfrac{7\cdot6}{2}=21$"),
        step("(b)", r"Set up the mean", ["(A1)","A1"], r"$a=\binom71=7$, so $21x^5=\dfrac{7x^6+35x^4}2$"),
        step("(b)", r"Form a quadratic ($x\ne0$)", ["A1"], r"$7x^2-42x+35=0\Rightarrow x^2-6x+5=0$"),
        step("(b)", r"Solve", ["(M1)","A1"], r"$(x-1)(x-5)=0\Rightarrow x=1,\ x=5$")],
 final=r"(b) $x=1$ or $x=5$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=8, subtopic="SL 5.7", difficulty="Medium", pdf_page=9, diagrams=[D+"9.png"], secondary=["AHL 2.14", "SL 5.6"],
 statement=r"A function $f$ is defined by $f(x)=x\sqrt{1-x^2}$ where $-1\le x\le1$. The graph of $y=f(x)$ is shown.",
 parts=[P("(a)", 2, r"Show that $f$ is an odd function."), P("(b)", 6, r"The range of $f$ is $a\le y\le b$, where $a,b\in\mathbb{R}$. Find the value of $a$ and the value of $b$.")],
 steps=[step("(a)", r"Replace $x$ with $-x$", ["M1","A1","AG"], r"$f(-x)=-x\sqrt{1-(-x)^2}=-x\sqrt{1-x^2}=-f(x)$, so $f$ is odd."),
        step("(b)", r"Product and chain rule", ["M1","A1"], r"$f'(x)=\sqrt{1-x^2}-\dfrac{x^2}{\sqrt{1-x^2}}=\dfrac{1-2x^2}{\sqrt{1-x^2}}$"),
        step("(b)", r"Stationary points", ["M1","A1"], r"$f'(x)=0\Rightarrow x=\pm\dfrac1{\sqrt2}$"),
        step("(b)", r"Evaluate", ["(M1)","A1"], r"$f\left(\frac1{\sqrt2}\right)=\frac1{\sqrt2}\cdot\frac1{\sqrt2}=\frac12$, and by symmetry $f\left(-\frac1{\sqrt2}\right)=-\frac12$, so $a=-\frac12$, $b=\frac12$.")],
 final=r"(b) $a=-\frac12$, $b=\frac12$", ms_notes=r"In (a), a graphical argument (invariance under rotation by $180^\circ$ about O) is also accepted.")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 5.16", difficulty="Medium", pdf_page=10, secondary=["SL 5.5"], parts=[],
 statement=r"By using the substitution $u=\sec x$ or otherwise, find an expression for $\displaystyle\int_0^{\frac\pi3}\sec^nx\tan x\,dx$ in terms of $n$, where $n$ is a non-zero real number.",
 steps=[step("", r"Substitute", ["(A1)","M1"], r"$u=\sec x\Rightarrow du=\sec x\tan x\,dx$; limits $u=1$ to $u=2$."),
        step("", r"Rewrite", ["A1"], r"$\displaystyle\int_1^2u^{n-1}\,du$"),
        step("", r"Integrate", ["A1"], r"$\left[\dfrac{u^n}n\right]_1^2$"),
        step("", r"Evaluate", ["M1","A1"], r"$$\frac{2^n-1}n$$")],
 final=r"$\dfrac{2^n-1}n$", ms_notes=r"Integration by inspection using $\sec^{n-1}x\cdot\sec x\tan x$ is also valid.")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 4.14", difficulty="Hard", pdf_page=11, diagrams=[D+"11.png"], parts=[],
 statement=r"A continuous random variable $X$ has the probability density function $$f(x)=\begin{cases}\dfrac2{(b-a)(c-a)}(x-a), & a\le x\le c\\[2mm]\dfrac2{(b-a)(b-c)}(b-x), & c<x\le b\\[2mm]0, & \text{otherwise}\end{cases}$$ The diagram shows the graph of $y=f(x)$ for $a\le x\le b$. Given that $c\ge\dfrac{a+b}2$, find an expression for the median of $X$ in terms of $a$, $b$ and $c$.",
 steps=[step("", r"The median $m$ lies on the left part", ["M1","(A1)"], r"Since $c\ge\frac{a+b}2$, the area to the left of $c$ is at least $\frac12$. The triangle from $a$ to $m$ has base $m-a$ and height $\dfrac{2(m-a)}{(b-a)(c-a)}$."),
        step("", r"Area", ["A1"], r"$\dfrac12(m-a)\cdot\dfrac{2(m-a)}{(b-a)(c-a)}=\dfrac{(m-a)^2}{(b-a)(c-a)}$"),
        step("", r"Set equal to $\frac12$", ["M1","(A1)"], r"$(m-a)^2=\dfrac{(b-a)(c-a)}2\Rightarrow m=a\pm\sqrt{\dfrac{(b-a)(c-a)}2}$"),
        step("", r"Reject the negative root since $m>a$", ["A1"], r"$$m=a+\sqrt{\frac{(b-a)(c-a)}2}$$")],
 final=r"$m=a+\sqrt{\dfrac{(b-a)(c-a)}2}$", ms_notes=r"Integrating $\int_a^m\frac{2}{(b-a)(c-a)}(x-a)\,dx=\frac12$ is equivalent.")

Q9 = problem(**A, qnum=9, marks=5, subtopic="SL 1.6", difficulty="Hard", pdf_page=12, secondary=["AHL 1.15"], parts=[],
 statement=r"Prove by contradiction that the equation $2x^3+6x+1=0$ has no integer roots.",
 steps=[step("", r"Assume the opposite", ["M1"], r"Assume there exists some $\beta\in\mathbb{Z}$ such that $2\beta^3+6\beta+1=0$."),
        step("", r"Rearrange", ["M1","A1"], r"$2\beta^3+6\beta=-1$, i.e. $2(\beta^3+3\beta)=-1$"),
        step("", r"Parity argument", ["R1","R1","AG"], r"If $\beta\in\mathbb{Z}$, the left side $2(\beta^3+3\beta)$ is even, but $-1$ is odd: a contradiction. So the equation has no integer roots.")],
 final=r"Proof by contradiction.", ms_notes=r"Method 2: $f'(x)=6x^2+6>0$ so $f$ is strictly increasing, with $f(-1)=-7<0<1=f(0)$; the only real root lies strictly between $-1$ and $0$, so it is not an integer.")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 4.7", difficulty="Medium", pdf_page=13, secondary=["SL 4.6", "SL 4.5"],
 statement=r"A biased four-sided die with faces labelled $1,2,3$ and $4$ is rolled. Let $X$ be the result, with $\mathrm P(X=1)=p$, $\mathrm P(X=2)=0.3$, $\mathrm P(X=3)=q$, $\mathrm P(X=4)=0.1$, where $p$ and $q$ are constants. It is known that $\mathrm E(X)=2$.",
 parts=[P("(a)", 5, r"Show that $p=0.4$ and $q=0.2$."), P("(b)", 2, r"Find $\mathrm P(X>2)$."),
        P("(c)", 5, r"Nicky plays a game with this die. She is allowed a maximum of five rolls; her score is the sum of the results, and she wins if her score is at least ten. After three rolls, Nicky has a score of four. Assuming that rolls are independent, find the probability that Nicky wins the game."),
        P("(d)", 2, r"David has two pairs of unbiased four-sided dice. Both yellow dice have faces labelled $1,2,3,4$; let $S$ be their sum, with $\mathrm P(S=s)=\frac1{16},\frac2{16},\frac3{16},\frac4{16},\frac3{16},\frac2{16},\frac1{16}$ for $s=2,3,\dots,8$. The first red die has faces $1,2,2,3$. The second red die has faces $1,a,a,b$, where $a<b$ and $a,b\in\mathbb{Z}^+$. The sum of the red pair has the same distribution as $S$. Determine the value of $b$."),
        P("(e)", 2, r"Find the value of $a$, providing evidence for your answer.")],
 steps=[step("(a)", r"Probabilities sum to $1$", ["(M1)","A1"], r"$p+0.3+q+0.1=1\Rightarrow p+q=0.6$"),
        step("(a)", r"Use $\mathrm E(X)=2$", ["(M1)","A1"], r"$p+0.6+3q+0.4=2\Rightarrow p+3q=1$"),
        step("(a)", r"Solve", ["A1","AG"], r"Subtracting: $2q=0.4\Rightarrow q=0.2$, $p=0.4$"),
        step("(b)", r"Add the probabilities", ["(M1)","A1"], r"$\mathrm P(X>2)=0.2+0.1=0.3$"),
        step("(c)", r"Nicky needs at least $6$ from two rolls", ["(M1)"], r"Let $T$ be the total of the last two rolls; she needs $T=6,7$ or $8$."),
        step("(c)", r"Each case", ["A1","A1","A1"], r"$\mathrm P(T=6)=2(0.3)(0.1)+(0.2)^2=0.1$; $\mathrm P(T=7)=2(0.2)(0.1)=0.04$; $\mathrm P(T=8)=(0.1)^2=0.01$"),
        step("(c)", r"Total", ["A1"], r"$\mathrm P(\text{win})=0.15$"),
        step("(d)", r"Maximum sum is $8$", ["(M1)","A1"], r"$3+b=8\Rightarrow b=5$"),
        step("(e)", r"Match a probability", ["A1","A1"], r"$\mathrm P(S=6)=\frac3{16}$. Sums of $6$ come from $(1,5)$ (probability $\frac1{16}$) and from $(3,a)$ twice (probability $\frac2{16}$), so $a+3=6\Rightarrow a=3$.")],
 final=r"(b) $0.3$ &nbsp; (c) $0.15$ &nbsp; (d) $b=5$ &nbsp; (e) $a=3$", ms_notes=r"In (e), other valid evidence includes $\mathrm P(S=5)=\frac4{16}$ requiring $a+2=5$, or exhausting $a=2$ and $a=4$.")

Q11 = problem(**B, qnum=11, marks=20, subtopic="SL 2.10", difficulty="Hard", pdf_page=14, secondary=["SL 2.5", "SL 2.8", "AHL 3.9"],
 statement=r"A function $f$ is defined by $f(x)=\dfrac1{x^2-2x-3}$, where $x\in\mathbb{R}$, $x\ne-1$, $x\ne3$. A function $g$ is defined by $g(x)=\dfrac1{x^2-2x-3}$, where $x\in\mathbb{R}$, $x>3$. A function $h$ is defined by $h(x)=\arctan\dfrac x2$, where $x\in\mathbb{R}$.",
 parts=[P("(a)", 6, r"Sketch the curve $y=f(x)$, clearly indicating any asymptotes with their equations. State the coordinates of any local maximum or minimum points and any points of intersection with the coordinate axes."),
        P("(b)", 7, r"The inverse of $g$ is $g^{-1}$. (i) Show that $g^{-1}(x)=1+\dfrac{\sqrt{4x^2+x}}x$. (ii) State the domain of $g^{-1}$."),
        P("(c)", 7, r"Given that $(h\circ g)(a)=\dfrac\pi4$, find the value of $a$. Give your answer in the form $p+\dfrac q2\sqrt r$, where $p,q,r\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Intercept and asymptotes", ["A1","A1","A1"], r"$y$-intercept $\left(0,-\frac13\right)$; vertical asymptotes $x=-1$ and $x=3$; horizontal asymptote $y=0$. There are no $x$-intercepts."),
        step("(a)", r"Turning point", ["(M1)","A1"], r"$f'(x)=-\dfrac{2x-2}{(x^2-2x-3)^2}=0\Rightarrow x=1$: local maximum $\left(1,-\frac14\right)$"),
        step("(a)", r"Sketch", ["A1"], r"Three branches: for $x<-1$ and $x>3$ the curve is positive and tends to $0$ at $\pm\infty$; between the asymptotes it is negative, with a local maximum at $\left(1,-\frac14\right)$ and tending to $-\infty$ at $x=-1$ and $x=3$."),
        step("(b)(i)", r"Swap variables", ["M1"], r"$x=\dfrac1{y^2-2y-3}$"),
        step("(b)(i)", r"Complete the square", ["M1","A1","A1"], r"$y^2-2y-3=(y-1)^2-4$, so $(y-1)^2=4+\dfrac1x=\dfrac{4x+1}x$"),
        step("(b)(i)", r"Choose the root", ["A1","R1","AG"], r"$y-1=\pm\sqrt{\dfrac{4x+1}x}=\pm\dfrac{\sqrt{4x^2+x}}x$; since $y>3$, take the positive root: $g^{-1}(x)=1+\dfrac{\sqrt{4x^2+x}}x$."),
        step("(b)(ii)", r"Domain", ["A1"], r"The range of $g$ is $y>0$, so the domain of $g^{-1}$ is $x>0$."),
        step("(c)", r"Compose", ["(M1)","(A1)"], r"$(h\circ g)(a)=\arctan\left(\dfrac{g(a)}2\right)=\dfrac\pi4$"),
        step("(c)", r"Solve for $g(a)$", ["M1"], r"$\dfrac{g(a)}2=1\Rightarrow g(a)=2$"),
        step("(c)", r"Use the inverse", ["A1","M1","A1"], r"$a=g^{-1}(2)=1+\dfrac{\sqrt{16+2}}2=1+\dfrac{\sqrt{18}}2$"),
        step("(c)", r"Simplify", ["A1"], r"$$a=1+\frac32\sqrt2$$")],
 final=r"(a) max $\left(1,-\frac14\right)$, intercept $\left(0,-\frac13\right)$ &nbsp; (b)(ii) $x>0$ &nbsp; (c) $a=1+\frac32\sqrt2$", ms_notes=r"In (c), solving $2a^2-4a-7=0$ and rejecting the root below $3$ is equivalent. Accept $p=1$, $q=1$, $r=18$.")

Q12 = problem(**B, qnum=12, marks=18, subtopic="AHL 1.13", difficulty="Hard", pdf_page=15, diagrams=[D+"15.png"], secondary=["AHL 1.12", "SL 2.7"],
 statement=r"In the Argand diagram, the points $\mathrm Z_1$, O and $\mathrm Z_2$ are the vertices of triangle $\mathrm Z_1\mathrm O\mathrm Z_2$ described anticlockwise. $\mathrm Z_1$ represents $z_1=r_1e^{i\alpha}$, $r_1>0$, and $\mathrm Z_2$ represents $z_2=r_2e^{i\theta}$, $r_2>0$. Angles $\alpha,\theta$ are measured anticlockwise from the positive real axis such that $0\le\alpha,\theta<2\pi$ and $0<\alpha-\theta<\pi$.",
 parts=[P("(a)", 2, r"Show that $z_1z_2^*=r_1r_2e^{i(\alpha-\theta)}$ where $z_2^*$ is the complex conjugate of $z_2$."),
        P("(b)", 2, r"Given that $\mathrm{Re}(z_1z_2^*)=0$, show that $\mathrm Z_1\mathrm O\mathrm Z_2$ is a right-angled triangle."),
        P("(c)", 6, r"In parts (c), (d) and (e), consider the case where $\mathrm Z_1\mathrm O\mathrm Z_2$ is an equilateral triangle. (i) Express $z_1$ in terms of $z_2$. (ii) Hence show that $z_1^2+z_2^2=z_1z_2$."),
        P("(d)", 5, r"Let $z_1$ and $z_2$ be the distinct roots of the equation $z^2+az+b=0$ where $z\in\mathbb{C}$ and $a,b\in\mathbb{R}$. Use the result from part (c)(ii) to show that $a^2-3b=0$."),
        P("(e)", 3, r"Consider the equation $z^2+az+12=0$, where $z\in\mathbb{C}$ and $a\in\mathbb{R}$. Given that $0<\alpha-\theta<\pi$, deduce that only one equilateral triangle $\mathrm Z_1\mathrm O\mathrm Z_2$ can be formed from the point O and the roots of this equation.")],
 steps=[step("(a)", r"Conjugate", ["(A1)","A1","AG"], r"$z_2^*=r_2e^{-i\theta}$, so $z_1z_2^*=r_1e^{i\alpha}r_2e^{-i\theta}=r_1r_2e^{i(\alpha-\theta)}$"),
        step("(b)", r"Real part zero", ["A1","A1","AG"], r"$r_1r_2\cos(\alpha-\theta)=0\Rightarrow\alpha-\theta=\frac\pi2$ (as $0<\alpha-\theta<\pi$), so the angle at O is a right angle."),
        step("(c)(i)", r"Equal moduli, angle $\frac\pi3$", ["(M1)","A1"], r"$r_1=r_2$ and $\alpha-\theta=\frac\pi3$, so $\dfrac{z_1}{z_2}=e^{i\frac\pi3}$, i.e. $z_1=z_2e^{i\frac\pi3}$"),
        step("(c)(ii)", r"Substitute", ["M1","A1"], r"$z_1^2+z_2^2=z_2^2e^{i\frac{2\pi}3}+z_2^2=z_2^2\left(e^{i\frac{2\pi}3}+1\right)$"),
        step("(c)(ii)", r"Simplify", ["A1","A1","AG"], r"$e^{i\frac{2\pi}3}+1=-\frac12+\frac{\sqrt3}2i+1=\frac12+\frac{\sqrt3}2i=e^{i\frac\pi3}$, so $z_1^2+z_2^2=z_2\cdot z_2e^{i\frac\pi3}=z_1z_2$."),
        step("(d)", r"Sum and product of roots", ["(A1)"], r"$z_1+z_2=-a$ and $z_1z_2=b$"),
        step("(d)", r"Square the sum", ["A1","A1"], r"$a^2=(z_1+z_2)^2=z_1^2+z_2^2+2z_1z_2=z_1z_2+2z_1z_2=3z_1z_2$"),
        step("(d)", r"Substitute $b$", ["M1","A1","AG"], r"$a^2=3b\Rightarrow a^2-3b=0$"),
        step("(e)", r"Find $a$", ["A1"], r"$a^2=36\Rightarrow a=\pm6$"),
        step("(e)", r"Reject $a=-6$", ["R1"], r"$z^2-6z+12=0$ gives $z=3\pm\sqrt3i$; labelling either way gives $\alpha-\theta=\pm\frac{5\pi}3$, which does not satisfy $0<\alpha-\theta<\pi$."),
        step("(e)", r"Accept $a=6$", ["A1","AG"], r"$z^2+6z+12=0$ gives $z_1=-3-\sqrt3i$, $z_2=-3+\sqrt3i$ with $\alpha-\theta=\frac{7\pi}6-\frac{5\pi}6=\frac\pi3$. So only one equilateral triangle can be formed.")],
 final=r"(c)(i) $z_1=z_2e^{i\frac\pi3}$ &nbsp; (e) only $a=6$ works", ms_notes=r"Working may be in modulus-argument or Cartesian form.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
