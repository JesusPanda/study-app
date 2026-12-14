from common import *
PDF = "/home/user/pdfsrc/2020-Nov-P1.pdf"
D3 = "assets/pages/math-aa/2020-Nov-P1_p4.png"
crop(PDF, 5, (74, 274, 642, 568), D3)
A = dict(year=2020, session="Nov", paper="P1", tz="", section="A", calculator=False)

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 4.7", difficulty="Easy", pdf_page=3,
 statement=r"A discrete random variable $X$ has the probability distribution given in the table." "\n\n" "| $x$ | $0$ | $1$ | $2$ | $3$ |\n|:-:|:-:|:-:|:-:|:-:|\n| $\\mathrm P(X=x)$ | $p$ | $\\frac14$ | $\\frac16$ | $q$ |" "\n\n" r"Given that $\mathrm E(X)=\dfrac{19}{12}$, determine the value of $p$ and the value of $q$.",
 parts=[],
 steps=[step("", r"Use $\mathrm E(X)=\sum x\,\mathrm P(X=x)$", ["(M1)","A1"], r"$$0\cdot p+1\cdot\tfrac14+2\cdot\tfrac16+3q=\tfrac{19}{12}\ \Rightarrow\ \tfrac14+\tfrac13+3q=\tfrac{19}{12}\ \Rightarrow\ q=\tfrac13$$"),
        step("", r"Probabilities sum to 1", ["(M1)","A1"], r"$$p+\tfrac14+\tfrac16+q=1\ \Rightarrow\ p=1-\tfrac14-\tfrac16-\tfrac13=\tfrac14$$")],
 final=r"$p=\dfrac14,\quad q=\dfrac13$", ms_notes="")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 5.4", difficulty="Easy", pdf_page=4, secondary=["SL 5.6"],
 statement=r"Find the equation of the tangent to the curve $y=e^{2x}-3x$ at the point where $x=0$.", parts=[],
 steps=[step("", r"Find the point", ["(A1)"], r"At $x=0$: $y=e^0-0=1$, so the point is $(0,1)$."),
        step("", r"Differentiate", ["(M1)","A1"], r"$$\frac{dy}{dx}=2e^{2x}-3$$"),
        step("", r"Gradient at $x=0$", ["A1"], r"$\dfrac{dy}{dx}=2-3=-1$"),
        step("", r"Equation of the tangent", ["A1"], r"$$y-1=-1(x-0)\ \Rightarrow\ y=1-x$$")],
 final=r"$y=1-x$", ms_notes="")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 4.11", difficulty="Medium", pdf_page=5, secondary=["SL 4.6"], diagrams=[D3],
 statement=r"At Nusaybah's Breakfast Diner, three types of omelette are available to order: chicken, vegetarian and steak. Each omelette is served with either a portion of fries or hash browns. It is known that $20\%$ of customers choose a chicken omelette, $70\%$ choose a vegetarian omelette and $10\%$ choose a steak omelette." "\n\n" r"It is also known that $65\%$ of those ordering the chicken omelette, $70\%$ of those ordering the vegetarian omelette and $60\%$ of those ordering the steak omelette, order fries." "\n\n" r"The tree diagram represents the orders made by each customer.",
 parts=[P("(a)", 2, r"Complete the tree diagram by adding the respective probabilities to each branch."),
        P("(b)", 2, r"Find the probability that a randomly selected customer orders fries."),
        P("(c)", 3, r"Find the probability that a randomly selected customer orders fries, given that they do **not** order a chicken omelette.")],
 steps=[step("(a)", r"Fill in the branch probabilities", ["A1","A1"], "| Omelette | First branch | Fries | Hash browns |\n|---|:-:|:-:|:-:|\n| Chicken | $0.2$ | $0.65$ | $0.35$ |\n| Vegetarian | $0.7$ | $0.7$ | $0.3$ |\n| Steak | $0.1$ | $0.6$ | $0.4$ |"),
        step("(b)", r"Add the three fries routes", ["(M1)","A1"], r"$$\mathrm P(\text{fries})=0.2(0.65)+0.7(0.7)+0.1(0.6)=0.13+0.49+0.06=0.68\ \left(=\tfrac{17}{25}\right)$$"),
        step("(c)", r"Conditional probability", ["(M1)"], r"$$\mathrm P(\text{fries}\mid\text{not chicken})=\frac{\mathrm P(\text{fries and not chicken})}{\mathrm P(\text{not chicken})}$$"),
        step("(c)", r"Evaluate", ["(A1)","A1"], r"$$=\frac{0.7(0.7)+0.1(0.6)}{0.7+0.1}=\frac{0.55}{0.8}=\frac{11}{16}$$")],
 final=r"(b) $0.68$ &nbsp; (c) $\dfrac{11}{16}$", ms_notes="In (a), one A1 for the omelette probabilities and one for the fries / hash browns probabilities.")

