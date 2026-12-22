from common import *
A = dict(year=2021, session="Nov", paper="P1", tz="", section="A", calculator=False)
B = dict(year=2021, session="Nov", paper="P1", tz="", section="B", calculator=False)

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 5.10", difficulty="Easy", pdf_page=4, parts=[],
 statement=r"Given that $\dfrac{dy}{dx}=\cos\!\left(x-\dfrac\pi4\right)$ and $y=2$ when $x=\dfrac{3\pi}4$, find $y$ in terms of $x$.",
 steps=[step("", r"Integrate", ["(M1)","(A1)"], r"$$y=\sin\!\left(x-\frac\pi4\right)+c$$"),
        step("", r"Use the initial condition", ["(M1)","A1"], r"$2=\sin\frac\pi2+c\Rightarrow c=1$, so $$y=\sin\!\left(x-\frac\pi4\right)+1$$")],
 final=r"$y=\sin\!\left(x-\dfrac\pi4\right)+1$", ms_notes=r"Method 2 (definite integral from $x=\frac{3\pi}{4}$) is also accepted.")

Q2 = problem(**A, qnum=2, marks=9, subtopic="SL 2.8", difficulty="Medium", pdf_page=5, secondary=["SL 2.5"],
 statement=r"The function $f$ is defined by $f(x)=\dfrac{2x+4}{3-x}$, where $x\in\mathbb{R}$, $x\ne3$.",
 parts=[P("(a)", 2, r"Write down the equation of (i) the vertical asymptote of the graph of $f$; (ii) the horizontal asymptote of the graph of $f$."),
        P("(b)", 2, r"Find the coordinates where the graph of $f$ crosses (i) the $x$-axis; (ii) the $y$-axis."),
        P("(c)", 1, r"Sketch the graph of $f$ on the axes (for $-15\le x\le15$, $-15\le y\le15$)."),
        P("(d)", 4, r"The function $g$ is defined by $g(x)=\dfrac{ax+4}{3-x}$, where $x\in\mathbb{R}$, $x\ne3$ and $a\in\mathbb{R}$. Given that $g(x)=g^{-1}(x)$, determine the value of $a$.")],
 steps=[step("(a)", r"Asymptotes", ["A1","A1"], r"(i) $x=3$ &nbsp; (ii) $y=-2$"),
        step("(b)", r"Intercepts", ["A1","A1"], r"(i) $2x+4=0$: $(-2,0)$ &nbsp; (ii) $f(0)=\frac43$: $\left(0,\frac43\right)$"),
        step("(c)", r"Sketch", ["A1"], r"Two branches of a rectangular hyperbola with asymptotes $x=3$ and $y=-2$, passing through $(-2,0)$ and $\left(0,\frac43\right)$: the left branch lies above $y=-2$ and approaches $x=3$ upwards, the right branch lies below $y=-2$... i.e. in the quadrants formed by the asymptotes that contain these intercepts."),
        step("(d)", r"Find $g^{-1}$", ["(M1)","A1","A1"], r"$x=\dfrac{ay+4}{3-y}\Rightarrow3x-xy=ay+4\Rightarrow y(a+x)=3x-4$, so $$g^{-1}(x)=\frac{3x-4}{x+a}$$"),
        step("(d)", r"Equate $g=g^{-1}$", ["A1"], r"$\dfrac{ax+4}{3-x}=\dfrac{3x-4}{x+a}$ for all $x$ requires $$a=-3$$ *(Method 2: set $g(g(x))=x$ and equate coefficients.)*")],
 final=r"(a) $x=3$, $y=-2$ &nbsp; (b) $(-2,0)$, $\left(0,\frac43\right)$ &nbsp; (d) $a=-3$", ms_notes="In (c), A1 for the correct shape: two branches in the correct quadrants with asymptotic behaviour.")
