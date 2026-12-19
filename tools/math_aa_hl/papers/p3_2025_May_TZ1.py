from common import *
B = dict(year=2025, session="May", paper="P3", tz="TZ1", section="B", calculator=True)

Q1 = problem(**B, qnum=1, marks=23, subtopic="SL 4.7", difficulty="Hard", pdf_page=3, secondary=["SL 4.5", "SL 4.6", "SL 5.3"],
 statement=r"**This question asks you to use polynomial functions to model some situations in probability.**" "\n\n"
 r"Two unbiased tetrahedral (four-sided) dice with faces labelled $1$, $2$, $3$ and $4$ are thrown and the scores recorded. The random variable $M$ denotes the maximum of these two scores. The probability distribution of $M$ is:" "\n\n"
 r"| $m$ | $1$ | $2$ | $3$ | $4$ |" "\n" r"|---|---|---|---|---|" "\n" r"| $\mathrm P(M=m)$ | $\frac1{16}$ | $\frac3{16}$ | $\frac5{16}$ | $\frac7{16}$ |" "\n\n"
 r"An alternative way to represent the probability distribution of $M$ is to use a polynomial function, $G$, where $G(t)=\displaystyle\sum_{m=1}^4\mathrm P(M=m)t^m$. Hence, for the distribution of $M$, $G(t)=\dfrac1{16}t+\dfrac3{16}t^2+\dfrac5{16}t^3+\dfrac7{16}t^4$." "\n\n"
 r"A bag contains two red balls and three yellow balls. Two balls are selected at random without replacement from the bag. The random variable $X$ denotes the total number of red balls selected. Its distribution can be represented by $G_X(t)=\displaystyle\sum_{x=0}^2\mathrm P(X=x)t^x$." "\n\n"
 r"An unbiased coin and a biased coin are tossed. The probability of obtaining a tail on the biased coin is $p$. The random variable $Y$ denotes the total number of tails obtained from tossing both coins. Its distribution can be represented by $G_Y(t)=\displaystyle\sum_{y=0}^2\mathrm P(Y=y)t^y$." "\n\n"
 r"The random variable $Z$ denotes the sum of $X$ and $Y$. The distribution of $Z$ can be represented by $G_Z(t)=G_X(t)G_Y(t)$.",
 parts=[P("(a)", 2, r"Find $\mathrm E(M)$."),
        P("(b)", 1, r"Find $G(1)$."),
        P("(c)(i)", 2, r"Find $G'(t)$."),
        P("(c)(ii)", 3, r"Hence, show that $G'(1)=\mathrm E(M)$."),
        P("(d)", 5, r"Show that $G_X(t)=\dfrac3{10}+\dfrac35t+\dfrac1{10}t^2$, making it clear how the coefficients of $G_X(t)$ have been determined."),
        P("(e)(i)", 2, r"Given that the coefficient of $t^2$ in $G_Y(t)$ is $\dfrac13$, find the value of $p$."),
        P("(e)(ii)", 4, r"Find an expression for $G_Y(t)$."),
        P("(f)", 4, r"For the random variable $Z$, it can be shown that $G_Z'(1)=\mathrm E(Z)$. Use this result to find $\mathrm E(Z)$.")],
 steps=[
  step("(a)", r"Expectation", ["(M1)", "A1"], r"$\mathrm E(M)=1\cdot\dfrac1{16}+2\cdot\dfrac3{16}+3\cdot\dfrac5{16}+4\cdot\dfrac7{16}=\dfrac{50}{16}=\dfrac{25}8=3.125$"),
  step("(b)", r"Sum of probabilities", ["A1"], r"$G(1)=\dfrac{1+3+5+7}{16}=1$"),
  step("(c)(i)", r"Differentiate", ["A2"], r"$G'(t)=\dfrac1{16}+\dfrac38t+\dfrac{15}{16}t^2+\dfrac74t^3$"),
  step("(c)(ii)", r"Substitute $t=1$", ["(M1)", "A1", "A1"], r"$G'(1)=\dfrac1{16}+\dfrac6{16}+\dfrac{15}{16}+\dfrac{28}{16}=\dfrac{50}{16}=\dfrac{25}8=\mathrm E(M)$"),
  step("(d)", r"Probabilities without replacement", ["(M1)", "A1", "A1", "A1", "A1"], r"$\mathrm P(X=0)=\dfrac35\times\dfrac24=\dfrac3{10}$" "\n\n" r"$\mathrm P(X=1)=\dfrac25\times\dfrac34+\dfrac35\times\dfrac24=\dfrac{12}{20}=\dfrac35$" "\n\n" r"$\mathrm P(X=2)=\dfrac25\times\dfrac14=\dfrac1{10}$" "\n\n" r"So $G_X(t)=\dfrac3{10}+\dfrac35t+\dfrac1{10}t^2$."),
  step("(e)(i)", r"Two tails", ["(M1)", "A1"], r"$\mathrm P(Y=2)=\dfrac12p=\dfrac13\Rightarrow p=\dfrac23$"),
  step("(e)(ii)", r"Remaining coefficients", ["(M1)", "A1", "A1", "A1"], r"$\mathrm P(Y=0)=\dfrac12\times\dfrac13=\dfrac16$, $\mathrm P(Y=1)=\dfrac12\times\dfrac13+\dfrac12\times\dfrac23=\dfrac12$" "\n\n" r"$G_Y(t)=\dfrac16+\dfrac12t+\dfrac13t^2$"),
  step("(f)", r"Differentiate the product", ["M1", "(M1)", "A2"], r"$G_Z'(t)=G_X'(t)G_Y(t)+G_X(t)G_Y'(t)$, and $G_X(1)=G_Y(1)=1$, so $G_Z'(1)=G_X'(1)+G_Y'(1)$." "\n\n" r"$G_X'(1)=\dfrac35+\dfrac15=\dfrac45$, $G_Y'(1)=\dfrac12+\dfrac23=\dfrac76$, so $\mathrm E(Z)=\dfrac45+\dfrac76=\dfrac{59}{30}\approx1.97$"),
 ],
 final=r"(a) $3.125$; (b) $1$; (e) $p=\frac23$, $G_Y(t)=\frac16+\frac12t+\frac13t^2$; (f) $\mathrm E(Z)=\frac{59}{30}\approx1.97$", ms_notes=r"In (d), stating the three probabilities without any working is not sufficient.")

