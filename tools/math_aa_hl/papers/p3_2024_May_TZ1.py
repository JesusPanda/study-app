from common import *
B = dict(year=2024, session="May", paper="P3", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2024-May-P3-TZ1_p"

Q1 = problem(**B, qnum=1, marks=27, subtopic="SL 4.7", difficulty="Hard", pdf_page=3, secondary=["SL 1.8", "SL 4.8", "SL 5.6"],
 statement=r"**This question considers two possible models for the occurrence of random events in a computer game.**" "\n\n"
 r"In a new computer game, each time a player performs an action, there is a random chance that the action will be boosted, meaning that it provides a benefit to the player. The designer of this computer game is considering two possible models for when to boost an action." "\n\n"
 r"In the first model, the probability that an action will be boosted is constant. Let $X$ be the number of actions until the first boost occurs." "\n\n"
 r"Consider the sum of an infinite geometric sequence, with first term $a$ and common ratio $r$ ($|r|<1$): $a+ar+ar^2+ar^3+\ldots=\dfrac{a}{1-r}$." "\n\n"
 r"It can be shown that $\mathrm{Var}(X)=\dfrac{1-p}{p^2}$." "\n\n"
 r"In the designer's second model, the initial probability that an action is boosted is $0.2$, and each time an action occurs that is not boosted, the probability that the next action is boosted increases by $0.2$. After an action has been boosted, the probability resets to $0.2$ for the next action. Let $Y$ be the number of actions until the first boost occurs. The probability distribution of $Y$ is:" "\n\n"
 r"| $y$ | $1$ | $2$ | $3$ | $4$ | $5$ |" "\n" r"|---|---|---|---|---|---|" "\n" r"| $\mathrm P(Y=y)$ | $0.2$ | $m$ | $0.288$ | $n$ | $0.0384$ |",
 parts=[P("(a)(i)", 2, r"Suppose the probability that an action will be boosted is $0.1$. Find the probability that the first boost occurs on the third action."),
        P("(a)(ii)", 3, r"Find the probability that at least one boost occurs in the first six actions."),
        P("(b)(i)", 1, r"Suppose the probability that an action will be boosted is $p$, where $0<p<1$. Explain why the probability that the first boost occurs on the $x$th action is $p(1-p)^{x-1}$."),
        P("(b)(ii)", 1, r"Hence, write down an expression, using sigma notation, for $\mathrm E(X)$ in terms of $x$ and $p$."),
        P("(c)(i)", 4, r"By differentiating both sides of the geometric series equation with respect to $r$, find an expression for $\displaystyle\sum_{n=1}^{\infty}nar^{n-1}$ in terms of $a$ and $r$."),
        P("(c)(ii)", 2, r"Hence, show that $\mathrm E(X)=\dfrac1p$."),
        P("(d)", 2, r"Find $\mathrm E(X)$ and $\mathrm{Var}(X)$ when $p=0.1$."),
        P("(e)", 2, r"For the second model, show that the probability that the first boost occurs on the third action is $0.288$."),
        P("(f)", 1, r"Explain why $Y\le5$."),
        P("(g)(i)", 2, r"Find the value of $m$ and the value of $n$."),
        P("(g)(ii)", 2, r"Show that $\mathrm E(Y)=2.5104$."),
        P("(g)(iii)", 2, r"Find $\mathrm{Var}(Y)$."),
        P("(h)(i)", 1, r"Use the expression given in (c)(ii) to find the value of $p$ for which $\mathrm E(X)=\mathrm E(Y)$."),
        P("(h)(ii)", 1, r"Find $\mathrm{Var}(X)$ for this value of $p$."),
        P("(h)(iii)", 1, r"Hence determine, with a reason, which model provides a more consistent experience for the player with respect to boosted actions.")],
 steps=[
  step("(a)(i)", r"Two misses then a boost", ["(M1)", "A1"], r"$0.9\times0.9\times0.1=0.081$"),
  step("(a)(ii)", r"Complement", ["(M1)", "(A1)", "A1"], r"$1-\mathrm P(\text{no boost in 6})=1-0.9^6=0.468558\ldots\approx0.469$"),
  step("(b)(i)", r"Reason", ["A1"], r"The first $x-1$ actions are not boosted (each with probability $1-p$) and the $x$th action is boosted (probability $p$), so the probability is $p(1-p)^{x-1}$."),
  step("(b)(ii)", r"Expectation", ["A1"], r"$\mathrm E(X)=\displaystyle\sum_{x=1}^{\infty}xp(1-p)^{x-1}$"),
  step("(c)(i)", r"Differentiate both sides", ["A1", "M1", "A1", "A1"], r"LHS: $\dfrac{\mathrm d}{\mathrm dr}\left(a+ar+ar^2+\ldots\right)=a+2ar+3ar^2+\ldots=\displaystyle\sum_{n=1}^\infty nar^{n-1}$" "\n\n" r"RHS: $\dfrac{\mathrm d}{\mathrm dr}\,a(1-r)^{-1}=\dfrac{a}{(1-r)^2}$, so $\displaystyle\sum_{n=1}^\infty nar^{n-1}=\frac{a}{(1-r)^2}$."),
  step("(c)(ii)", r"Match the series", ["M1", "A1"], r"With $a=p$, $r=1-p$: $\mathrm E(X)=\dfrac{p}{(1-(1-p))^2}=\dfrac p{p^2}=\dfrac1p$"),
  step("(d)", r"Substitute $p=0.1$", ["A1", "A1"], r"$\mathrm E(X)=10$, $\mathrm{Var}(X)=\dfrac{0.9}{0.01}=90$"),
  step("(e)", r"Increasing probabilities", ["M1", "A1"], r"Not boosted ($0.8$), not boosted ($0.6$), boosted ($0.6$): $0.8\times0.6\times0.6=0.288$"),
  step("(f)", r"Probability reaches 1", ["R1"], r"After four actions that are not boosted, the probability that the next action is boosted is $0.2+4\times0.2=1$, so the fifth action is certain to be boosted."),
  step("(g)(i)", r"Products of probabilities", ["A1", "A1"], r"$m=0.8\times0.4=0.32$, $n=0.8\times0.6\times0.4\times0.8=0.1536$"),
  step("(g)(ii)", r"Expected value", ["M1", "A1"], r"$\mathrm E(Y)=0.2+2(0.32)+3(0.288)+4(0.1536)+5(0.0384)=2.5104$"),
  step("(g)(iii)", r"Variance", ["M1", "A1"], r"$\mathrm{Var}(Y)=0.2+4(0.32)+9(0.288)+16(0.1536)+25(0.0384)-2.5104^2=1.18749\ldots\approx1.19$"),
  step("(h)(i)", r"Equal means", ["A1"], r"$\dfrac1p=2.5104\Rightarrow p=0.398342\ldots\approx0.398$"),
  step("(h)(ii)", r"Variance of $X$", ["A1"], r"$\mathrm{Var}(X)=\dfrac{1-p}{p^2}=3.79170\ldots\approx3.79$"),
  step("(h)(iii)", r"Compare", ["R1"], r"$\mathrm{Var}(X)>\mathrm{Var}(Y)$, so the second model gives a more consistent experience (less variation in the wait for a boost)."),
 ],
 final=r"(a) $0.081$; $0.469$; (c) $\frac{a}{(1-r)^2}$; (d) $10$, $90$; (g) $m=0.32$, $n=0.1536$; $\mathrm{Var}(Y)=1.19$; (h) $p=0.398$, $\mathrm{Var}(X)=3.79$; second model", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=28, subtopic="SL 5.7", difficulty="Hard", pdf_page=5, secondary=["SL 5.8", "AHL 2.12", "SL 2.1"], diagrams=[D + "5.png"],
 statement=r"**This question investigates a ratio of lengths found from the line passing through the points of inflexion of a quartic curve of the form $y=x^4-mx^3+nx$.**" "\n\n"
 r"The curve $y=x^4-3x^3+3x$ has points of inflexion at B and C. The line passing through B and C intersects the curve again at points A and D. This is shown in the graph." "\n\n"
 r"Later, consider the general curve $y=x^4-mx^3+nx$, where $m,n\in\mathbb R$ and $m>0$. Let its points of inflexion be B and C. The line passing through B and C intersects the curve again at points A and D. Let $x_A$ be the $x$-coordinate of point A, and similarly for $x_B$, $x_C$ and $x_D$. It is given that $x_A<x_B<x_C<x_D$.",
 parts=[P("(a)", 3, r"For $y=x^4-3x^3+3x$, find $\dfrac{\mathrm d^2y}{\mathrm dx^2}$."),
        P("(b)", 4, r"Find the coordinates of B and C."),
        P("(c)", 2, r"Show that the equation of the line through B and C is $y=-0.375x$."),
        P("(d)", 2, r"Find, correct to three decimal places, the $x$-coordinate of D."),
        P("(e)", 3, r"For $y=x^4-mx^3+nx$, find the $x$-coordinates of the two points of inflexion in terms of $m$."),
        P("(f)(i)", 1, r"Write down the coordinates of B."),
        P("(f)(ii)", 2, r"Find, in terms of $m$ and $n$, the coordinates of C."),
        P("(g)", 2, r"Show that the equation of the line through B and C is $y=\left(n-\dfrac{m^3}{8}\right)x$."),
        P("(h)", 7, r"Show that $x_A=\dfrac m4-\dfrac m4\sqrt5$."),
        P("(i)", 2, r"Hence, find the exact value of $\dfrac{x_B-x_A}{x_C-x_B}$.")],
 steps=[
  step("(a)", r"Differentiate twice", ["(M1)", "(A1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=4x^3-9x^2+3$, $\dfrac{\mathrm d^2y}{\mathrm dx^2}=12x^2-18x$"),
  step("(b)", r"Solve $y''=0$", ["(M1)", "A1", "A1", "A1"], r"$6x(2x-3)=0\Rightarrow x=0$ or $x=\dfrac32$ (the sign of $y''$ changes at each)." "\n\n" r"B$(0,0)$, C$\left(\dfrac32,-\dfrac9{16}\right)=(1.5,-0.5625)$"),
  step("(c)", r"Line through B and C", ["A1", "A1"], r"The line passes through the origin, with gradient $\dfrac{-0.5625}{1.5}=-0.375$, so $y=-0.375x$."),
  step("(d)", r"Intersection", ["(M1)", "A1"], r"$x^4-3x^3+3x=-0.375x\Rightarrow x(x^3-3x^2+3.375)=0$. The largest root is $x_D=2.427$ (to 3 d.p.).", gdc=r"Graph both and find the right-most intersection."),
  step("(e)", r"General second derivative", ["(A1)", "(A1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=4x^3-3mx^2+n$, $\dfrac{\mathrm d^2y}{\mathrm dx^2}=12x^2-6mx=6x(2x-m)=0\Rightarrow x=0,\ \dfrac m2$"),
  step("(f)(i)", r"B", ["A1"], r"B$(0,0)$"),
  step("(f)(ii)", r"C", ["(M1)", "A1"], r"$y_C=\left(\dfrac m2\right)^4-m\left(\dfrac m2\right)^3+n\dfrac m2=-\dfrac{m^4}{16}+\dfrac{nm}2$, so C is $\left(\dfrac m2,\ -\dfrac{m^4}{16}+\dfrac{nm}2\right)$."),
  step("(g)", r"Gradient of BC", ["(M1)", "A1"], r"Gradient $=\left(-\dfrac{m^4}{16}+\dfrac{nm}2\right)\div\dfrac m2=n-\dfrac{m^3}8$, and the line passes through the origin: $y=\left(n-\dfrac{m^3}8\right)x$."),
  step("(h)", r"Form the intersection equation", ["(M1)", "(M1)", "A1"], r"$x^4-mx^3+nx=\left(n-\dfrac{m^3}8\right)x\Rightarrow x^4-mx^3+\dfrac{m^3}8x=0$. Since $x=0$ and $x=\dfrac m2$ are roots:" "\n\n" r"$x\left(x-\dfrac m2\right)\left(x^2-\dfrac m2x-\dfrac{m^2}4\right)=0$"),
  step("(h)", r"Solve the quadratic", ["A1", "M1", "A1", "A1"], r"$x_A$ and $x_D$ satisfy $x^2-\dfrac m2x-\dfrac{m^2}4=0$:" "\n\n" r"$x=\dfrac{\frac m2\pm\sqrt{\frac{m^2}4+m^2}}{2}=\dfrac m4\pm\dfrac m4\sqrt5$. The smaller root is $x_A=\dfrac m4-\dfrac m4\sqrt5$."),
  step("(i)", r"Ratio", ["(A1)", "A1"], r"$\dfrac{x_B-x_A}{x_C-x_B}=\dfrac{0-\left(\frac m4-\frac m4\sqrt5\right)}{\frac m2-0}=\dfrac{\sqrt5-1}2$ (the reciprocal of the golden ratio)."),
 ],
 final=r"(a) $12x^2-18x$; (b) B$(0,0)$, C$(1.5,-0.5625)$; (d) $2.427$; (e) $0,\frac m2$; (f) C$\left(\frac m2,-\frac{m^4}{16}+\frac{nm}2\right)$; (i) $\frac{\sqrt5-1}2$", ms_notes=r"In (h), dividing by $x$ without justification loses the first A1 only.")

PROBLEMS = [Q1, Q2]