Q2["steps"][2]["contentLatex"] = r"Two branches of a rectangular hyperbola with vertical asymptote $x=3$ and horizontal asymptote $y=-2$: the left branch passes through $(-2,0)$ and $\left(0,\frac43\right)$, rising towards $+\infty$ as $x\to3^-$; the right branch lies below $y=-2$ for $x>3$, approaching $y=-2$ from below as $x\to\infty$."

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 1.7", difficulty="Medium", pdf_page=7, parts=[],
 statement=r"Solve the equation $\log_3\sqrt x=\dfrac1{2\log_23}+\log_3\left(4x^3\right)$, where $x>0$.",
 steps=[step("", r"Change of base and power rule", ["(M1)","(M1)"], r"$\dfrac1{\log_23}=\log_32$, so $\log_3x^{\frac12}=\tfrac12\log_32+\log_3(4x^3)$. Multiplying by $2$: $$\log_3x=\log_32+2\log_3(4x^3)$$"),
        step("", r"Combine logarithms", ["(M1)"], r"$$\log_3x=\log_3\big(2\cdot16x^6\big)=\log_3(32x^6)$$"),
        step("", r"Solve", ["(A1)","A1"], r"$x=32x^6\Rightarrow x^5=\dfrac1{32}\Rightarrow x=\dfrac12$")],
 final=r"$x=\dfrac12$", ms_notes="The method marks can be earned in any order.")

Q4 = problem(**A, qnum=4, marks=5, subtopic="SL 4.11", difficulty="Medium", pdf_page=8, secondary=["SL 4.6"],
 statement=r"Box 1 contains $5$ red balls and $2$ white balls. Box 2 contains $4$ red balls and $3$ white balls.",
 parts=[P("(a)", 3, r"A box is chosen at random and a ball is drawn. Find the probability that the ball is red."),
        P("(b)", 2, r"Let $A$ be the event that \"box 1 is chosen\" and let $R$ be the event that \"a red ball is drawn\". Determine whether events $A$ and $R$ are independent.")],
 steps=[step("(a)", r"Total probability", ["(M1)","(A1)","A1"], r"$$\mathrm P(R)=\tfrac12\cdot\tfrac57+\tfrac12\cdot\tfrac47=\tfrac9{14}$$"),
        step("(b)", r"Compare $\mathrm P(A\cap R)$ with $\mathrm P(A)\mathrm P(R)$", ["A1","A1"], r"$\mathrm P(A\cap R)=\frac12\cdot\frac57=\frac5{14}$, whereas $\mathrm P(A)\mathrm P(R)=\frac12\cdot\frac9{14}=\frac9{28}$. These differ, so $A$ and $R$ are **not independent** (equivalently $\mathrm P(R\mid A)=\frac57\ne\frac9{14}=\mathrm P(R)$).")],
 final=r"(a) $\dfrac9{14}$ &nbsp; (b) not independent", ms_notes="Both the conclusion and the reasoning are required for the A2 in (b); do not split the marks.")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 5.4", difficulty="Medium", pdf_page=9, secondary=["SL 5.6", "SL 2.5"],
 statement=r"The function $f$ is defined for all $x\in\mathbb{R}$. The line with equation $y=6x-1$ is the tangent to the graph of $f$ at $x=4$. The function $g$ is defined for all $x\in\mathbb{R}$ where $g(x)=x^2-3x$ and $h(x)=f(g(x))$.",
 parts=[P("(a)", 1, r"Write down the value of $f'(4)$."), P("(b)", 1, r"Find $f(4)$."), P("(c)", 2, r"Find $h(4)$."), P("(d)", 3, r"Hence find the equation of the tangent to the graph of $h$ at $x=4$.")],
 steps=[step("(a)", r"Gradient of the tangent", ["A1"], r"$f'(4)=6$"),
        step("(b)", r"The tangent passes through the point on $f$", ["A1"], r"$f(4)=6(4)-1=23$"),
        step("(c)", r"Composite", ["(M1)","A1"], r"$g(4)=16-12=4$, so $h(4)=f(g(4))=f(4)=23$."),
        step("(d)", r"Chain rule", ["(M1)","A1"], r"$h'(x)=g'(x)\,f'(g(x))$, so $h'(4)=(2\cdot4-3)f'(4)=5\times6=30$."),
        step("(d)", r"Tangent", ["A1"], r"$$y-23=30(x-4)\ \Rightarrow\ y=30x-97$$")],
 final=r"(a) $6$ &nbsp; (b) $23$ &nbsp; (c) $23$ &nbsp; (d) $y=30x-97$", ms_notes="")