Q2 = problem(**B, qnum=2, marks=32, subtopic="SL 5.7", difficulty="Hard", pdf_page=5, secondary=["SL 5.8", "SL 5.6", "AHL 5.14"],
 statement=r"**Informally, the curvature of a curve can be thought of as the amount by which the curve deviates from being a straight line. In this question, you will investigate the curvature of a variety of functions.**" "\n\n"
 r"Consider any function $f$ that can be differentiated twice. The curvature, $k$, of any function $f$ is defined by" "\n\n"
 r"$$k(x)=\frac{|f''(x)|}{\left(1+(f'(x))^2\right)^{\frac32}}.$$" "\n\n"
 r"Consider the family of linear functions $g(x)=mx+c$, where $x\in\mathbb R$ and $m,c\in\mathbb R$." "\n\n"
 r"Consider the family of quadratic functions $h(x)=ax^2+bx+c$ for $x\in\mathbb R$, where $a\in\mathbb R$, $a\ne0$ and $b,c\in\mathbb R$. For this family it is given that" "\n\n"
 r"$$k(x)=\frac{2|a|}{\left(1+(2ax+b)^2\right)^{\frac32}}\quad\text{and}\quad k'(x)=-\frac{12a|a|(2ax+b)}{\left(1+(2ax+b)^2\right)^{\frac52}}.$$" "\n\n"
 r"The maximum value of $k(x)$ is denoted by $k_{\max}$." "\n\n"
 r"Consider the function $v(x)=\ln x$, where $x\in\mathbb R$, $x>0$. For $v$, it is given that $k(x)=\dfrac{x}{\left(1+x^2\right)^{\frac32}}$ and $k'(x)=\dfrac{1-2x^2}{\left(1+x^2\right)^{\frac52}}$." "\n\n"
 r"Consider the function $w(x)=\mathrm e^x$, where $x\in\mathbb R$. For $w$, it is given that $k(x)=\dfrac{\mathrm e^x}{\left(1+\mathrm e^{2x}\right)^{\frac32}}$ and $k'(x)=\dfrac{\mathrm e^x\left(1-2\mathrm e^{2x}\right)}{\left(1+\mathrm e^{2x}\right)^{\frac52}}$." "\n\n"
 r"Consider a family of curves $y=\sqrt{r^2-x^2}$, where $-r<x<r$, $y>0$ and $r$ is a positive constant.",
 parts=[P("(a)", 2, r"Show that $k(x)=0$ for the family of linear functions."),
        P("(b)(i)", 1, r"For the quadratic family, by solving $k'(x)=0$, find the value of $x$ where $k_{\max}$ occurs. You are not required to justify that this value of $x$ leads to a maximum."),
        P("(b)(ii)", 2, r"Determine an expression for $k_{\max}$, in terms of $a$ only."),
        P("(b)(iii)", 2, r"State the value of $\displaystyle\lim_{x\to\infty}k(x)$ and explain briefly the significance of this result."),
        P("(b)(iv)", 2, r"Consider the quadratic functions $p(x)=-2x^2+2x-10$ and $q(x)=2x^2+5x+25$, $x\in\mathbb R$. State which one of the following statements is true and justify your answer. A. $k_{\max}$ of $p>k_{\max}$ of $q$; B. $k_{\max}$ of $p<k_{\max}$ of $q$; C. $k_{\max}$ of $p=k_{\max}$ of $q$."),
        P("(c)(i)", 2, r"For $v(x)=\ln x$, determine the exact value of $x$ where $k_{\max}$ occurs. You are not required to justify that this value of $x$ leads to a maximum."),
        P("(c)(ii)", 4, r"Show that $k_{\max}=\dfrac{2\sqrt3}9$."),
        P("(d)(i)", 5, r"For $w(x)=\mathrm e^x$, show that $k_{\max}=\dfrac{2\sqrt3}9$."),
        P("(d)(ii)", 1, r"Suggest a reason why $v$ and $w$ have the same $k_{\max}$."),
        P("(e)(i)", 6, r"For $y=\sqrt{r^2-x^2}$, show that $\dfrac{\mathrm d^2y}{\mathrm dx^2}=-\dfrac{r^2}{y^3}$."),
        P("(e)(ii)", 5, r"Hence, show that the curvature, $k$, is constant for this family of curves.")],
 steps=[
  step("(a)", r"Linear derivatives", ["A1", "A1"], r"$g'(x)=m$ and $g''(x)=0$, so $k(x)=\dfrac0{\left(1+m^2\right)^{3/2}}=0$ (the denominator is never zero)."),
  step("(b)(i)", r"Solve $k'(x)=0$", ["A1"], r"$2ax+b=0\Rightarrow x=-\dfrac b{2a}$"),
  step("(b)(ii)", r"Substitute", ["(M1)", "A1"], r"$k_{\max}=\dfrac{2|a|}{\left(1+0\right)^{3/2}}=2|a|$"),
  step("(b)(iii)", r"Limit", ["A1", "R1"], r"$\displaystyle\lim_{x\to\infty}k(x)=0$: for large $x$ a quadratic graph is close to being a straight line."),
  step("(b)(iv)", r"Compare", ["A1", "R1"], r"C: $k_{\max}$ of $p=2|-2|=4$ and $k_{\max}$ of $q=2|2|=4$."),
  step("(c)(i)", r"Solve $k'(x)=0$", ["(M1)", "A1"], r"$1-2x^2=0\Rightarrow x^2=\dfrac12\Rightarrow x=\dfrac1{\sqrt2}$ (since $x>0$)."),
  step("(c)(ii)", r"Substitute", ["(M1)", "(A1)", "A1", "A1"], r"$k\left(\dfrac1{\sqrt2}\right)=\dfrac{1/\sqrt2}{\left(\frac32\right)^{3/2}}=\dfrac1{\sqrt2}\cdot\dfrac{2\sqrt2}{3\sqrt3}=\dfrac2{3\sqrt3}=\dfrac{2\sqrt3}9$"),
  step("(d)(i)", r"Solve and substitute", ["(M1)", "A1", "(M1)", "A1", "A1"], r"$1-2\mathrm e^{2x}=0\Rightarrow\mathrm e^{2x}=\dfrac12$, $\mathrm e^x=\dfrac1{\sqrt2}$ (that is, $x=-\tfrac12\ln2$)." "\n\n" r"$k_{\max}=\dfrac{1/\sqrt2}{\left(1+\frac12\right)^{3/2}}=\dfrac2{3\sqrt3}=\dfrac{2\sqrt3}9$"),
  step("(d)(ii)", r"Reason", ["R1"], r"$v$ and $w$ are inverse functions, so their graphs are reflections of each other in $y=x$ and have the same shape."),
  step("(e)(i)", r"First derivative", ["(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac12\left(r^2-x^2\right)^{-1/2}(-2x)=-\dfrac xy$"),
  step("(e)(i)", r"Second derivative", ["(M1)", "A1", "A1", "A1"], r"$\dfrac{\mathrm d^2y}{\mathrm dx^2}=-\dfrac{y-x\frac{\mathrm dy}{\mathrm dx}}{y^2}=-\dfrac{y+\frac{x^2}y}{y^2}=-\dfrac{y^2+x^2}{y^3}=-\dfrac{r^2}{y^3}$, since $x^2+y^2=r^2$."),
  step("(e)(ii)", r"Substitute into $k$", ["(M1)", "A1", "A1", "A1", "A1"], r"$k=\dfrac{r^2/y^3}{\left(1+\frac{x^2}{y^2}\right)^{3/2}}=\dfrac{r^2/y^3}{\left(\frac{y^2+x^2}{y^2}\right)^{3/2}}=\dfrac{r^2/y^3}{r^3/y^3}=\dfrac1r$, which is constant for each curve."),
 ],
 final=r"(b) $x=-\frac b{2a}$, $k_{\max}=2|a|$; limit $0$; C; (c) $x=\frac1{\sqrt2}$; (e) $k=\frac1r$", ms_notes=r"In (c)(i), $x=0.707$ without the exact value earns A0.")

PROBLEMS = [Q1, Q2]
