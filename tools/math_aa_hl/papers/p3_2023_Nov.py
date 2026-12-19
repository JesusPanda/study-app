from common import *
B = dict(year=2023, session="Nov", paper="P3", tz="", section="B", calculator=True)

Q1 = problem(**B, qnum=1, marks=24, subtopic="SL 5.8", difficulty="Hard", pdf_page=3, secondary=["SL 5.7", "AHL 2.12", "AHL 1.15"],
 statement=r"**This question asks you to explore some properties of the family of curves $y=x^3+ax^2+b$ where $x\in\mathbb R$ and $a$, $b$ are real parameters.**" "\n\n"
 r"Consider the family of curves $y=x^3+ax^2+b$ for $x\in\mathbb R$, where $a\in\mathbb R$, $a\ne0$ and $b\in\mathbb R$." "\n\n"
 r"In parts (a) and (b), consider the case where $a=3$. In part (c), consider the case where $a=-3$. In the remaining parts, consider the curve $y=x^3+ax^2+b$ for $a\in\mathbb R$, $a\ne0$ and $b\in\mathbb R$.",
 parts=[P("(a)", 2, r"By systematically varying the value of $b$, or otherwise, find the two values of $b$ such that the curve $y=x^3+3x^2+b$ has exactly two $x$-axis intercepts."),
        P("(b)(i)", 1, r"Write down the set of values of $b$ such that the curve $y=x^3+3x^2+b$ has exactly one $x$-axis intercept."),
        P("(b)(ii)", 1, r"Write down the set of values of $b$ such that the curve $y=x^3+3x^2+b$ has exactly three $x$-axis intercepts."),
        P("(c)(i)", 1, r"Write down the set of values of $b$ such that the curve $y=x^3-3x^2+b$ has exactly two $x$-axis intercepts."),
        P("(c)(ii)", 1, r"Write down the set of values of $b$ such that the curve $y=x^3-3x^2+b$ has exactly one $x$-axis intercept."),
        P("(c)(iii)", 1, r"Write down the set of values of $b$ such that the curve $y=x^3-3x^2+b$ has exactly three $x$-axis intercepts."),
        P("(d)", 1, r"Consider the case where the curve has exactly three $x$-axis intercepts. State whether each point of zero gradient is located above or below the $x$-axis."),
        P("(e)", 5, r"Show that the curve has a point of zero gradient at $\mathrm P(0,b)$ and a point of zero gradient at $\mathrm Q\left(-\dfrac23a,\ \dfrac4{27}a^3+b\right)$."),
        P("(f)(i)", 3, r"Consider the points P and Q for $a>0$ and $b>0$. Find an expression for $\dfrac{\mathrm d^2y}{\mathrm dx^2}$ and hence determine whether each point is a local maximum or a local minimum."),
        P("(f)(ii)", 1, r"Determine whether each point is located above or below the $x$-axis."),
        P("(g)(i)", 1, r"Consider the points P and Q for $a<0$ and $b>0$. State whether P is a local maximum or a local minimum and whether it is above or below the $x$-axis."),
        P("(g)(ii)", 1, r"State the conditions on $a$ and $b$ that determine when Q is below the $x$-axis."),
        P("(h)", 5, r"Prove that if $4a^3b+27b^2<0$ then the curve $y=x^3+ax^2+b$ has exactly three $x$-axis intercepts.")],
 steps=[
  step("(a)", r"Turning points sit on the axis", ["(M1)", "A1"], r"For $a=3$ the turning points are at $x=0$ ($y=b$) and $x=-2$ ($y=4+b$). Exactly two intercepts when one of them lies on the axis: $b=-4$ or $b=0$.", gdc=r"Graph $y=x^3+3x^2+b$ with a slider for $b$."),
  step("(b)(i)", r"One intercept", ["A1"], r"$b<-4$ or $b>0$"),
  step("(b)(ii)", r"Three intercepts", ["A1"], r"$-4<b<0$"),
  step("(c)(i)", r"Two intercepts", ["A1"], r"For $a=-3$ the turning points are $(0,b)$ and $(2,b-4)$: $b=0$ or $b=4$."),
  step("(c)(ii)", r"One intercept", ["A1"], r"$b<0$ or $b>4$"),
  step("(c)(iii)", r"Three intercepts", ["A1"], r"$0<b<4$"),
  step("(d)", r"Position of turning points", ["A1"], r"One point of zero gradient is above the $x$-axis and the other is below it."),
  step("(e)", r"Solve $y'=0$", ["(A1)", "M1", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=3x^2+2ax=x(3x+2a)=0\Rightarrow x=0$ or $x=-\dfrac23a$. At $x=0$, $y=b$, so $\mathrm P(0,b)$ is a point of zero gradient."),
  step("(e)", r"Height of Q", ["(M1)", "A1"], r"$y=\left(-\dfrac23a\right)^3+a\left(-\dfrac23a\right)^2+b=-\dfrac8{27}a^3+\dfrac{12}{27}a^3+b=\dfrac4{27}a^3+b$, so Q is $\left(-\dfrac23a,\dfrac4{27}a^3+b\right)$."),
  step("(f)(i)", r"Second derivative test", ["A1", "R1", "R1"], r"$\dfrac{\mathrm d^2y}{\mathrm dx^2}=6x+2a$. At P: $2a>0$, so P is a local minimum. At Q: $6\left(-\dfrac23a\right)+2a=-2a<0$, so Q is a local maximum."),
  step("(f)(ii)", r"Signs", ["A1"], r"$b>0$ and $\dfrac4{27}a^3+b>0$, so both P and Q are above the $x$-axis."),
  step("(g)(i)", r"P when $a<0$", ["A1"], r"$\dfrac{\mathrm d^2y}{\mathrm dx^2}=2a<0$ at P, so P is a local maximum, and it is above the $x$-axis since $b>0$."),
  step("(g)(ii)", r"Q below the axis", ["A1"], r"$\dfrac4{27}a^3+b<0$"),
  step("(h)", r"Factorise", ["(M1)", "A1"], r"$4a^3b+27b^2=27b\left(\dfrac4{27}a^3+b\right)<0$"),
  step("(h)", r"Opposite signs", ["A1", "R1", "R1"], r"So $b$ and $\dfrac4{27}a^3+b$ have opposite signs: either $b>0$ and $\dfrac4{27}a^3+b<0$, or $b<0$ and $\dfrac4{27}a^3+b>0$." "\n\n" r"These are the $y$-coordinates of P and Q, so the two points of zero gradient lie on opposite sides of the $x$-axis. A cubic whose turning points lie on opposite sides of the $x$-axis has exactly three $x$-axis intercepts."),
 ],
 final=r"(a) $b=-4,0$; (b) $b<-4$ or $b>0$; $-4<b<0$; (c) $b=0,4$; $b<0$ or $b>4$; $0<b<4$; (f) P min, Q max, both above; (g) P max, above; $\frac4{27}a^3+b<0$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=31, subtopic="AHL 5.18", difficulty="Hard", pdf_page=5, secondary=["AHL 5.14", "AHL 5.17", "AHL 3.10"],
 statement=r"**This question begins by asking you to examine families of curves that intersect every member of another family of curves at right-angles. You will then examine a family of curves that intersects every member of another family of curves at an acute angle, $\alpha$.**" "\n\n"
 r"Consider a family of straight lines, $L$, with equation $y=mx$, where $m$ is a parameter. Each member of $L$ intersects every member of a family of curves, $C$, at right-angles. (In part (a), you are not required to consider the case where $x=0$.)" "\n\n"
 r"A family of curves has equation $y^2=4a^2-4ax$ where $a$ is a positive real parameter. A second family of curves has equation $y^2=4b^2+4bx$ where $b$ is a positive real parameter." "\n\n"
 r"Consider two families of curves, $F$ and $G$. The gradient of $F$ is denoted by $f(x,y)$ and the gradient of $G$ is denoted by $g(x,y)$. Each member of $F$ intersects every member of $G$ at an acute angle, $\alpha$. It can be shown that" "\n\n"
 r"$$g(x,y)=\frac{f(x,y)+\tan\alpha}{1-f(x,y)\tan\alpha}.$$" "\n\n"
 r"In part (e), consider the specific case where $f(x,y)=-\dfrac xy$, for $x\ne0$, $y\ne0$ and $\alpha=\dfrac\pi4$.",
 parts=[P("(a)(i)", 1, r"Write down an expression for the gradient of $L$ in terms of $x$ and $y$."),
        P("(a)(ii)", 1, r"Hence show that the gradient of $C$ is given by $\dfrac{\mathrm dy}{\mathrm dx}=-\dfrac xy$."),
        P("(a)(iii)", 2, r"By solving the differential equation $\dfrac{\mathrm dy}{\mathrm dx}=-\dfrac xy$, show that the family of curves, $C$, has equation $x^2+y^2=k$ where $k$ is a parameter."),
        P("(b)", 3, r"Consider the case where $a=2$ and $b=1$. On the same set of axes, sketch the curves $y^2=16-8x$ and $y^2=4+4x$. On your sketch, clearly label each curve and any $x$-intercepts. (You are not required to find the coordinates of any points of intersection of the two curves.)"),
        P("(c)", 6, r"By solving $y^2=4a^2-4ax$ and $y^2=4b^2+4bx$ simultaneously, show that these curves intersect at the points $\mathrm M\left(a-b,\,2\sqrt{ab}\right)$ and $\mathrm N\left(a-b,\,-2\sqrt{ab}\right)$."),
        P("(d)", 5, r"At point M, show that the curves $y^2=4a^2-4ax$ and $y^2=4b^2+4bx$ intersect at right-angles."),
        P("(e)(i)", 2, r"Show that $g(x,y)=\dfrac{y-x}{y+x}$."),
        P("(e)(ii)", 9, r"Hence, by solving the homogeneous differential equation $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{y-x}{y+x}$, find a general equation that represents this family of curves, $G$. Give your answer in the form $h(x,y)=d$ where $d$ is a parameter."),
        P("(f)", 2, r"By considering $\displaystyle\lim_{\alpha\to\frac\pi2}\tan\alpha$, show that, for all finite $f(x,y)$, $\displaystyle\lim_{\alpha\to\frac\pi2}g(x,y)=-\frac{1}{f(x,y)}$.")],
 steps=[
  step("(a)(i)", r"Gradient of $L$", ["A1"], r"$m=\dfrac yx$"),
  step("(a)(ii)", r"Perpendicular gradient", ["A1"], r"The gradient of $C$ is the negative reciprocal: $\dfrac{\mathrm dy}{\mathrm dx}=-\dfrac1m=-\dfrac xy$."),
  step("(a)(iii)", r"Separate variables", ["(M1)", "A1"], r"$\displaystyle\int y\,\mathrm dy=-\int x\,\mathrm dx\Rightarrow\frac{y^2}2=-\frac{x^2}2+c\Rightarrow x^2+y^2=k$ where $k=2c$."),
  step("(b)", r"Sketch", ["A1", "A1", "A1"], r"$y^2=16-8x$ is a parabola opening to the left with vertex $(2,0)$; $y^2=4+4x$ is a parabola opening to the right with vertex $(-1,0)$. They intersect at two points, one in the first quadrant and one in the fourth. $x$-intercepts: $2$ and $-1$."),
  step("(c)", r"Equate and factorise", ["(M1)", "R1", "A1"], r"$4a^2-4ax=4b^2+4bx\Rightarrow a^2-b^2=(a+b)x\Rightarrow(a+b)(a-b-x)=0$. Since $a,b>0$, $a+b\ne0$, so $x=a-b$."),
  step("(c)", r"Find $y$", ["(M1)", "A1", "A1"], r"$y^2=4a^2-4a(a-b)=4ab\Rightarrow y=\pm2\sqrt{ab}$, giving $\mathrm M\left(a-b,2\sqrt{ab}\right)$ and $\mathrm N\left(a-b,-2\sqrt{ab}\right)$."),
  step("(d)", r"Implicit differentiation", ["(M1)", "A1"], r"$2y\dfrac{\mathrm dy}{\mathrm dx}=-4a\Rightarrow\dfrac{\mathrm dy}{\mathrm dx}=-\dfrac{2a}{y}$; $\;2y\dfrac{\mathrm dy}{\mathrm dx}=4b\Rightarrow\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{2b}{y}$"),
  step("(d)", r"Gradients at M", ["(M1)", "A1", "A1"], r"At $y=2\sqrt{ab}$: gradients $-\dfrac{a}{\sqrt{ab}}=-\sqrt{\dfrac ab}$ and $\dfrac{b}{\sqrt{ab}}=\sqrt{\dfrac ba}$. Their product is $-\sqrt{\dfrac ab}\cdot\sqrt{\dfrac ba}=-1$, so the curves meet at right angles at M."),
  step("(e)(i)", r"Substitute $\tan\frac\pi4=1$", ["(A1)", "A1"], r"$g(x,y)=\dfrac{-\frac xy+1}{1+\frac xy}=\dfrac{\frac{y-x}{y}}{\frac{y+x}{y}}=\dfrac{y-x}{y+x}$"),
  step("(e)(ii)", r"Substitute $y=vx$", ["(M1)", "(A1)", "(A1)"], r"$\dfrac{\mathrm dy}{\mathrm dx}=v+x\dfrac{\mathrm dv}{\mathrm dx}=\dfrac{vx-x}{vx+x}=\dfrac{v-1}{v+1}$"),
  step("(e)(ii)", r"Simplify", ["(M1)", "(A1)"], r"$x\dfrac{\mathrm dv}{\mathrm dx}=\dfrac{v-1}{v+1}-v=\dfrac{v-1-v^2-v}{v+1}=-\dfrac{v^2+1}{v+1}$"),
  step("(e)(ii)", r"Separate and integrate", ["(M1)", "A1", "A1"], r"$\displaystyle\int\frac{v+1}{v^2+1}\,\mathrm dv=-\int\frac1x\,\mathrm dx\Rightarrow\frac12\ln\left(v^2+1\right)+\arctan v=-\ln|x|+d$"),
  step("(e)(ii)", r"Back-substitute", ["A1"], r"$\dfrac12\ln\left(\dfrac{y^2}{x^2}+1\right)+\arctan\dfrac yx+\ln|x|=d$" "\n\n" r"(equivalently $\dfrac12\ln\left(x^2+y^2\right)+\arctan\dfrac yx=d$)."),
  step("(f)", r"Divide through by $\tan\alpha$", ["M1", "A1"], r"$g(x,y)=\dfrac{\frac{f(x,y)}{\tan\alpha}+1}{\frac1{\tan\alpha}-f(x,y)}$. As $\alpha\to\frac\pi2$, $\tan\alpha\to\infty$ so $\dfrac1{\tan\alpha}\to0$, giving $\displaystyle\lim_{\alpha\to\frac\pi2}g(x,y)=\frac{0+1}{0-f(x,y)}=-\frac1{f(x,y)}$."),
 ],
 final=r"(a) $\frac yx$; $x^2+y^2=k$; (c) M$(a-b,2\sqrt{ab})$, N$(a-b,-2\sqrt{ab})$; (e) $\frac12\ln\left(\frac{y^2}{x^2}+1\right)+\arctan\frac yx+\ln|x|=d$; (f) $-\frac1{f(x,y)}$", ms_notes=r"")

PROBLEMS = [Q1, Q2]