Q6 = problem(**A, qnum=6, marks=7, subtopic="SL 3.8", difficulty="Medium", pdf_page=10, secondary=["SL 2.7"],
 parts=[P("(a)", 2, r"Show that $2x-3-\dfrac6{x-1}=\dfrac{2x^2-5x-3}{x-1}$, $x\in\mathbb{R}$, $x\ne1$."),
        P("(b)", 5, r"Hence or otherwise, solve the equation $2\sin2\theta-3-\dfrac6{\sin2\theta-1}=0$ for $0\le\theta\le\pi$, $\theta\ne\dfrac\pi4$.")],
 statement="",
 steps=[step("(a)", r"Common denominator", ["(M1)","A1","AG"], r"$$2x-3-\frac6{x-1}=\frac{(2x-3)(x-1)-6}{x-1}=\frac{2x^2-5x+3-6}{x-1}=\frac{2x^2-5x-3}{x-1}$$"),
        step("(b)", r"Apply part (a) with $x=\sin2\theta$", ["(M1)"], r"$$\frac{2\sin^22\theta-5\sin2\theta-3}{\sin2\theta-1}=0\ \Rightarrow\ 2\sin^22\theta-5\sin2\theta-3=0$$"),
        step("(b)", r"Factorise", ["(M1)","(A1)"], r"$(2\sin2\theta+1)(\sin2\theta-3)=0\Rightarrow\sin2\theta=-\frac12$ (since $\sin2\theta=3$ is impossible)."),
        step("(b)", r"Solve for $\theta$", ["(A1)","A1"], r"With $0\le2\theta\le2\pi$: $2\theta=\frac{7\pi}6$ or $\frac{11\pi}6$, so $$\theta=\frac{7\pi}{12},\ \frac{11\pi}{12}$$")],
 final=r"(b) $\theta=\dfrac{7\pi}{12},\ \dfrac{11\pi}{12}$", ms_notes="Award A0 for the final mark if additional answers are given; answers must be in radians.")

Q7 = problem(**A, qnum=7, marks=7, subtopic="SL 2.7", difficulty="Medium", pdf_page=11,
 statement=r"The equation $3px^2+2px+1=p$ has two real, distinct roots.",
 parts=[P("(a)", 5, r"Find the possible values for $p$."),
        P("(b)", 2, r"Consider the case when $p=4$. The roots of the equation can be expressed in the form $x=\dfrac{a\pm\sqrt{13}}{6}$, where $a\in\mathbb{Z}$. Find the value of $a$.")],
 steps=[step("(a)", r"Rearrange and use the discriminant", ["M1","(A1)"], r"$3px^2+2px+(1-p)=0$ with $\Delta=(2p)^2-4(3p)(1-p)>0$: $$16p^2-12p>0\ \Rightarrow\ 4p(4p-3)>0$$"),
        step("(a)", r"Solve the inequality", ["M1","(M1)","A1"], r"Critical values $p=0$ and $p=\frac34$; the quadratic in $p$ is positive outside them: $$p<0\ \text{ or }\ p>\frac34$$"),
        step("(b)", r"Quadratic formula with $p=4$", ["M1","A1"], r"$12x^2+8x-3=0\Rightarrow x=\dfrac{-8\pm\sqrt{208}}{24}=\dfrac{-2\pm\sqrt{13}}6$, so $$a=-2$$")],
 final=r"(a) $p<0$ or $p>\frac34$ &nbsp; (b) $a=-2$", ms_notes="Condone 'or' replaced with 'and', a comma, or no separator in (a).")