Q4 = problem(**A, qnum=4, marks=5, subtopic="AHL 1.12", difficulty="Medium", pdf_page=6,
 statement=r"Consider the equation $\dfrac{2z}{3-z^*}=i$, where $z=x+iy$ and $x,y\in\mathbb{R}$. Find the value of $x$ and the value of $y$.", parts=[],
 steps=[step("", r"Substitute $z=x+iy$, $z^*=x-iy$", ["M1"], r"$$2(x+iy)=i\big(3-(x-iy)\big)\ \Rightarrow\ 2x+2iy=-y+i(3-x)$$"),
        step("", r"Equate real and imaginary parts", ["M1","A1"], r"$$2x=-y\quad\text{and}\quad2y=3-x$$"),
        step("", r"Solve simultaneously", ["A1","A1"], r"$y=-2x\Rightarrow-4x=3-x\Rightarrow x=-1,\ y=2$ (so $z=-1+2i$).", "Use the GDC simultaneous equation solver on $2x+y=0$, $x+2y=3$.")],
 final=r"$x=-1,\quad y=2$", ms_notes="If both numerator and denominator are multiplied by the conjugate, the equations $6x-2x^2+2y^2=0$ and $6y-4xy=(3-x)^2+y^2$ may appear; allow for A1.")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 1.2", difficulty="Medium", pdf_page=7, secondary=["SL 1.7"],
 statement=r"The first term in an arithmetic sequence is $4$ and the fifth term is $\log_2625$. Find the common difference of the sequence, expressing your answer in the form $\log_2p$, where $p\in\mathbb{Q}$.", parts=[],
 steps=[step("", r"Use $u_5=u_1+4d$", ["(A1)"], r"$$4+4d=\log_2625\ \Rightarrow\ 4d=\log_2625-4$$"),
        step("", r"Write $4$ as a logarithm and combine", ["M1","M1"], r"$$4d=\log_2625-\log_216=\log_2\frac{625}{16}$$"),
        step("", r"Apply the power rule", ["M1","A1"], r"$$d=\tfrac14\log_2\frac{625}{16}=\log_2\left(\frac{625}{16}\right)^{\frac14}=\log_2\frac52$$")],
 final=r"$d=\log_2\dfrac52$", ms_notes="Award the method marks in any order.")

Q6 = problem(**A, qnum=6, marks=4, subtopic="SL 2.7", difficulty="Medium", pdf_page=8, secondary=["SL 3.6"],
 statement=r"Consider the equation $ax^2+bx+c=0$, where $a\ne0$. Given that the roots of this equation are $x=\sin\theta$ and $x=\cos\theta$, show that $b^2=a^2+2ac$.", parts=[],
 steps=[step("", r"Sum and product of roots", ["A1"], r"$$\sin\theta\cos\theta=\frac ca,\qquad\sin\theta+\cos\theta=-\frac ba$$"),
        step("", r"Square the sum", ["M1","A1"], r"$$\frac{b^2}{a^2}=(\sin\theta+\cos\theta)^2=1+2\sin\theta\cos\theta$$"),
        step("", r"Substitute the product", ["A1","AG"], r"$$\frac{b^2}{a^2}=1+\frac{2c}{a}\ \Rightarrow\ b^2=a^2+2ac$$ *(Method 2: add $a\sin^2\theta+b\sin\theta+c=0$ and $a\cos^2\theta+b\cos\theta+c=0$ to get $a+b(\sin\theta+\cos\theta)+2c=0$, then use the sum of roots.)*")],
 final="", ms_notes="")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 1.13", difficulty="Medium", pdf_page=9,
 statement=r"Consider the complex numbers $z_1=\cos\dfrac{11\pi}{12}+i\sin\dfrac{11\pi}{12}$ and $z_2=\cos\dfrac\pi6+i\sin\dfrac\pi6$.",
 parts=[P("(a)", 3, r"Find (i) $\dfrac{z_1}{z_2}$ and (ii) $\dfrac{z_2}{z_1}$."),
        P("(b)", 2, r"$0$, $\dfrac{z_1}{z_2}$ and $\dfrac{z_2}{z_1}$ are represented by three points O, A and B respectively on an Argand diagram. Determine the area of the triangle OAB.")],
 steps=[step("(a)", r"Divide moduli, subtract arguments", ["(M1)","A1"], r"$$\frac{z_1}{z_2}=\cos\!\left(\frac{11\pi}{12}-\frac\pi6\right)+i\sin\!\left(\frac{11\pi}{12}-\frac\pi6\right)=\cos\frac{3\pi}4+i\sin\frac{3\pi}4$$"),
        step("(a)", r"Reciprocal", ["A1"], r"$$\frac{z_2}{z_1}=\cos\frac{3\pi}4-i\sin\frac{3\pi}4\ \left(=\cos\!\left(-\tfrac{3\pi}4\right)+i\sin\!\left(-\tfrac{3\pi}4\right)\right)$$"),
        step("(b)", r"Triangle OAB", ["(M1)","A1"], r"Both points are at distance $1$ from O. The angle between OA and OB is $2\pi-\frac{3\pi}4-\frac{3\pi}4=\frac\pi2$, so $$\text{area}=\tfrac12(1)(1)\sin\frac\pi2=\frac12$$")],
 final=r"(a)(i) $\cos\frac{3\pi}4+i\sin\frac{3\pi}4$ &nbsp; (ii) $\cos\frac{3\pi}4-i\sin\frac{3\pi}4$ &nbsp; (b) $\frac12$", ms_notes="Accept equivalent forms such as cis notation.")

