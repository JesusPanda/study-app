from common import *
B = dict(year=2026, session="May", paper="P3", tz="TZ3", section="B", calculator=True)

Q1 = problem(**B, qnum=1, marks=30, subtopic="AHL 2.12", difficulty="Hard", pdf_page=3, secondary=["AHL 2.14", "SL 5.7", "SL 5.4"],
 statement=r"**This question asks you to investigate some graphical and algebraic properties of a family of quartics of the form $f(x)=x^4+bx^2+d$.**" "\n\n"
 r"The function $f$ is defined by $f(x)=x^4+bx^2+d$, where $b\in\mathbb R$ and $d\in\mathbb R$, $d\ne0$." "\n\n"
 r"A root $\alpha$ is defined as a double root of an equation $f(x)=0$ if both $f(\alpha)=0$ and $f'(\alpha)=0$. In parts (e) to (g), consider the case where the equation $f(x)=0$ has a double root $\alpha$." "\n\n"
 r"In parts (h) and (i), consider $f(x)=x^4+bx^2+d$, where $b\in\mathbb R$, $b<0$ and $d\in\mathbb R$, $d\ne0$. The curve $y=f(x)$ has a point of inflexion at $x=\sqrt{-\dfrac b6}$. The equation of the tangent to the curve $y=f(x)$ at $x=\sqrt{-\dfrac b6}$ has the form $y=-\dfrac{2\sqrt6}9(-b)^{\frac32}x+c$.",
 parts=[P("(a)(i)", 2, r"Consider the case where $b=1$ and $d=1$. Sketch the curve $y=x^4+x^2+1$, labelling any axes intercepts."),
        P("(a)(ii)", 1, r"Hence, state why the equation $x^4+x^2+1=0$ has no real roots."),
        P("(b)", 2, r"Consider the case where $b=-2$ and $d=1$. Sketch the curve $y=x^4-2x^2+1$, labelling any axes intercepts."),
        P("(c)(i)", 2, r"Write down an expression for $f'(x)$."),
        P("(c)(ii)", 3, r"Show that $f'$ is an odd function."),
        P("(d)", 1, r"State a feature of the graph of $y=f(x)$ that indicates whether the equation $f(x)=0$ has a double root $\alpha$."),
        P("(e)", 4, r"Show that $-\alpha$ is also a double root of the equation $f(x)=0$."),
        P("(f)(i)", 3, r"By considering $f'(\alpha)=0$, or otherwise, show that $\alpha^2=-\dfrac b2$."),
        P("(f)(ii)", 2, r"Hence, show that $d=\dfrac{b^2}4$."),
        P("(g)(i)", 1, r"Deduce the set of values of $b$ for which the equation $f(x)=0$ has real roots."),
        P("(g)(ii)", 1, r"Deduce the set of values of $b$ for which the equation $f(x)=0$ has purely imaginary roots."),
        P("(h)", 3, r"Show that the solutions to the equation $f''(x)=0$ are $x=\pm\sqrt{-\dfrac b6}$."),
        P("(i)", 5, r"Show that $c=\dfrac{b^2}{12}+d$.")],
 steps=[
  step("(a)(i)", r"Sketch", ["A1", "A1"], r"A U-shaped curve symmetric about the $y$-axis with a minimum at $(0,1)$; $y$-intercept $1$, no $x$-intercepts."),
  step("(a)(ii)", r"Reason", ["A1"], r"$x^4+x^2+1\ge1>0$ for all real $x$: the graph is always above the $x$-axis."),
  step("(b)", r"Sketch", ["A1", "A1"], r"$y=\left(x^2-1\right)^2$: symmetric about the $y$-axis, minima touching the $x$-axis at $x=\pm1$ and a local maximum at the $y$-intercept $(0,1)$."),
  step("(c)(i)", r"Differentiate", ["A1", "A1"], r"$f'(x)=4x^3+2bx$"),
  step("(c)(ii)", r"Odd function test", ["M1", "A1", "A1"], r"Need $f'(-x)=-f'(x)$: $f'(-x)=4(-x)^3+2b(-x)=-4x^3-2bx=-\left(4x^3+2bx\right)=-f'(x)$."),
  step("(d)", r"Feature", ["A1"], r"At $x=\alpha$ the curve touches (but does not cross) the $x$-axis: the $x$-axis is a tangent at a turning point."),
  step("(e)", r"$-\alpha$ is a root", ["M1", "A1"], r"$f(-\alpha)=(-\alpha)^4+b(-\alpha)^2+d=\alpha^4+b\alpha^2+d=f(\alpha)=0$"),
  step("(e)", r"$-\alpha$ has zero gradient", ["M1", "A1"], r"Since $f'$ is odd, $f'(-\alpha)=-f'(\alpha)=0$. So $-\alpha$ is also a double root."),
  step("(f)(i)", r"Factorise $f'(\alpha)$", ["(M1)", "A1", "A1"], r"$f'(\alpha)=2\alpha\left(2\alpha^2+b\right)=0$. Since $d\ne0$, $\alpha\ne0$ (as $f(0)=d$), so $2\alpha^2+b=0\Rightarrow\alpha^2=-\dfrac b2$."),
  step("(f)(ii)", r"Substitute into $f(\alpha)=0$", ["M1", "A1"], r"$\left(-\dfrac b2\right)^2+b\left(-\dfrac b2\right)+d=0\Rightarrow\dfrac{b^2}4-\dfrac{b^2}2+d=0\Rightarrow d=\dfrac{b^2}4$"),
  step("(g)(i)", r"Real roots", ["A1"], r"$\alpha^2=-\dfrac b2>0$ requires $b<0$."),
  step("(g)(ii)", r"Imaginary roots", ["A1"], r"$\alpha^2<0$ requires $b>0$."),
  step("(h)", r"Second derivative", ["A1", "M1", "A1"], r"$f''(x)=12x^2+2b=0\Rightarrow x^2=-\dfrac b6\Rightarrow x=\pm\sqrt{-\dfrac b6}$"),
  step("(i)", r"Height at the inflexion point", ["M1", "A1"], r"$f\left(\sqrt{-\tfrac b6}\right)=\dfrac{b^2}{36}+b\left(-\dfrac b6\right)+d=d-\dfrac5{36}b^2$"),
  step("(i)", r"Substitute into the tangent", ["M1", "A1", "A1"], r"$d-\dfrac5{36}b^2=-\dfrac{2\sqrt6}9(-b)^{3/2}\sqrt{-\dfrac b6}+c=-\dfrac29b^2+c$" "\n\n" r"$c=d-\dfrac5{36}b^2+\dfrac8{36}b^2=\dfrac{b^2}{12}+d$"),
 ],
 final=r"(c) $f'(x)=4x^3+2bx$; (g) $b<0$; $b>0$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=25, subtopic="SL 5.9", difficulty="Hard", pdf_page=5, secondary=["AHL 5.17", "AHL 4.14", "AHL 3.9"],
 statement=r"**This question asks you to investigate the motion of a particle moving back and forth in a horizontal line between two end points.**" "\n\n"
 r"A particle moves back and forth in a horizontal line between two end points. A fixed origin O is the midpoint between these end points. The particle's displacement, $x$ metres, from O at time $t$ seconds is given by $x=4\sin\left(2t+\dfrac\pi3\right)$, for $0\le t\le\pi$." "\n\n"
 r"Now consider the general case of a particle moving back and forth in a horizontal line between two end points. The particle's acceleration is always directed towards a fixed origin O at the midpoint of these end points. The particle's acceleration, $a$, at a displacement, $s$, from O satisfies the differential equation $a=-n^2s$, where $n>0$. The particle's displacement, $s$, from O at time $t$ is given by $s=A\sin(nt+b)$, where $t\ge0$, $A,n>0$ and $-\pi\le b\le\pi$." "\n\n"
 r"The continuous random variable $S$ denotes the particle's displacement, $s$, from O at time $t$. The probability density function $f$ of $S$ is defined by" "\n\n"
 r"$$f(s)=\begin{cases}\dfrac1{\pi\sqrt{A^2-s^2}}, & -A<s<A\\[4pt] 0, & \text{otherwise.}\end{cases}$$" "\n\n"
 r"For $-A<s<A$, the function $f(s)$ can be expressed in the form $\dfrac k{|v(s)|}$, where $k>0$ and $v(s)$ is the particle's velocity at a displacement, $s$, from O.",
 parts=[P("(a)(i)", 1, r"Determine the amplitude of the particle's motion."),
        P("(a)(ii)", 2, r"Determine the particle's initial displacement from O."),
        P("(a)(iii)", 2, r"Determine the value of $t$ when the particle first passes through O."),
        P("(b)", 2, r"By finding expressions for $\dfrac{\mathrm ds}{\mathrm dt}$ and $\dfrac{\mathrm d^2s}{\mathrm dt^2}$, verify that $s=A\sin(nt+b)$ satisfies the differential equation $a=-n^2s$."),
        P("(c)(i)", 1, r"Use the chain rule to show that $a=v\dfrac{\mathrm dv}{\mathrm ds}$, where $v$ is velocity."),
        P("(c)(ii)", 5, r"By solving the differential equation $v\dfrac{\mathrm dv}{\mathrm ds}=-n^2s$, show that $v^2=n^2\left(A^2-s^2\right)$."),
        P("(c)(iii)", 2, r"Hence, or otherwise, find the particle's maximum speed."),
        P("(d)", 4, r"Show that $\mathrm P\left(-\dfrac A2\le S\le\dfrac A2\right)=\dfrac13$."),
        P("(e)", 3, r"Find the value of $k$."),
        P("(f)(i)", 2, r"Determine $\mathrm E(S)$, justifying your answer."),
        P("(f)(ii)", 1, r"Interpret the result found in part (f)(i) in the context of the particle's motion.")],
 steps=[
  step("(a)(i)", r"Amplitude", ["A1"], r"$4$ m"),
  step("(a)(ii)", r"At $t=0$", ["(M1)", "A1"], r"$x=4\sin\dfrac\pi3=2\sqrt3\approx3.46$ m"),
  step("(a)(iii)", r"Solve $x=0$", ["(M1)", "A1"], r"$2t+\dfrac\pi3=\pi\Rightarrow t=\dfrac\pi3\approx1.05$ s"),
  step("(b)", r"Differentiate twice", ["A1", "A1"], r"$\dfrac{\mathrm ds}{\mathrm dt}=nA\cos(nt+b)$, $\dfrac{\mathrm d^2s}{\mathrm dt^2}=-n^2A\sin(nt+b)=-n^2s$"),
  step("(c)(i)", r"Chain rule", ["A1"], r"$a=\dfrac{\mathrm dv}{\mathrm dt}=\dfrac{\mathrm ds}{\mathrm dt}\times\dfrac{\mathrm dv}{\mathrm ds}=v\dfrac{\mathrm dv}{\mathrm ds}$"),
  step("(c)(ii)", r"Separate variables", ["M1", "A1"], r"$\displaystyle\int v\,\mathrm dv=\int-n^2s\,\mathrm ds\Rightarrow\frac12v^2=-\frac12n^2s^2+C$"),
  step("(c)(ii)", r"Use $v=0$ at $s=\pm A$", ["M1", "A1", "A1"], r"At the end points ($s=\pm A$, where $\sin(nt+b)=\pm1$) the velocity $nA\cos(nt+b)=0$, so $C=\dfrac12n^2A^2$ and $v^2=n^2\left(A^2-s^2\right)$."),
  step("(c)(iii)", r"Maximum speed", ["M1", "A1"], r"Greatest when $s=0$: $v^2=n^2A^2$, so the maximum speed is $nA$."),
  step("(d)", r"Integrate the pdf", ["(A1)", "A1"], r"$\displaystyle\int_{-A/2}^{A/2}\frac{1}{\pi\sqrt{A^2-s^2}}\,\mathrm ds=\frac1\pi\left[\arcsin\frac sA\right]_{-A/2}^{A/2}$"),
  step("(d)", r"Substitute limits", ["(M1)", "A1"], r"$=\dfrac1\pi\left(\arcsin\dfrac12-\arcsin\left(-\dfrac12\right)\right)=\dfrac1\pi\left(\dfrac\pi6+\dfrac\pi6\right)=\dfrac13$"),
  step("(e)", r"Compare with $v$", ["(A1)", "(A1)", "A1"], r"$|v(s)|=n\sqrt{A^2-s^2}$, so $\dfrac{1}{\pi\sqrt{A^2-s^2}}=\dfrac{k}{n\sqrt{A^2-s^2}}\Rightarrow k=\dfrac n\pi$"),
  step("(f)(i)", r"Symmetry", ["A1", "R1"], r"$\mathrm E(S)=0$, since $f$ is an even function (symmetric about $s=0$), so $sf(s)$ is odd and its integral over $[-A,A]$ is zero."),
  step("(f)(ii)", r"Interpret", ["R1"], r"O is the centre of the motion: the particle's mean position is O."),
 ],
 final=r"(a) $4$ m; $2\sqrt3\approx3.46$ m; $t=\frac\pi3$; (c) $nA$; (e) $k=\frac n\pi$; (f) $\mathrm E(S)=0$", ms_notes=r"")

PROBLEMS = [Q1, Q2]