Q8 = problem(**A, qnum=8, marks=7, subtopic="AHL 5.18", difficulty="Hard", pdf_page=12, secondary=["AHL 5.15"], parts=[],
 statement=r"Solve the differential equation $\dfrac{dy}{dx}=\dfrac{\ln2x}{x^2}-\dfrac{2y}{x}$, $x>0$, given that $y=4$ at $x=\dfrac12$. Give your answer in the form $y=f(x)$.",
 steps=[step("", r"Write in standard form", ["(M1)"], r"$$\frac{dy}{dx}+\frac2xy=\frac{\ln2x}{x^2}$$"),
        step("", r"Integrating factor", ["(M1)","(A1)"], r"$$I=e^{\int\frac2x\,dx}=e^{2\ln x}=x^2$$"),
        step("", r"Integrate by parts", ["(M1)","A1"], r"$\dfrac d{dx}(x^2y)=\ln2x\Rightarrow x^2y=\displaystyle\int\ln2x\,dx=x\ln2x-x+c$, so $$y=\frac{\ln2x}x-\frac1x+\frac c{x^2}$$"),
        step("", r"Use $y=4$ at $x=\frac12$", ["M1","A1"], r"$4=0-2+4c\Rightarrow c=\frac32$, so $$y=\frac{\ln2x}x-\frac1x+\frac3{2x^2}$$")],
 final=r"$y=\dfrac{\ln2x}{x}-\dfrac1x+\dfrac3{2x^2}$", ms_notes="")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 1.10", difficulty="Hard", pdf_page=13,
 statement=r"Consider the expression $\dfrac1{\sqrt{1+ax}}-\sqrt{1-x}$ where $a\in\mathbb{Q}$, $a\ne0$. The binomial expansion of this expression, in ascending powers of $x$, as far as the term in $x^2$ is $4bx+bx^2$, where $b\in\mathbb{Q}$.",
 parts=[P("(a)", 6, r"Find the value of $a$ and the value of $b$."), P("(b)", 1, r"State the restriction which must be placed on $x$ for this expansion to be valid.")],
 steps=[step("(a)", r"Expand each term", ["(M1)","A1","A1"], r"$(1+ax)^{-\frac12}=1-\dfrac{ax}2+\dfrac{3a^2x^2}8+\dots$ and $(1-x)^{\frac12}=1-\dfrac x2-\dfrac{x^2}8-\dots$"),
        step("(a)", r"Subtract and equate coefficients", ["(M1)"], r"$$\frac{1-a}2x+\frac{3a^2+1}8x^2+\dots\ \Rightarrow\ \frac{1-a}2=4b,\qquad\frac{3a^2+1}8=b$$"),
        step("(a)", r"Solve", ["(M1)","A1"], r"$\frac{1-a}2=\frac{3a^2+1}2\Rightarrow a(3a+1)=0$, and $a\ne0$, so $$a=-\frac13,\qquad b=\frac16$$"),
        step("(b)", r"Validity", ["A1"], r"The expansion of $(1-x)^{1/2}$ needs $|x|<1$ (and $\left|\frac x3\right|<1$ for the other term), so $$|x|<1$$")],
 final=r"(a) $a=-\frac13$, $b=\frac16$ &nbsp; (b) $|x|<1$", ms_notes="")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 5.9", difficulty="Medium", pdf_page=14, secondary=["SL 5.5", "SL 2.6"],
 statement=r"A particle $\mathrm P$ moves along the $x$-axis. The velocity of $\mathrm P$ is $v\ \text{m s}^{-1}$ at time $t$ seconds, where $v(t)=4+4t-3t^2$ for $0\le t\le3$. When $t=0$, $\mathrm P$ is at the origin $\mathrm O$.",
 parts=[P("(a)", 7, r"(i) Find the value of $t$ when $\mathrm P$ reaches its maximum velocity. (ii) Show that the distance of $\mathrm P$ from $\mathrm O$ at this time is $\dfrac{88}{27}$ metres."),
        P("(b)", 4, r"Sketch a graph of $v$ against $t$, clearly showing any points of intersection with the axes."),
        P("(c)", 5, r"Find the total distance travelled by $\mathrm P$.")],
 steps=[step("(a)(i)", r"Vertex of the velocity parabola", ["(M1)","A1"], r"$\dfrac{dv}{dt}=4-6t=0\Rightarrow t=\dfrac23\ \text{s}$"),
        step("(a)(ii)", r"Integrate velocity", ["(M1)","A1","A1"], r"$$s=\int v\,dt=4t+2t^2-t^3\ (+c),\quad s(0)=0\Rightarrow c=0$$"),
        step("(a)(ii)", r"Evaluate at $t=\frac23$", ["(M1)","A1","AG"], r"$$s\!\left(\tfrac23\right)=\tfrac83+\tfrac89-\tfrac8{27}=\tfrac{72+24-8}{27}=\tfrac{88}{27}\ \text{m}$$"),
        step("(b)", r"Sketch $v=4+4t-3t^2=(2-t)(2+3t)$", ["(M1)","A1","A1","A1"], r"A concave-down parabola on $0\le t\le3$ starting at $(0,4)$, crossing the $t$-axis at $t=2$, with vertex near $\left(\frac23,\frac{16}3\right)$ (maximum $v=\frac{16}3$) and ending at $t=3$ where $v=-11$.", "Plot $y=4+4x-3x^2$ with window $0\\le x\\le3$ to check the shape."),
        step("(c)", r"Split at the sign change $t=2$", ["(M1)","A1","A1"], r"$$\int_0^2v\,dt=\Big[4t+2t^2-t^3\Big]_0^2=8,\qquad\int_2^3v\,dt=\Big[4t+2t^2-t^3\Big]_2^3=3-8=-5$$"),
        step("(c)", r"Add the magnitudes", ["(M1)","A1"], r"$$\text{total distance}=8+|-5|=13\ \text{m}$$")],
 final=r"(a) $t=\frac23$ s; $s=\frac{88}{27}$ m &nbsp; (c) $13$ m", ms_notes="In (b), the last two A marks require a concave-down parabola; the 3 must be clearly indicated on the $t$-axis.")
