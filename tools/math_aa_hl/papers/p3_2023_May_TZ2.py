from common import *
B = dict(year=2023, session="May", paper="P3", tz="TZ2", section="B", calculator=True)

Q1 = problem(**B, qnum=1, marks=24, subtopic="SL 2.9", difficulty="Hard", pdf_page=3, secondary=["SL 5.8", "SL 5.4", "SL 1.7"],
 statement=r"**This question asks you to examine the number and nature of intersection points of the graph of $y=\log_ax$ where $a\in\mathbb R^+$, $a\ne1$ and the line $y=x$ for particular sets of values of $a$.**" "\n\n"
 r"In this question you may either use the change of logarithm base formula $\log_ax=\dfrac{\ln x}{\ln a}$ or a graphic display calculator \"logarithm to any base\" feature." "\n\n"
 r"The function $f$ is defined by $f(x)=\log_ax$ where $x\in\mathbb R^+$ and $a\in\mathbb R^+$, $a\ne1$." "\n\n"
 r"In parts (b) and (c), consider the case where $a=\mathrm e$. Note that $\ln x\equiv\log_{\mathrm e}x$." "\n\n"
 r"In parts (e) and (f), consider $a\in\mathbb R^+$, $a\ne1$. For $1.4\le a\le1.5$, a value of $a$ exists such that the line $y=x$ is a tangent to the graph of $y=\log_ax$ at a point P.",
 parts=[P("(a)", 4, r"Consider the cases $a=2$ and $a=10$. On the same set of axes, sketch the graphs of $y=\log_2x$, $y=\log_{10}x$ and $y=x$. Clearly label each graph with its equation and state the value of any non-zero $x$-axis intercepts."),
        P("(b)", 5, r"Use calculus to find the minimum value of the expression $x-\ln x$, justifying that this value is a minimum."),
        P("(c)", 1, r"Hence deduce that $x>\ln x$."),
        P("(d)", 4, r"There exist values of $a$ for which the graph of $y=\log_ax$ and the line $y=x$ do have intersection points. The number of intersection points is $p$ for $0<a<1$, $q$ for $1<a<1.4$ and $r$ for $1.5<a<2$. By investigating the graph of $y=\log_ax$ for different values of $a$, write down the values of $p$, $q$ and $r$."),
        P("(e)", 8, r"Find the exact coordinates of P and the exact value of $a$."),
        P("(f)(i)", 1, r"Write down the exact set of values for $a$ such that the graphs of $y=\log_ax$ and $y=x$ have two intersection points."),
        P("(f)(ii)", 1, r"Write down the exact set of values for $a$ such that the graphs have no intersection points.")],
 steps=[
  step("(a)", r"Sketch", ["A1", "A1", "A1", "A1"], r"Both log graphs pass through $(1,0)$, are defined only for $x>0$, have the $y$-axis as an asymptote and are concave down. For $x>1$, $\log_2x$ lies above $\log_{10}x$; for $0<x<1$, $\log_2x$ lies below $\log_{10}x$. The line $y=x$ passes through the origin and lies above both curves."),
  step("(b)", r"Stationary point", ["A1", "(M1)", "A1"], r"$\dfrac{\mathrm d}{\mathrm dx}(x-\ln x)=1-\dfrac1x=0\Rightarrow x=1$, where $x-\ln x=1$."),
  step("(b)", r"Justify the minimum", ["A1", "R1"], r"$\dfrac{\mathrm d^2}{\mathrm dx^2}(x-\ln x)=\dfrac1{x^2}>0$ at $x=1$, so the minimum value of $x-\ln x$ is $1$."),
  step("(c)", r"Deduce", ["R1"], r"$x-\ln x\ge1>0$ for all $x\in\mathbb R^+$, so $x>\ln x$."),
  step("(d)", r"Investigate graphs", ["A1", "A2", "A1"], r"$p=1$ (a decreasing log graph crosses $y=x$ once), $q=2$, $r=0$.", gdc=r"Graph $y=\ln x/\ln a$ and $y=x$ with a slider for $a$."),
  step("(e)", r"Gradient condition", ["(A1)", "(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac1{x\ln a}=1\Rightarrow x=\dfrac1{\ln a}$"),
  step("(e)", r"Point on both graphs", ["(M1)", "A1", "A1"], r"At $x=\dfrac1{\ln a}$ also $\log_ax=x$: $\dfrac{\ln x}{\ln a}=\dfrac1{\ln a}\Rightarrow\ln x=1\Rightarrow x=\mathrm e$. So P is $(\mathrm e,\mathrm e)$."),
  step("(e)", r"Value of $a$", ["(M1)", "A1"], r"$\dfrac1{\ln a}=\mathrm e\Rightarrow\ln a=\dfrac1{\mathrm e}\Rightarrow a=\mathrm e^{1/\mathrm e}$"),
  step("(f)(i)", r"Two intersections", ["A1"], r"$1<a<\mathrm e^{1/\mathrm e}$"),
  step("(f)(ii)", r"No intersections", ["A1"], r"$a>\mathrm e^{1/\mathrm e}$"),
 ],
 final=r"(b) minimum $1$ at $x=1$; (d) $p=1$, $q=2$, $r=0$; (e) P$(\mathrm e,\mathrm e)$, $a=\mathrm e^{1/\mathrm e}$; (f) $1<a<\mathrm e^{1/\mathrm e}$; $a>\mathrm e^{1/\mathrm e}$", ms_notes=r"In (f)(i), $a<\mathrm e^{1/\mathrm e}$ without the lower bound $1$ earns A0.")

Q2 = problem(**B, qnum=2, marks=31, subtopic="SL 1.2", difficulty="Hard", pdf_page=5, secondary=["AHL 2.12", "SL 2.7", "SL 2.1"],
 statement=r"**This question asks you to examine linear and quadratic functions constructed in systematic ways using arithmetic sequences.**" "\n\n"
 r"Consider the function $L(x)=mx+c$ for $x\in\mathbb R$ where $m,c\in\mathbb R$ and $m,c\ne0$. Let $r\in\mathbb R$ be the root of $L(x)=0$. If $m$, $r$ and $c$, in that order, are in arithmetic sequence then $L(x)$ is said to be an AS-linear function." "\n\n"
 r"There are only three integer sets of values of $m$, $r$ and $c$ that form an AS-linear function. One of these is $L(x)=-x-1$." "\n\n"
 r"Consider the function $Q(x)=ax^2+bx+c$ for $x\in\mathbb R$ where $a\in\mathbb R$, $a\ne0$ and $b,c\in\mathbb R$. Let $r_1,r_2\in\mathbb R$ be the roots of $Q(x)=0$. If $a$, $r_1$, $b$, $r_2$ and $c$, in that order, are in arithmetic sequence, then $Q(x)$ is said to be an AS-quadratic function.",
 parts=[P("(a)", 2, r"Show that $L(x)=2x-1$ is an AS-linear function."),
        P("(b)(i)", 1, r"Consider $L(x)=mx+c$. Show that $r=-\dfrac cm$."),
        P("(b)(ii)", 4, r"Given that $L(x)$ is an AS-linear function, show that $L(x)=mx-\dfrac{m^2}{m+2}$."),
        P("(b)(iii)", 1, r"State any further restrictions on the value of $m$."),
        P("(c)", 3, r"Use part (b) to determine the other two AS-linear functions with integer values of $m$, $r$ and $c$."),
        P("(d)(i)", 1, r"Write down an expression for the sum of roots, $r_1+r_2$, in terms of $a$ and $b$."),
        P("(d)(ii)", 1, r"Write down an expression for the product of roots, $r_1r_2$, in terms of $a$ and $c$."),
        P("(e)(i)", 1, r"Given that $Q(x)$ is an AS-quadratic function, write down an expression for $r_2-r_1$ in terms of $a$ and $b$."),
        P("(e)(ii)", 2, r"Use your answers to parts (d)(i) and (e)(i) to show that $r_1=\dfrac{a^2-ab-b}{2a}$."),
        P("(e)(iii)", 3, r"Use the result from part (e)(ii) to show that $b=0$ or $a=-\dfrac12$."),
        P("(f)", 5, r"Consider the case where $b=0$. Determine the two AS-quadratic functions that satisfy this condition."),
        P("(g)(i)", 2, r"Now consider the case where $a=-\dfrac12$. Find an expression for $r_1$ in terms of $b$."),
        P("(g)(ii)", 5, r"Hence or otherwise, determine the exact values of $b$ and $c$ such that AS-quadratic functions are formed. Give your answers in the form $\dfrac{-p\pm q\sqrt s}{2}$ where $p,q,s\in\mathbb Z^+$.")],
 steps=[
  step("(a)", r"Check the sequence", ["(A1)", "A1"], r"$m=2$, $c=-1$, $r=\dfrac12$. The sequence $2,\dfrac12,-1$ has common difference $-\dfrac32$, so $L(x)=2x-1$ is AS-linear."),
  step("(b)(i)", r"Root", ["A1"], r"$L(r)=0\Rightarrow mr+c=0\Rightarrow r=-\dfrac cm$"),
  step("(b)(ii)", r"Equal differences", ["(M1)", "A1"], r"$r-m=c-r\Rightarrow-\dfrac cm-m=c+\dfrac cm$"),
  step("(b)(ii)", r"Solve for $c$", ["(M1)", "A1"], r"Multiply by $m$: $-c-m^2=cm+c\Rightarrow m^2+cm+2c=0\Rightarrow c(m+2)=-m^2\Rightarrow c=-\dfrac{m^2}{m+2}$, so $L(x)=mx-\dfrac{m^2}{m+2}$."),
  step("(b)(iii)", r"Restriction", ["A1"], r"$m\ne-2$ (and $m\ne0$)."),
  step("(c)", r"Integer values", ["(M1)", "(A1)", "A1"], r"$c=-\dfrac{m^2}{m+2}$ is an integer when $m+2$ divides $4$; besides $m=-1$, this gives $m=-4$ ($c=8$, $r=2$: $-4,2,8$) and $m=-3$ ($c=9$, $r=3$: $-3,3,9$)." "\n\n" r"$L(x)=-4x+8$ and $L(x)=-3x+9$"),
  step("(d)(i)", r"Sum of roots", ["A1"], r"$r_1+r_2=-\dfrac ba$"),
  step("(d)(ii)", r"Product of roots", ["A1"], r"$r_1r_2=\dfrac ca$"),
  step("(e)(i)", r"Two common differences", ["A1"], r"$r_2-r_1=b-a$ (both equal twice the common difference)."),
  step("(e)(ii)", r"Eliminate $r_2$", ["M1", "A1"], r"Subtract: $2r_1=-\dfrac ba-(b-a)=\dfrac{a^2-ab-b}{a}\Rightarrow r_1=\dfrac{a^2-ab-b}{2a}$"),
  step("(e)(iii)", r"Use $r_1$ as the mean of $a$ and $b$", ["(A1)", "M1", "A1"], r"$r_1=\dfrac{a+b}2$, so $\dfrac{a+b}2=\dfrac{a^2-ab-b}{2a}\Rightarrow a^2+ab=a^2-ab-b\Rightarrow2ab+b=0\Rightarrow b(2a+1)=0$." "\n\n" r"So $b=0$ or $a=-\dfrac12$."),
  step("(f)", r"Terms when $b=0$", ["(A1)", "(A1)"], r"The common difference is $-\dfrac a2$: $r_1=\dfrac a2$, $r_2=-\dfrac a2$, $c=-a$."),
  step("(f)", r"Find $a$", ["(M1)", "(A1)", "A1"], r"$r_1r_2=\dfrac ca\Rightarrow-\dfrac{a^2}4=-1\Rightarrow a=\pm2$." "\n\n" r"$Q(x)=2x^2-2$ and $Q(x)=-2x^2+2$"),
  step("(g)(i)", r"Mean of $a$ and $b$", ["(M1)", "A1"], r"$r_1=\dfrac{a+b}2=\dfrac{b-\frac12}{2}=\dfrac{2b-1}4$"),
  step("(g)(ii)", r"Express $c$ in terms of $b$", ["(M1)", "A1"], r"The common difference is $d=\dfrac{2b+1}4$, so $c=b+2d=\dfrac{4b+1}2$, and $r_2=\dfrac{6b+1}4$. Substitute $r_1$ into $Q(x)=0$:" "\n\n" r"$-\dfrac12\left(\dfrac{2b-1}4\right)^2+b\left(\dfrac{2b-1}4\right)+\dfrac{4b+1}2=0\Rightarrow4b^2+20b+5=0$"),
  step("(g)(ii)", r"Solve", ["(M1)", "A1", "A1"], r"$b=\dfrac{-20\pm\sqrt{400-80}}{8}=\dfrac{-5\pm2\sqrt5}{2}$, and $c=\dfrac{4b+1}2=\dfrac{-9\pm4\sqrt5}{2}$ (matching signs)."),
 ],
 final=r"(c) $-4x+8$, $-3x+9$; (f) $2x^2-2$, $-2x^2+2$; (g) $r_1=\frac{2b-1}4$; $b=\frac{-5\pm2\sqrt5}2$, $c=\frac{-9\pm4\sqrt5}2$", ms_notes=r"In (b)(ii), working backwards from the given answer is not accepted.")

PROBLEMS = [Q1, Q2]
