from common import *
B = dict(year=2024, session="May", paper="P3", tz="TZ2", section="B", calculator=True)

Q1 = problem(**B, qnum=1, marks=24, subtopic="SL 5.6", difficulty="Hard", pdf_page=3, secondary=["SL 5.10", "AHL 5.17", "SL 2.9"],
 statement=r"If two functions $f(x)$ and $g(x)$ are differentiable, then their product is differentiable and the two functions satisfy the product rule: $(f(x)g(x))'=f(x)g'(x)+g(x)f'(x)$." "\n\n"
 r"In this question, you will meet examples of pairs of differentiable functions, $f(x)$ and $g(x)$, that also satisfy $(f(x)g(x))'=f'(x)g'(x)$." "\n\n"
 r"In part (a), consider $f(x)=\dfrac1{(2-x)^2}$, where $x\in\mathbb R$, $x\ne2$, and $g(x)=x^2$, where $x\in\mathbb R$." "\n\n"
 r"In parts (b) and (c), consider two non-constant functions, $f(x)$ and $g(x)$, where $f(x)>0$ and $g(x)\ne g'(x)$." "\n\n"
 r"The result from part (c) can be used to find pairs of functions $f(x)$ and $g(x)$ which satisfy both $(f(x)g(x))'=f(x)g'(x)+g(x)f'(x)$ and $(f(x)g(x))'=f'(x)g'(x)$. In parts (d) and (e), use the result in part (c) with $A=1$.",
 parts=[P("(a)(i)", 2, r"Find an expression for $f'(x)$."),
        P("(a)(ii)", 2, r"Show that $f'(x)g'(x)=\dfrac{4x}{(2-x)^3}$."),
        P("(a)(iii)", 4, r"Show that $f(x)g'(x)+g(x)f'(x)=\dfrac{4x}{(2-x)^3}$."),
        P("(b)", 2, r"By rearranging the equation $f(x)g'(x)+g(x)f'(x)=f'(x)g'(x)$, show that $\dfrac{f'(x)}{f(x)}=\dfrac{g'(x)}{g'(x)-g(x)}$."),
        P("(c)", 2, r"Hence, by integrating both sides of $\dfrac{f'(x)}{f(x)}=\dfrac{g'(x)}{g'(x)-g(x)}$, show that $f(x)=A\mathrm e^{\int\frac{g'(x)}{g'(x)-g(x)}\mathrm dx}$, where $A$ is an arbitrary positive constant."),
        P("(d)", 5, r"Consider $g(x)=x\mathrm e^x$. Find $f(x)$ such that $f(x)$ and $g(x)$ satisfy the above two equations."),
        P("(e)", 7, r"Consider $g(x)=\sin x+\cos x$. Find $f(x)$ such that $f(x)$ and $g(x)$ satisfy the above two equations over the domain $0<x<\pi$. Give your answer in the form $f(x)=\mathrm e^{\frac x2}h(x)$, where $h(x)$ is a function to be determined.")],
 steps=[
  step("(a)(i)", r"Chain rule", ["(M1)", "A1"], r"$f(x)=(2-x)^{-2}\Rightarrow f'(x)=(-2)(2-x)^{-3}(-1)=\dfrac2{(2-x)^3}$"),
  step("(a)(ii)", r"Product of derivatives", ["A1", "A1"], r"$g'(x)=2x$, so $f'(x)g'(x)=\dfrac2{(2-x)^3}\cdot2x=\dfrac{4x}{(2-x)^3}$"),
  step("(a)(iii)", r"Product rule expression", ["M1", "A1", "M1", "A1"], r"$f(x)g'(x)+g(x)f'(x)=\dfrac{2x}{(2-x)^2}+\dfrac{2x^2}{(2-x)^3}=\dfrac{2x(2-x)+2x^2}{(2-x)^3}=\dfrac{4x-2x^2+2x^2}{(2-x)^3}=\dfrac{4x}{(2-x)^3}$"),
  step("(b)", r"Rearrange", ["A1", "A1"], r"$f'(x)g'(x)-g(x)f'(x)=f(x)g'(x)\Rightarrow f'(x)\left(g'(x)-g(x)\right)=f(x)g'(x)\Rightarrow\dfrac{f'(x)}{f(x)}=\dfrac{g'(x)}{g'(x)-g(x)}$"),
  step("(c)", r"Integrate", ["A1", "A1"], r"$\ln f(x)=\displaystyle\int\frac{g'(x)}{g'(x)-g(x)}\,\mathrm dx+C$ (no modulus needed since $f(x)>0$), so $f(x)=\mathrm e^C\mathrm e^{\int\frac{g'(x)}{g'(x)-g(x)}\mathrm dx}=A\mathrm e^{\int\frac{g'(x)}{g'(x)-g(x)}\mathrm dx}$ with $A=\mathrm e^C>0$."),
  step("(d)", r"Simplify the integrand", ["A1", "M1", "A1"], r"$g'(x)=x\mathrm e^x+\mathrm e^x$, so $\dfrac{g'(x)}{g'(x)-g(x)}=\dfrac{\mathrm e^x(x+1)}{\mathrm e^x}=x+1$"),
  step("(d)", r"Integrate", ["M1", "A1"], r"$\displaystyle\int(x+1)\,\mathrm dx=\frac{x^2}2+x$, so $f(x)=\mathrm e^{\frac12x^2+x}$."),
  step("(e)", r"Simplify the integrand", ["A1", "M1", "A1"], r"$g'(x)=\cos x-\sin x$, so $\dfrac{g'(x)}{g'(x)-g(x)}=\dfrac{\cos x-\sin x}{-2\sin x}=\dfrac12-\dfrac12\cot x$ (as $\sin x\ne0$)."),
  step("(e)", r"Integrate", ["M1", "A1"], r"$\displaystyle\int\left(\frac12-\frac12\cot x\right)\mathrm dx=\frac x2-\frac12\ln(\sin x)$, using $\sin x>0$ for $0<x<\pi$."),
  step("(e)", r"Exponentiate", ["M1", "A1"], r"$f(x)=\mathrm e^{\frac x2}\mathrm e^{-\frac12\ln(\sin x)}=\mathrm e^{\frac x2}(\sin x)^{-\frac12}=\dfrac{\mathrm e^{\frac x2}}{\sqrt{\sin x}}$, so $h(x)=\dfrac1{\sqrt{\sin x}}$."),
 ],
 final=r"(a) $f'(x)=\frac2{(2-x)^3}$; (d) $f(x)=\mathrm e^{\frac12x^2+x}$; (e) $f(x)=\mathrm e^{\frac x2}\cdot\frac1{\sqrt{\sin x}}$", ms_notes=r"In (c), the second A1 requires the constant of integration to be handled correctly.")