Q10["steps"][3]["contentLatex"] = r"A concave-down parabola on $0\le t\le3$ starting at $(0,4)$, crossing the $t$-axis at $t=2$, with vertex at $t=\frac23$ (where $v=\frac{16}3$) and ending at $t=3$ (below the axis)."

Q11 = problem(**B, qnum=11, marks=14, subtopic="AHL 5.19", difficulty="Hard", pdf_page=14, secondary=["AHL 1.15", "AHL 5.13"], parts=[],
 statement=r"",
 steps=[],
 final="")
Q11 = problem(**B, qnum=11, marks=14, subtopic="AHL 5.19", difficulty="Hard", pdf_page=14, secondary=["AHL 1.15", "AHL 5.13"],
 statement=r"Consider the function $f(x)=x^2e^x$.",
 parts=[P("(a)", 7, r"Prove by mathematical induction that $\dfrac{d^n}{dx^n}\left(x^2e^x\right)=\left[x^2+2nx+n(n-1)\right]e^x$ for $n\in\mathbb{Z}^+$."),
        P("(b)", 3, r"Hence or otherwise, determine the Maclaurin series of $f(x)=x^2e^x$ in ascending powers of $x$, up to and including the term in $x^4$."),
        P("(c)", 4, r"Hence or otherwise, determine the value of $\displaystyle\lim_{x\to0}\left[\frac{\left(x^2e^x-x^2\right)^3}{x^9}\right]$.")],
 steps=[step("(a)", r"Base case $n=1$", ["A1","A1"], r"$\dfrac d{dx}(x^2e^x)=x^2e^x+2xe^x=e^x(x^2+2x)$, and the formula gives $\left[x^2+2(1)x+1(0)\right]e^x=e^x(x^2+2x)$. True for $n=1$."),
        step("(a)", r"Assume true for $n=k$", ["M1"], r"$\dfrac{d^k}{dx^k}(x^2e^x)=\left[x^2+2kx+k(k-1)\right]e^x$"),
        step("(a)", r"Differentiate once more", ["M1","A1","A1"], r"$$\frac{d^{k+1}}{dx^{k+1}}(x^2e^x)=(2x+2k)e^x+\left[x^2+2kx+k(k-1)\right]e^x=\left[x^2+2(k+1)x+k(k+1)\right]e^x$$ which is the formula with $n=k+1$."),
        step("(a)", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k\Rightarrow$ true for $n=k+1$; so true for all $n\in\mathbb{Z}^+$ by induction."),
        step("(b)", r"Evaluate derivatives at $0$", ["(M1)","(M1)"], r"By part (a) at $x=0$: $f^{(n)}(0)=n(n-1)$, so $f(0)=0$, $f'(0)=0$, $f''(0)=2$, $f'''(0)=6$, $f^{(4)}(0)=12$. Use $f(x)=\sum\frac{f^{(n)}(0)}{n!}x^n$."),
        step("(b)", r"Maclaurin series", ["A1"], r"$$f(x)=x^2+x^3+\tfrac12x^4+\dots$$ *(Alternatively $x^2\times$ the series for $e^x$.)*"),
        step("(c)", r"Substitute the series", ["M1","(A1)"], r"$x^2e^x-x^2=x^3+\tfrac12x^4+\dots$, so $\left(x^2e^x-x^2\right)^3=\left(x^3+\tfrac12x^4+\dots\right)^3=x^9\left(1+\tfrac12x+\dots\right)^3$."),
        step("(c)", r"Take the limit", ["A1","A1"], r"$$\lim_{x\to0}\frac{x^9\left(1+\frac12x+\dots\right)^3}{x^9}=1$$ *(Method 2: write the limit as $\left(\frac{e^x-1}{x}\right)^3$ and use l'Hôpital to get $\lim e^x=1$.)*")],
 final=r"(b) $f(x)=x^2+x^3+\frac12x^4+\dots$ &nbsp; (c) $1$", ms_notes="The final R1 in (a) is only awarded if three of the previous four marks were earned.")

Q12 = problem(**B, qnum=12, marks=22, subtopic="AHL 1.14", difficulty="Hard", pdf_page=15, secondary=["AHL 1.13"],
 statement=r"Consider the equation $(z-1)^3=i$, $z\in\mathbb{C}$. The roots of this equation are $\omega_1,\omega_2$ and $\omega_3$, where $\mathrm{Im}(\omega_2)>0$ and $\mathrm{Im}(\omega_3)<0$.",
 parts=[P("(a)", 6, r"(i) Verify that $\omega_1=1+e^{\frac{i\pi}6}$ is a root of this equation. (ii) Find $\omega_2$ and $\omega_3$, expressing these in the form $a+e^{i\theta}$, where $a\in\mathbb{R}$ and $\theta>0$."),
        P("(b)", 4, r"The roots $\omega_1,\omega_2$ and $\omega_3$ are represented by the points A, B and C respectively on an Argand diagram. Plot the points A, B and C on an Argand diagram."),
        P("(c)", 3, r"Find AC."),
        P("(d)", 3, r"Consider the equation $(z-1)^3=iz^3$, $z\in\mathbb{C}$. By using de Moivre's theorem, show that $\alpha=\dfrac1{1-e^{\frac{i\pi}6}}$ is a root of this equation."),
        P("(e)", 6, r"Determine the value of $\mathrm{Re}(\alpha)$.")],
 steps=[step("(a)(i)", r"Cube $\omega_1-1$", ["A1","A1","AG"], r"$(\omega_1-1)^3=\left(e^{\frac{i\pi}6}\right)^3=e^{\frac{i\pi}2}=\cos\frac\pi2+i\sin\frac\pi2=i$"),
        step("(a)(ii)", r"Other cube roots of $i$", ["(M1)","(M1)"], r"$z-1=e^{i\left(\frac\pi2+2\pi k\right)/3}=e^{i\left(\frac\pi6+\frac{4\pi k}6\right)}$"),
        step("(a)(ii)", r"State $\omega_2,\omega_3$", ["A1","A1"], r"$k=1$: $\omega_2=1+e^{\frac{5\pi i}6}$ &nbsp; $k=2$: $\omega_3=1+e^{\frac{9\pi i}6}$ ($=1+e^{\frac{3\pi i}2}=1-i$)."),
        step("(b)", r"Plot the roots", ["(M1)","A1","A1","A1"], r"$\omega_1=\left(1+\frac{\sqrt3}2,\ \frac12\right)$, $\omega_2=\left(1-\frac{\sqrt3}2,\ \frac12\right)$, $\omega_3=(1,-1)$: three points equally spaced on the circle of radius $1$ centred at $1+0i$, forming an equilateral triangle."),
        step("(c)", r"Distance between A and C", ["M1","M1","A1"], r"$\omega_1-\omega_3=\left(\frac{\sqrt3}2+\frac12i\right)-(-i)=\frac{\sqrt3}2+\frac32i$, so $$AC=\sqrt{\tfrac34+\tfrac94}=\sqrt3$$"),
        step("(d)", r"Show $\alpha$ satisfies the equation", ["M1","A1","A1","AG"], r"$\alpha-1=\dfrac{e^{\frac{i\pi}6}}{1-e^{\frac{i\pi}6}}=e^{\frac{i\pi}6}\alpha$, so $(\alpha-1)^3=e^{\frac{i\pi}2}\alpha^3=i\alpha^3$ by de Moivre's theorem."),
        step("(e)", r"Rationalise using half-angle form", ["M1","A1","M1"], r"$1-e^{\frac{i\pi}6}=-2i\sin\frac\pi{12}\,e^{\frac{i\pi}{12}}$, so $$\alpha=\frac{i\,e^{-\frac{i\pi}{12}}}{2\sin\frac\pi{12}}=\frac{\sin\frac\pi{12}+i\cos\frac\pi{12}}{2\sin\frac\pi{12}}=\frac12+\frac i2\cot\frac\pi{12}$$"),
        step("(e)", r"Real part", ["A1","A1","A1"], r"$$\mathrm{Re}(\alpha)=\frac12$$")],
 final=r"(a) $\omega_2=1+e^{\frac{5\pi i}6}$, $\omega_3=1+e^{\frac{3\pi i}2}$ &nbsp; (c) $\sqrt3$ &nbsp; (e) $\mathrm{Re}(\alpha)=\frac12$",
 ms_notes="Other methods for (e) multiply numerator and denominator by the conjugate and rewrite in Cartesian form; the final A mark does not depend on a correct imaginary part.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
