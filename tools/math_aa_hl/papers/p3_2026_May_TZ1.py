from common import *
B = dict(year=2026, session="May", paper="P3", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2026-May-P3-TZ1_p"

Q1 = problem(**B, qnum=1, marks=30, subtopic="SL 1.2", difficulty="Hard", pdf_page=4, secondary=["SL 5.5", "AHL 1.15", "SL 5.11"], diagrams=[D + "5.png"],
 statement=r"**This question considers different methods of summing powers of integers.**" "\n\n"
 r"The sum of the first $n$ positive integers, each raised to the power zero, is given by $S_0(n)=1^0+2^0+\ldots+n^0$ where $n\in\mathbb Z^+$." "\n\n"
 r"The sum of the first $n$ positive integers, each raised to the power $1$, is given by $S_1(n)=1^1+2^1+\ldots+n^1$ where $n\in\mathbb Z^+$." "\n\n"
 r"The sum of the first $n$ square numbers is given by $S_2(n)=1^2+2^2+3^2+\ldots+n^2$ where $n\in\mathbb Z^+$." "\n\n"
 r"The graph shows three rectangles, where the heights of the rectangles are consecutive square numbers, and the width of each rectangle is $1$. The graph may be extended in a similar way to include any number of rectangles. The curve $y=f(x)$ passes through the top right corner of each rectangle." "\n\n"
 r"Consider the sequence $u_n=n^3-(n-1)^3$ for $n\in\mathbb Z^+$. Some values of $u_n$ and $\sum_{r=1}^nu_r$ are:" "\n\n"
 r"| $n$ | $u_n$ | $\sum_{r=1}^nu_r$ |" "\n" r"|---|---|---|" "\n" r"| $1$ | $1$ | $1$ |" "\n" r"| $2$ | $7$ | $8$ |" "\n" r"| $3$ | $a$ | $b$ |" "\n" r"| $4$ | $37$ | $64$ |",
 parts=[P("(a)(i)", 1, r"Find the value of $S_0(4)$."),
        P("(a)(ii)", 1, r"Write down a simplified expression for $S_0(n)$."),
        P("(b)", 3, r"Use the fact that $S_1(n)$ is the sum of $n$ terms of an arithmetic sequence to show that $S_1(n)=\dfrac{n^2}2+\dfrac n2$."),
        P("(c)", 1, r"Find $S_2(5)$."),
        P("(d)(i)", 1, r"Write down an expression for $f(x)$."),
        P("(d)(ii)", 4, r"By considering the total area of the first $n$ rectangles and the area under the curve, show that $S_2(n)>\dfrac{n^3}3$."),
        P("(d)(iii)", 4, r"Use a similar method to show that $S_2(n)<\dfrac{n^3}3+n^2+n$."),
        P("(e)(i)", 1, r"Find the value of $a$."),
        P("(e)(ii)", 1, r"Find the value of $b$."),
        P("(f)(i)", 1, r"Suggest an expression for $\sum_{r=1}^nu_r$ in terms of $n$."),
        P("(f)(ii)", 3, r"Use the definition of $u_n$ to prove that your suggestion is true."),
        P("(g)(i)", 2, r"Find a quadratic expression for $u_n$."),
        P("(g)(ii)", 2, r"Hence, write $\sum_{r=1}^nu_r$ in terms of $S_2(n)$, $S_1(n)$ and $S_0(n)$."),
        P("(g)(iii)", 3, r"Hence, show that $S_2(n)=\dfrac{n^3}3+\dfrac{n^2}2+\dfrac n6$."),
        P("(g)(iv)", 2, r"Show that the expression for $S_2(n)$ given in (g)(iii) is consistent with the inequalities in part (d).")],
 steps=[
  step("(a)(i)", r"Count terms", ["A1"], r"$S_0(4)=1+1+1+1=4$"),
  step("(a)(ii)", r"General", ["A1"], r"$S_0(n)=n$"),
  step("(b)", r"Arithmetic series", ["A1", "M1", "A1"], r"$u_1=1$, $d=1$: $S_1(n)=\dfrac n2\left(2+(n-1)\right)=\dfrac{n(n+1)}2=\dfrac{n^2}2+\dfrac n2$"),
  step("(c)", r"Add squares", ["A1"], r"$1+4+9+16+25=55$"),
  step("(d)(i)", r"Curve", ["A1"], r"$f(x)=x^2$"),
  step("(d)(ii)", r"Compare areas", ["R1", "A1", "M1", "A1"], r"The rectangles lie above the curve between $0$ and $n$, so their total area $S_2(n)$ exceeds the area under the curve:" "\n\n" r"$S_2(n)>\displaystyle\int_0^nx^2\,\mathrm dx=\frac{n^3}3$"),
  step("(d)(iii)", r"Curve through the top-left corners", ["R1", "M1", "A1", "A1"], r"The curve $y=(x+1)^2$ passes through the top-left corner of each rectangle, so it lies above the rectangles:" "\n\n" r"$S_2(n)<\displaystyle\int_0^n(x+1)^2\,\mathrm dx=\left[\frac{x^3}3+x^2+x\right]_0^n=\frac{n^3}3+n^2+n$"),
  step("(e)(i)", r"$u_3$", ["A1"], r"$a=27-8=19$"),
  step("(e)(ii)", r"Running total", ["A1"], r"$b=8+19=27$"),
  step("(f)(i)", r"Pattern", ["A1"], r"$\displaystyle\sum_{r=1}^nu_r=n^3$"),
  step("(f)(ii)", r"Telescoping sum", ["M1", "A1", "A1"], r"$\displaystyle\sum_{r=1}^nu_r=\left(1^3-0^3\right)+\left(2^3-1^3\right)+\cdots+\left(n^3-(n-1)^3\right)$; all intermediate terms cancel, leaving $n^3-0^3=n^3$."),
  step("(g)(i)", r"Expand", ["M1", "A1"], r"$u_n=n^3-\left(n^3-3n^2+3n-1\right)=3n^2-3n+1$"),
  step("(g)(ii)", r"Split the sum", ["M1", "A1"], r"$\displaystyle\sum_{r=1}^nu_r=3\sum r^2-3\sum r+\sum1=3S_2(n)-3S_1(n)+S_0(n)$"),
  step("(g)(iii)", r"Solve for $S_2$", ["M1", "M1", "A1"], r"$n^3=3S_2(n)-\dfrac{3n(n+1)}2+n\Rightarrow3S_2(n)=n^3+\dfrac{3n^2}2+\dfrac{3n}2-n\Rightarrow S_2(n)=\dfrac{n^3}3+\dfrac{n^2}2+\dfrac n6$"),
  step("(g)(iv)", r"Check the bounds", ["R1", "R1"], r"$\dfrac{n^2}2+\dfrac n6>0$ for $n>0$, so $S_2(n)>\dfrac{n^3}3$. Also $\dfrac{n^2}2<n^2$ and $\dfrac n6<n$, so $S_2(n)<\dfrac{n^3}3+n^2+n$."),
 ],
 final=r"(a) $4$; $n$; (c) $55$; (d) $f(x)=x^2$; (e) $a=19$, $b=27$; (f) $n^3$; (g) $u_n=3n^2-3n+1$; $3S_2-3S_1+S_0$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=25, subtopic="AHL 1.13", difficulty="Hard", pdf_page=7, secondary=["AHL 5.14", "SL 3.5", "SL 3.6"], diagrams=[D + "9.png"],
 statement=r"**This question asks you to explore curves in the complex plane defined by $r=a+b\sin\theta$, where $a$ and $b$ are real constants.**" "\n\n"
 r"A complex number $z$ can be represented by a point in the complex plane whose position is determined by the modulus, $r$, and the argument, $\theta$, of $z$. The set of points which satisfy a given relationship between $r$ and $\theta$ form a curve in the complex plane." "\n\n"
 r"First consider the case where $a=4$ and $b=0$ so that $r=4$. The curve defined by $r=4$ is the set of points in the complex plane which represent complex numbers with a modulus of $4$." "\n\n"
 r"Now consider the case where $a=0$ and $b=4$ so that $r=4\sin\theta$, where $0\le\theta\le\pi$." "\n\n"
 r"Finally, consider the case where $a=4$ and $b=4$. The curve defined by $r=4+4\sin\theta$, where $0\le\theta\le2\pi$, is shown on the Argand diagram. The curve has a horizontal tangent at point A, point B and point C. The real parts of the numbers represented by A, B and C are negative, positive and zero, respectively.",
 parts=[P("(a)(i)", 1, r"Suppose that $z$ is a complex number such that $r=4$. Find all possible values of $z$ such that $z$ is purely real."),
        P("(a)(ii)", 1, r"Find all possible values of $z$ such that $z$ is purely imaginary."),
        P("(a)(iii)", 1, r"Find all possible values of $z$ such that the argument of $z$ is $\dfrac\pi4$."),
        P("(b)", 2, r"Sketch the curve defined by $r=4$ on an Argand diagram, showing clearly the values of the intercepts with the real and imaginary axes."),
        P("(c)(i)", 1, r"Suppose that $z$ is a complex number such that $r=4\sin\theta$, where $0\le\theta\le\pi$. Write down the greatest possible value of $r$."),
        P("(c)(ii)", 2, r"For this value of $r$, find $z$."),
        P("(d)", 4, r"Use the identities $x\equiv r\cos\theta$ and $y\equiv r\sin\theta$ to show that the points on the curve defined by $r=4\sin\theta$ lie on the curve $x^2+(y-2)^2=4$, where $x=\mathrm{Re}(z)$ and $y=\mathrm{Im}(z)$."),
        P("(e)(i)", 3, r"Consider the curve $x^2+(y-2)^2=4$. Find an expression for $\dfrac{\mathrm dy}{\mathrm dx}$ in terms of $x$ and $y$."),
        P("(e)(ii)", 2, r"Hence or otherwise, find the values of $x$ for which the gradient of the curve is undefined."),
        P("(f)", 1, r"The curve defined by $r=4\sin\theta$, where $0\le\theta\le\pi$, is a circle. Sketch this curve on an Argand diagram, showing clearly the values of any intercepts with the real and imaginary axes."),
        P("(g)", 5, r"For $r=4+4\sin\theta$, use the identities $x\equiv r\cos\theta$ and $y\equiv r\sin\theta$ to show that the gradient of the curve at the point $(r\cos\theta,r\sin\theta)$ is given by $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{\cos\theta(1+2\sin\theta)}{1-\sin\theta-2\sin^2\theta}$."),
        P("(h)", 2, r"Hence, find the value of $\theta$ which corresponds to the point A.")],
 steps=[
  step("(a)(i)", r"Real", ["A1"], r"$z=4$ or $z=-4$"),
  step("(a)(ii)", r"Imaginary", ["A1"], r"$z=4\mathrm i$ or $z=-4\mathrm i$"),
  step("(a)(iii)", r"Argument $\frac\pi4$", ["A1"], r"$z=4\left(\cos\frac\pi4+\mathrm i\sin\frac\pi4\right)=2\sqrt2+2\sqrt2\,\mathrm i$"),
  step("(b)", r"Sketch", ["A1", "A1"], r"A circle centred at $0$ with radius $4$, meeting the axes at $\pm4$ and $\pm4\mathrm i$."),
  step("(c)(i)", r"Maximum", ["A1"], r"$r_{\max}=4$"),
  step("(c)(ii)", r"Corresponding $z$", ["(A1)", "A1"], r"$\theta=\dfrac\pi2$, so $z=4\left(\cos\frac\pi2+\mathrm i\sin\frac\pi2\right)=4\mathrm i$"),
  step("(d)", r"Convert to Cartesian", ["M1", "A1"], r"$r=4\sin\theta\Rightarrow r^2=4r\sin\theta\Rightarrow x^2+y^2=4y$"),
  step("(d)", r"Complete the square", ["A1", "A1"], r"$x^2+y^2-4y+4=4\Rightarrow x^2+(y-2)^2=4$"),
  step("(e)(i)", r"Implicit differentiation", ["M1", "A1", "A1"], r"$2x+2(y-2)\dfrac{\mathrm dy}{\mathrm dx}=0\Rightarrow\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{-x}{y-2}=\dfrac{x}{2-y}$"),
  step("(e)(ii)", r"Vertical tangents", ["(M1)", "A1"], r"Undefined when $y=2$: $x^2=4\Rightarrow x=\pm2$"),
  step("(f)", r"Sketch", ["A1"], r"A circle centre $2\mathrm i$, radius $2$, passing through the origin, with highest point at $4\mathrm i$ (intercepts $0$ and $4\mathrm i$)."),
  step("(g)", r"Parametrise", ["M1", "A1"], r"$x=(4+4\sin\theta)\cos\theta$, $y=(4+4\sin\theta)\sin\theta$" "\n\n" r"$\dfrac{\mathrm dx}{\mathrm d\theta}=4\cos^2\theta-4\sin\theta-4\sin^2\theta=4-4\sin\theta-8\sin^2\theta$"),
  step("(g)", r"Derivative of $y$", ["A1"], r"$\dfrac{\mathrm dy}{\mathrm d\theta}=4\cos\theta\sin\theta+(4+4\sin\theta)\cos\theta=4\cos\theta+8\sin\theta\cos\theta$"),
  step("(g)", r"Divide", ["M1", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{\mathrm dy/\mathrm d\theta}{\mathrm dx/\mathrm d\theta}=\dfrac{4\cos\theta(1+2\sin\theta)}{4\left(1-\sin\theta-2\sin^2\theta\right)}=\dfrac{\cos\theta(1+2\sin\theta)}{1-\sin\theta-2\sin^2\theta}$"),
  step("(h)", r"Horizontal tangent", ["(M1)", "A1"], r"$\cos\theta(1+2\sin\theta)=0$. A is in the third quadrant (negative real and imaginary parts), so $\sin\theta=-\dfrac12$ with $\cos\theta<0$: $\theta=\dfrac{7\pi}6\;(\approx3.67)$."),
 ],
 final=r"(a) $\pm4$; $\pm4\mathrm i$; $2\sqrt2+2\sqrt2\mathrm i$; (c) $4$, $z=4\mathrm i$; (e) $\frac{x}{2-y}$; $x=\pm2$; (h) $\theta=\frac{7\pi}6$", ms_notes=r"")

PROBLEMS = [Q1, Q2]