Q2 = problem(**B, qnum=2, marks=31, subtopic="SL 4.5", difficulty="Hard", pdf_page=5, secondary=["SL 2.7", "AHL 1.10", "SL 4.9"],
 statement=r"**This question asks you to find the probability of graphs of randomly generated quadratic functions having a specified number of $x$-intercepts.**" "\n\n"
 r"In parts (a) – (f), consider quadratic functions, $f(x)=ax^2+bx+c$, whose coefficients, $a$, $b$ and $c$, are randomly generated in turn by rolling an unbiased six-sided die three times and reading off the value shown on the uppermost face of the die. For example, rolling a $2$, $3$ and $5$ in turn generates the quadratic function $f(x)=2x^2+3x+5$." "\n\n"
 r"In parts (d) – (f), consider randomly generated quadratic functions whose graphs have two distinct $x$-intercepts. Let $p$ be the probability of the graph of such a randomly generated quadratic function having two distinct $x$-intercepts." "\n\n"
 r"In parts (g) and (h), consider a randomly generated quadratic function, $f(x)=x^2+2Zx+1$, where the continuous random variable $Z\sim\mathrm N(0,1)$. The continuous random variables $X_1$ and $X_2$ represent the $x$-intercepts of the graph of $f$, where $X_1=-Z-\sqrt{Z^2-1}$ and $X_2=-Z+\sqrt{Z^2-1}$.",
 parts=[P("(a)", 1, r"Explain why there are $216$ possible quadratic functions that can be generated using this method."),
        P("(b)", 2, r"The set of coefficients $a=1$, $b=4$ and $c=4$ is randomly generated to form $f(x)=x^2+4x+4$. Verify that this graph of $f$ has only one $x$-intercept."),
        P("(c)", 6, r"By considering the discriminant, or otherwise, show that the probability of the graph of such a randomly generated quadratic function having only one $x$-intercept is $\dfrac5{216}$."),
        P("(d)", 3, r"For graphs with two distinct $x$-intercepts, by considering the discriminant, determine the set of possible values of $ac$."),
        P("(e)(i)", 1, r"For the case where $ac=1$, show that there are four quadratic functions whose corresponding graphs have two distinct $x$-intercepts."),
        P("(e)(ii)", 2, r"For the case where $ac=2$, show that there are eight quadratic functions whose corresponding graphs have two distinct $x$-intercepts."),
        P("(f)", 6, r"Using the approach started in part (e), or otherwise, find the value of $p$."),
        P("(g)", 3, r"For $f(x)=x^2+2Zx+1$, find the probability that the graph of $f$ has two $x$-intercepts."),
        P("(h)", 7, r"Given that the graph of $f$ has two $x$-intercepts, $X_1$ and $X_2$, find the probability that both $X_1$ and $X_2$ are greater than $0.5$.")],
 steps=[
  step("(a)", r"Multiplication principle", ["A1"], r"Each of $a$, $b$, $c$ has $6$ possible values: $6\times6\times6=216$."),
  step("(b)", r"Discriminant", ["(M1)", "A1"], r"$\Delta=4^2-4(1)(4)=0$ (equivalently $f(x)=(x+2)^2$), so the graph has only one $x$-intercept."),
  step("(c)", r"Condition $b^2=4ac$", ["(M1)", "(M1)", "(A1)"], r"One intercept requires $b^2=4ac$, so $b$ must be even: $b=2,4,6$ with $ac=1,4,9$."),
  step("(c)", r"Count cases", ["A1", "A1", "A1"], r"$b=2$, $ac=1$: $(1,2,1)$ — $1$ way. $b=4$, $ac=4$: $(1,4,4),(4,4,1),(2,4,2)$ — $3$ ways. $b=6$, $ac=9$: $(3,6,3)$ — $1$ way." "\n\n" r"Probability $=\dfrac{1+3+1}{216}=\dfrac5{216}$"),
  step("(d)", r"Discriminant positive", ["(M1)", "(M1)", "A1"], r"$b^2-4ac>0\Rightarrow ac<\dfrac{b^2}4\le9$, so $ac\le8$. Possible products of two die values: $ac\in\{1,2,3,4,5,6,8\}$."),
  step("(e)(i)", r"$ac=1$", ["A1"], r"$b^2>4\Rightarrow b=3,4,5,6$ with $(a,c)=(1,1)$: four quadratics."),
  step("(e)(ii)", r"$ac=2$", ["A1", "A1"], r"$b^2>8\Rightarrow b=3,4,5,6$, with $(a,c)=(1,2)$ or $(2,1)$: $2\times4=8$ quadratics."),
  step("(f)", r"Remaining cases", ["M1", "A1", "A1", "A1"], r"$ac=3$ ($b=4,5,6$; $(a,c)=(1,3),(3,1)$): $6$. $ac=4$ ($b=5,6$; $3$ pairs): $6$. $ac=5$ ($b=5,6$; $2$ pairs): $4$. $ac=6$ ($b=5,6$; $4$ pairs): $8$. $ac=8$ ($b=6$; $(2,4),(4,2)$): $2$."),
  step("(f)", r"Add", ["M1", "A1"], r"$p=\dfrac{4+8+6+6+4+8+2}{216}=\dfrac{38}{216}=\dfrac{19}{108}\approx0.176$"),
  step("(g)", r"Two intercepts", ["M1", "(A1)", "A1"], r"$\Delta=4Z^2-4>0\Rightarrow|Z|>1$. $\mathrm P(|Z|>1)=1-\mathrm P(-1\le Z\le1)=0.317310\ldots\approx0.317$"),
  step("(h)", r"Condition on $Z$", ["M1", "A1", "A1"], r"Both roots exceed $0.5$ only if their sum $-2Z>1$, so $Z<-1$. The smaller root $X_1=-Z-\sqrt{Z^2-1}>0.5\Rightarrow-Z-0.5>\sqrt{Z^2-1}\Rightarrow Z^2+Z+0.25>Z^2-1\Rightarrow Z>-1.25$. So $-1.25<Z<-1$."),
  step("(h)", r"Conditional probability", ["M1", "A1", "M1", "A1"], r"$\mathrm P(-1.25<Z<-1)=0.053005\ldots$, so the required probability is $\dfrac{0.053005\ldots}{0.317310\ldots}=0.167$."),
 ],
 final=r"(d) $ac\in\{1,2,3,4,5,6,8\}$; (f) $p=\frac{19}{108}\approx0.176$; (g) $0.317$; (h) $0.167$", ms_notes=r"")

PROBLEMS = [Q1, Q2]