Q8 = problem(**A, qnum=8, marks=7, subtopic="SL 3.6", difficulty="Hard", pdf_page=11, secondary=["AHL 3.9"],
 statement=r"",
 parts=[P("(a)", 3, r"Show that $\dfrac{\sin x\tan x}{1-\cos x}\equiv1+\dfrac1{\cos x}$, $x\ne2n\pi$, $n\in\mathbb{Z}$."),
        P("(b)", 4, r"Hence determine the range of values of $k$ for which $\dfrac{\sin x\tan x}{1-\cos x}=k$ has no real solutions.")],
 steps=[step("(a)", r"Replace $\tan x$ and use $\sin^2x+\cos^2x=1$", ["M1","M1"], r"$$\frac{\sin x\tan x}{1-\cos x}=\frac{\sin^2x}{\cos x(1-\cos x)}=\frac{1-\cos^2x}{\cos x(1-\cos x)}$$"),
        step("(a)", r"Factorise and cancel", ["A1","AG"], r"$$=\frac{(1+\cos x)(1-\cos x)}{\cos x(1-\cos x)}=\frac{1+\cos x}{\cos x}=1+\frac1{\cos x}$$"),
        step("(b)", r"Range of $1+\sec x$", ["(M1)","(M1)"], r"The equation becomes $1+\dfrac1{\cos x}=k$. Since $-1\le\cos x\le1$ (and $\cos x\ne0$): $\dfrac1{\cos x}\ge1$ or $\dfrac1{\cos x}\le-1$, so $1+\dfrac1{\cos x}\ge2$ or $\le0$."),
        step("(b)", r"No real solutions", ["A1","A1"], r"There are no real solutions when $$0<k<2$$ (critical values $0$ and $2$, with strict inequalities).")],
 final=r"(b) $0<k<2$", ms_notes="Award A1 for the critical values $0$ and $2$ and A1 for the correct inequalities. The range may also be written as $k>0$ and $k<2$.")

Q9 = problem(**A, qnum=9, marks=8, subtopic="SL 5.10", difficulty="Hard", pdf_page=13, secondary=["SL 3.6"],
 statement=r"By using the substitution $x=\tan u$, find the value of $\displaystyle\int_0^1\frac{x^2}{(1+x^2)^3}\,dx$.", parts=[],
 steps=[step("", r"Substitute", ["A1","M1"], r"$x=\tan u\Rightarrow dx=\sec^2u\,du$; limits $x=0\to u=0$, $x=1\to u=\frac\pi4$. $$\int_0^{\pi/4}\frac{\tan^2u\sec^2u}{(1+\tan^2u)^3}\,du=\int_0^{\pi/4}\frac{\tan^2u\sec^2u}{\sec^6u}\,du$$"),
        step("", r"Simplify to sines and cosines", ["(A1)","A1"], r"$$=\int_0^{\pi/4}\sin^2u\cos^2u\,du$$"),
        step("", r"Double-angle identity", ["M1","M1"], r"$\sin^2u\cos^2u=\tfrac14\sin^22u=\tfrac18(1-\cos4u)$, so $$\frac18\int_0^{\pi/4}(1-\cos4u)\,du$$"),
        step("", r"Integrate and evaluate", ["A1","A1"], r"$$\frac18\left[u-\frac{\sin4u}{4}\right]_0^{\pi/4}=\frac18\left(\frac\pi4-0\right)=\frac\pi{32}$$")],
 final=r"$\dfrac{\pi}{32}$", ms_notes="")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9]
