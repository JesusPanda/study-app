from common import *
A = dict(year=2021, session="May", paper="P2", tz="TZ2", section="A", calculator=True)
B = dict(year=2021, session="May", paper="P2", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2021-May-P2-TZ2_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 4.4", difficulty="Easy", pdf_page=3,
 statement=r"At a café, the waiting time between ordering and receiving a cup of coffee depends on the number of customers who have already ordered their coffee and are waiting to receive it." "\n\n" r"Sarah, a regular customer, visited the café on five consecutive days. The table shows the number of customers, $x$, ahead of Sarah who have already ordered and are waiting to receive their coffee, and Sarah's waiting time, $y$ minutes." "\n\n" "| Number of customers ($x$) | $3$ | $9$ | $11$ | $10$ | $5$ |\n|:-:|:-:|:-:|:-:|:-:|:-:|\n| Sarah's waiting time ($y$) | $6$ | $10$ | $12$ | $11$ | $6$ |" "\n\n" r"The relationship between $x$ and $y$ can be modelled by the regression line of $y$ on $x$ with equation $y=ax+b$." "\n\n" r"On another day, Sarah visits the café to order a coffee. Seven customers have already ordered their coffee and are waiting to receive it.",
 parts=[P("(a)", 3, r"(i) Find the value of $a$ and the value of $b$. (ii) Write down the value of Pearson's product-moment correlation coefficient, $r$."),
        P("(b)", 1, r"Interpret, in context, the value of $a$ found in part (a)(i)."),
        P("(c)", 2, r"Use the result from part (a)(i) to estimate Sarah's waiting time to receive her coffee.")],
 steps=[
  step("(a)", r"Regression and correlation", ["A1", "A1", "A1"], r"$a=0.805084\ldots\approx0.805$, $b=2.88135\ldots\approx2.88$ and $r=0.97777\ldots\approx0.978$", gdc=r"Enter the data in two lists and run linear regression $(ax+b)$ with diagnostics on, so that $r$ is shown."),
  step("(b)", r"Interpret the gradient", ["R1"], r"Each additional customer waiting increases Sarah's waiting time by about $0.805$ minutes, on average."),
  step("(c)", r"Substitute $x=7$", ["(M1)", "A1"], r"$y=0.805084\ldots\times7+2.88135\ldots=8.51693\ldots\approx8.52$ minutes"),
 ],
 final=r"(a) $a=0.805,\ b=2.88,\ r=0.978$; (c) $8.52$ minutes", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 1.2", difficulty="Easy", pdf_page=4,
 statement=r"An arithmetic sequence has first term $60$ and common difference $-2.5$. Let $S_n$ denote the sum of the first $n$ terms of the sequence.",
 parts=[P("(a)", 2, r"Given that the $k$th term of the sequence is zero, find the value of $k$."),
        P("(b)", 3, r"Find the maximum value of $S_n$.")],
 steps=[
  step("(a)", r"General term equals zero", ["(M1)", "A1"], r"$60-2.5(k-1)=0$, so $k-1=24$ and $k=25$."),
  step("(b)", r"Sum formula", ["(M1)"], r"$S_n=\dfrac n2\big(2(60)+(n-1)(-2.5)\big)$"),
  step("(b)", r"Maximise", ["(M1)", "A1"], r"The terms are positive up to $u_{24}$ and $u_{25}=0$, so the sum is greatest at $n=24$ (or $25$): $S_{24}=S_{25}=\dfrac{25}{2}(60+0)=750$.", gdc=r"Use a table of values of $S_n$ to locate the maximum."),
 ],
 final=r"(a) $k=25$; (b) $750$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=8, subtopic="SL 4.6", difficulty="Easy", pdf_page=5, secondary=["SL 4.11", "SL 4.5"],
 statement=r"At a school, $70\%$ of the students play a sport and $20\%$ of the students are involved in theatre. $18\%$ of the students do neither activity. A student is selected at random." "\n\n" r"At the school, $48\%$ of the students are girls, and $25\%$ of the girls are involved in theatre. Let $G$ be the event \"the student is a girl\" and let $T$ be the event \"the student is involved in theatre\".",
 parts=[P("(a)", 2, r"Find the probability that the student plays a sport and is involved in theatre."),
        P("(b)", 2, r"Find the probability that the student is involved in theatre, but does not play a sport."),
        P("(c)", 2, r"Find $\mathrm P(G\cap T)$."),
        P("(d)", 2, r"Determine whether the events $G$ and $T$ are independent. Justify your answer.")],
 steps=[
  step("(a)", r"Addition rule", ["(M1)", "A1"], r"$\mathrm P(S\cup T)=1-0.18=0.82$, so $\mathrm P(S\cap T)=0.7+0.2-0.82=0.08$."),
  step("(b)", r"Theatre only", ["(M1)", "A1"], r"$\mathrm P(T\cap S')=0.2-0.08=0.12$"),
  step("(c)", r"Multiplication rule", ["(M1)", "A1"], r"$\mathrm P(G\cap T)=\mathrm P(T\mid G)\,\mathrm P(G)=0.25\times0.48=0.12$"),
  step("(d)", r"Test for independence", ["A1", "R1"], r"$\mathrm P(G)\,\mathrm P(T)=0.48\times0.2=0.096\neq0.12=\mathrm P(G\cap T)$, so $G$ and $T$ are not independent."),
 ],
 final=r"(a) $0.08$; (b) $0.12$; (c) $0.12$; (d) not independent", ms_notes=r"In (d), you could also compare $\mathrm P(T\mid G)=0.25$ with $\mathrm P(T)=0.2$.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 2.5", difficulty="Medium", pdf_page=6, secondary=["SL 2.6"],
 statement=r"The functions $f$ and $g$ are defined for $x\in\mathbb R$ by $f(x)=6x^2-12x+1$ and $g(x)=-x+c$, where $c\in\mathbb R$.",
 parts=[P("(a)", 2, r"Find the range of $f$."),
        P("(b)", 4, r"Given that $(g\circ f)(x)\le0$ for all $x\in\mathbb R$, determine the set of possible values for $c$.")],
 steps=[
  step("(a)", r"Vertex", ["(M1)", "A1"], r"$f(x)=6(x-1)^2-5$, so the minimum value is $-5$ and the range is $f(x)\ge-5$."),
  step("(b)", r"Composite", ["(A1)"], r"$(g\circ f)(x)=-f(x)+c=-\big(6(x-1)^2-5\big)+c$"),
  step("(b)", r"Largest value of the composite", ["(M1)", "(A1)"], r"$-f(x)$ is largest when $f(x)=-5$, so the maximum of $(g\circ f)(x)$ is $5+c$."),
  step("(b)", r"Condition", ["A1"], r"$5+c\le0$, so $c\le-5$."),
 ],
 final=r"(a) $f(x)\ge-5$; (b) $c\le-5$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 2.9", difficulty="Easy", pdf_page=7, secondary=["SL 1.5"],
 statement=r"All living plants contain an isotope of carbon called carbon-14. When a plant dies, the isotope decays so that the amount of carbon-14 present in the remains of the plant decreases. The time since the death of a plant can be found by measuring the amount of carbon-14 still present in the remains." "\n\n" r"The amount, $A$, of carbon-14 present in a plant $t$ years after its death can be modelled by $A=A_0\mathrm e^{-kt}$, where $t\ge0$ and $A_0$, $k$ are positive constants. At the time of death, a plant is defined to have $100$ units of carbon-14." "\n\n" r"The time taken for half the original amount of carbon-14 to decay is known to be $5730$ years.",
 parts=[P("(a)", 1, r"Show that $A_0=100$."),
        P("(b)", 3, r"Show that $k=\dfrac{\ln2}{5730}$."),
        P("(c)", 3, r"Find, correct to the nearest $10$ years, the time taken after the plant's death for $25\%$ of the carbon-14 to decay.")],
 steps=[
  step("(a)", r"Use $t=0$", ["A1"], r"$100=A_0\mathrm e^{0}$, so $A_0=100$."),
  step("(b)", r"Half-life", ["(M1)", "A1", "A1"], r"$50=100\mathrm e^{-5730k}$, so $\mathrm e^{-5730k}=\dfrac12$. Then $-5730k=\ln\dfrac12=-\ln2$, so $k=\dfrac{\ln2}{5730}$."),
  step("(c)", r"$75\%$ remains", ["(A1)", "(M1)", "A1"], r"$75=100\mathrm e^{-\frac{\ln2}{5730}t}$, so $t=\dfrac{5730\ln(4/3)}{\ln2}=2378.16\ldots\approx2380$ years."),
 ],
 final=r"(c) $2380$ years", ms_notes=r"In (c), $25\%$ has decayed, so $75$ units remain, not $25$.")

Q6 = problem(**A, qnum=6, marks=6, subtopic="AHL 4.14", difficulty="Medium", pdf_page=8,
 statement=r"A continuous random variable $X$ has the probability density function $f_n$ given by" "\n\n" r"$$f_n(x)=\begin{cases}(n+1)x^n, & 0\le x\le1\\ 0, & \text{otherwise}\end{cases}$$" "\n\n" r"where $n\in\mathbb R$, $n\ge0$.",
 parts=[P("(a)", 2, r"Show that $\mathrm E(X)=\dfrac{n+1}{n+2}$."),
        P("(b)", 4, r"Show that $\mathrm{Var}(X)=\dfrac{n+1}{(n+2)^2(n+3)}$.")],
 steps=[
  step("(a)", r"Expected value", ["M1", "A1"], r"$\mathrm E(X)=\displaystyle\int_0^1 x(n+1)x^n\,\mathrm dx=(n+1)\left[\frac{x^{n+2}}{n+2}\right]_0^1=\frac{n+1}{n+2}$"),
  step("(b)", r"$\mathrm E(X^2)$", ["M1", "A1"], r"$\mathrm E(X^2)=(n+1)\displaystyle\int_0^1x^{n+2}\mathrm dx=\frac{n+1}{n+3}$, so $\mathrm{Var}(X)=\dfrac{n+1}{n+3}-\left(\dfrac{n+1}{n+2}\right)^2$."),
  step("(b)", r"Common denominator", ["M1", "A1"], r"$=\dfrac{(n+1)(n+2)^2-(n+1)^2(n+3)}{(n+2)^2(n+3)}=\dfrac{(n+1)\big(n^2+4n+4-(n^2+4n+3)\big)}{(n+2)^2(n+3)}=\dfrac{n+1}{(n+2)^2(n+3)}$"),
 ],
 final=r"Shown", ms_notes=r"Factor out $(n+1)$ before you expand. This keeps the algebra short.")

Q7 = problem(**A, qnum=7, marks=5, subtopic="AHL 1.10", difficulty="Medium", pdf_page=9,
 statement=r"Eight runners compete in a race where there are no tied finishes. Andrea and Jack are two of the eight competitors in this race." "\n\n" r"Find the total number of possible ways in which the eight runners can finish if Jack finishes",
 parts=[P("(a)", 2, r"in the position immediately after Andrea;"),
        P("(b)", 3, r"in any position after Andrea.")],
 steps=[
  step("(a)", r"Treat Andrea and Jack as one unit", ["(M1)", "A1"], r"\"Andrea then Jack\" is one block, so we arrange $7$ objects: $7!=5040$ ways."),
  step("(b)", r"Symmetry", ["(M1)", "(A1)", "A1"], r"In exactly half of the $8!$ finishing orders, Andrea finishes ahead of Jack: $\dfrac{8!}{2}=20\,160$ ways."),
 ],
 final=r"(a) $5040$; (b) $20\,160$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=5, subtopic="AHL 1.13", difficulty="Medium", pdf_page=10, secondary=["AHL 1.12", "SL 3.6"],
 statement=r"Consider $z=\cos\theta+\mathrm i\sin\theta$, where $z\in\mathbb C$, $z\neq1$." "\n\n" r"Show that $\mathrm{Re}\left(\dfrac{1+z}{1-z}\right)=0$.",
 parts=[P("", 5, r"Show that $\mathrm{Re}\left(\dfrac{1+z}{1-z}\right)=0$.")],
 steps=[
  step("", r"Multiply by the conjugate of the denominator", ["M1", "A1"], r"$\dfrac{1+z}{1-z}=\dfrac{(1+\cos\theta+\mathrm i\sin\theta)(1-\cos\theta+\mathrm i\sin\theta)}{(1-\cos\theta-\mathrm i\sin\theta)(1-\cos\theta+\mathrm i\sin\theta)}$"),
  step("", r"Real part", ["M1", "A1"], r"$\mathrm{Re}\left(\dfrac{1+z}{1-z}\right)=\dfrac{(1+\cos\theta)(1-\cos\theta)-\sin^2\theta}{(1-\cos\theta)^2+\sin^2\theta}=\dfrac{1-\cos^2\theta-\sin^2\theta}{2-2\cos\theta}$"),
  step("", r"Pythagorean identity", ["(M1)"], r"$\cos^2\theta+\sin^2\theta=1$, so the numerator is $0$. The denominator is non-zero because $z\neq1$. Hence $\mathrm{Re}\left(\dfrac{1+z}{1-z}\right)=0$."),
 ],
 final=r"Shown", ms_notes=r"Alternative method: $\dfrac{1+z}{1-z}$ is purely imaginary because its conjugate is $\dfrac{1+\bar z}{1-\bar z}=\dfrac{z+1}{z-1}$ (using $\bar z=1/z$), which is the negative of the original.")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 5.19", difficulty="Hard", pdf_page=11, secondary=["AHL 1.10", "AHL 5.13"],
 statement=r"This question uses Maclaurin series.",
 parts=[P("(a)", 1, r"Write down the first three terms of the binomial expansion of $(1+t)^{-1}$ in ascending powers of $t$."),
        P("(b)", 4, r"By using the Maclaurin series for $\cos x$ and the result from part (a), show that the Maclaurin series for $\sec x$ up to and including the term in $x^4$ is $1+\dfrac{x^2}{2}+\dfrac{5x^4}{24}$."),
        P("(c)", 3, r"By using the Maclaurin series for $\arctan x$ and the result from part (b), find $\displaystyle\lim_{x\to0}\left(\frac{x\arctan2x}{\sec x-1}\right)$.")],
 steps=[
  step("(a)", r"Binomial series", ["A1"], r"$(1+t)^{-1}=1-t+t^2-\cdots$"),
  step("(b)", r"Write $\sec x$ in the form $(1+t)^{-1}$", ["M1", "(A1)"], r"$\sec x=\dfrac{1}{\cos x}=\left(1+t\right)^{-1}$, where $t=\cos x-1=-\dfrac{x^2}{2}+\dfrac{x^4}{24}-\cdots$"),
  step("(b)", r"Substitute and expand", ["M1", "A1"], r"$\sec x=1-\left(-\dfrac{x^2}{2}+\dfrac{x^4}{24}\right)+\left(-\dfrac{x^2}{2}+\cdots\right)^2+\cdots=1+\dfrac{x^2}{2}-\dfrac{x^4}{24}+\dfrac{x^4}{4}=1+\dfrac{x^2}{2}+\dfrac{5x^4}{24}$"),
  step("(c)", r"Substitute the series", ["A1", "M1"], r"$\arctan2x=2x-\dfrac{(2x)^3}{3}+\cdots$, so $\dfrac{x\arctan2x}{\sec x-1}=\dfrac{2x^2-\frac{8x^4}{3}+\cdots}{\frac{x^2}{2}+\frac{5x^4}{24}+\cdots}=\dfrac{2-\frac{8x^2}{3}+\cdots}{\frac12+\frac{5x^2}{24}+\cdots}$"),
  step("(c)", r"Take the limit", ["A1"], r"As $x\to0$, the expression tends to $\dfrac{2}{1/2}=4$."),
 ],
 final=r"(a) $1-t+t^2$; (c) $4$", ms_notes=r"In (b), the $x^4$ term comes from two sources: $-t$ gives $-\frac{x^4}{24}$ and $t^2$ gives $+\frac{x^4}{4}$.")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 4.12", difficulty="Medium", pdf_page=12, secondary=["SL 4.9", "SL 4.11", "SL 4.8"],
 statement=r"The flight times, $T$ minutes, between two cities can be modelled by a normal distribution with a mean of $75$ minutes and a standard deviation of $\sigma$ minutes." "\n\n" r"On a particular day, there are $64$ flights scheduled between these two cities.",
 parts=[P("(a)", 3, r"Given that $2\%$ of the flight times are longer than $82$ minutes, find the value of $\sigma$."),
        P("(b)", 2, r"Find the probability that a randomly selected flight will have a flight time of more than $80$ minutes."),
        P("(c)", 4, r"Given that a flight between the two cities takes longer than $80$ minutes, find the probability that it takes less than $82$ minutes."),
        P("(d)", 3, r"Find the expected number of flights that will have a flight time of more than $80$ minutes."),
        P("(e)", 3, r"Find the probability that more than $6$ of the flights on this particular day will have a flight time of more than $80$ minutes.")],
 steps=[
  step("(a)", r"Standardise", ["(M1)", "(A1)", "A1"], r"$\mathrm P(T>82)=0.02$, so $z=2.0537\ldots=\dfrac{82-75}{\sigma}$ and $\sigma=3.408401\ldots\approx3.41$.", gdc=r"Use invNorm$(0.98,\,0,\,1)$ to find $z$."),
  step("(b)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(T>80)=0.071193\ldots\approx0.0712$"),
  step("(c)", r"Conditional probability", ["(M1)", "(A1)", "(A1)", "A1"], r"$\mathrm P(T<82\mid T>80)=\dfrac{\mathrm P(80<T<82)}{\mathrm P(T>80)}=\dfrac{0.051193\ldots}{0.071193\ldots}=0.719$"),
  step("(d)", r"Binomial expectation", ["(M1)", "(A1)", "A1"], r"$X\sim\mathrm B(64,\,0.071193\ldots)$, so $\mathrm E(X)=64\times0.071193\ldots=4.56$ flights."),
  step("(e)", r"Binomial probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(X>6)=1-\mathrm P(X\le6)=1-0.83088\ldots=0.169$", gdc=r"Use $1-\text{binomcdf}(64,\,p,\,6)$ with $p$ stored to full accuracy."),
 ],
 final=r"(a) $3.41$; (b) $0.0712$; (c) $0.719$; (d) $4.56$; (e) $0.169$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=18, subtopic="AHL 5.16", difficulty="Hard", pdf_page=13, secondary=["SL 5.10", "SL 5.8"], diagrams=[D + "13.png"],
 statement=r"A function $f$ is defined by $f(x)=\dfrac{k\mathrm e^{x/2}}{1+\mathrm e^x}$, where $x\in\mathbb R$, $x\ge0$ and $k\in\mathbb R^+$." "\n\n" r"The region enclosed by the graph of $y=f(x)$, the $x$-axis, the $y$-axis and the line $x=\ln16$ is rotated $360^\circ$ about the $x$-axis to form a solid of revolution." "\n\n" r"Pedro wants to make a small bowl with a volume of $300\text{ cm}^3$ based on the result from part (a). In Pedro's design, the vertical height of the bowl, $\mathrm{BO}$, is measured along the $x$-axis. The radius of the bowl's top is $\mathrm{OA}$ and the radius of the bowl's base is $\mathrm{BC}$. All lengths are measured in cm.",
 parts=[P("(a)", 6, r"Show that the volume of the solid formed is $\dfrac{15k^2\pi}{34}$ cubic units."),
        P("(b)", 2, r"Find the value of $k$ that satisfies the requirements of Pedro's design."),
        P("(c)", 4, r"Find (i) $\mathrm{OA}$; (ii) $\mathrm{BC}$."),
        P("(d)", 6, r"For design purposes, Pedro investigates how the cross-sectional radius of the bowl changes. (i) By sketching the graph of a suitable derivative of $f$, find where the cross-sectional radius of the bowl is decreasing most rapidly. (ii) State the cross-sectional radius of the bowl at this point.")],
 steps=[
  step("(a)", r"Volume formula", ["M1", "A1"], r"$V=\pi\displaystyle\int_0^{\ln16}\left(\frac{k\mathrm e^{x/2}}{1+\mathrm e^x}\right)^2\mathrm dx=k^2\pi\int_0^{\ln16}\frac{\mathrm e^x}{(1+\mathrm e^x)^2}\mathrm dx$"),
  step("(a)", r"Integrate by recognition", ["M1", "A1"], r"With $u=1+\mathrm e^x$: $\displaystyle\int\frac{\mathrm e^x}{(1+\mathrm e^x)^2}\mathrm dx=-\frac{1}{1+\mathrm e^x}$, so $V=k^2\pi\left[-\dfrac{1}{1+\mathrm e^x}\right]_0^{\ln16}$."),
  step("(a)", r"Apply the limits", ["A1", "A1"], r"$V=k^2\pi\left(\dfrac12-\dfrac1{17}\right)=\dfrac{15k^2\pi}{34}$"),
  step("(b)", r"Solve for $k$", ["(M1)", "A1"], r"$\dfrac{15k^2\pi}{34}=300$, so $k^2=\dfrac{680}{\pi}$ and $k=14.7$ (taking $k>0$)."),
  step("(c)", r"(i) $\mathrm{OA}=f(0)$", ["(M1)", "A1"], r"$\mathrm{OA}=\dfrac k2=7.36$ cm"),
  step("(c)", r"(ii) $\mathrm{BC}=f(\ln16)$", ["(M1)", "A1"], r"$\mathrm{BC}=\dfrac{4k}{17}=3.46$ cm"),
  step("(d)", r"Graph $f'$", ["M1", "A1"], r"$f'(x)=\dfrac{k\mathrm e^{x/2}(1-\mathrm e^x)}{2(1+\mathrm e^x)^2}$. For $x>0$, the graph decreases to a local minimum and then increases towards the $x$-axis.", gdc=r"Graph $f'$ for $0\le x\le\ln16$ and use the minimum function."),
  step("(d)", r"Locate the minimum of $f'$", ["A1", "A1"], r"The radius decreases most rapidly where $f'$ is most negative: $x=1.76$, which is $\ln\left(2\sqrt2+3\right)$."),
  step("(d)", r"(ii) Radius there", ["(M1)", "A1"], r"$f(1.76\ldots)=5.20$ cm"),
 ],
 final=r"(b) $k=14.7$; (c)(i) $7.36$ cm, (ii) $3.46$ cm; (d)(i) $x=1.76$, (ii) $5.20$ cm", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 3.9", difficulty="Hard", pdf_page=14, secondary=["SL 2.5", "SL 5.6", "SL 5.2"],
 statement=r"A function $f$ is defined by $f(x)=\arcsin\left(\dfrac{x^2-1}{x^2+1}\right)$, $x\in\mathbb R$." "\n\n" r"A function $g$ is defined by $g(x)=\arcsin\left(\dfrac{x^2-1}{x^2+1}\right)$, $x\in\mathbb R$, $x\ge0$.",
 parts=[P("(a)", 1, r"Show that $f$ is an even function."),
        P("(b)", 2, r"By considering limits, show that the graph of $y=f(x)$ has a horizontal asymptote and state its equation."),
        P("(c)", 9, r"(i) Show that $f'(x)=\dfrac{2x}{|x|\left(x^2+1\right)}$ for $x\in\mathbb R$, $x\neq0$. (ii) By using the expression for $f'(x)$ and the result $\sqrt{x^2}=|x|$, show that $f$ is decreasing for $x<0$."),
        P("(d)", 5, r"Find an expression for $g^{-1}(x)$, justifying your answer."),
        P("(e)", 1, r"State the domain of $g^{-1}$."),
        P("(f)", 3, r"Sketch the graph of $y=g^{-1}(x)$, clearly indicating any asymptotes with their equations and stating the values of any axes intercepts.")],
 steps=[
  step("(a)", r"Replace $x$ by $-x$", ["A1"], r"$f(-x)=\arcsin\left(\dfrac{(-x)^2-1}{(-x)^2+1}\right)=\arcsin\left(\dfrac{x^2-1}{x^2+1}\right)=f(x)$, so $f$ is even."),
  step("(b)", r"Limit as $x\to\pm\infty$", ["M1", "A1"], r"$\dfrac{x^2-1}{x^2+1}\to1$, so $f(x)\to\arcsin1=\dfrac{\pi}{2}$. The horizontal asymptote is $y=\dfrac{\pi}{2}$."),
  step("(c)", r"(i) Quotient rule for the inner function", ["M1", "A1"], r"$\dfrac{\mathrm d}{\mathrm dx}\left(\dfrac{x^2-1}{x^2+1}\right)=\dfrac{2x(x^2+1)-2x(x^2-1)}{(x^2+1)^2}=\dfrac{4x}{(x^2+1)^2}$"),
  step("(c)", r"(i) Chain rule", ["M1", "A1"], r"$f'(x)=\dfrac{1}{\sqrt{1-\left(\frac{x^2-1}{x^2+1}\right)^2}}\cdot\dfrac{4x}{(x^2+1)^2}=\dfrac{x^2+1}{\sqrt{(x^2+1)^2-(x^2-1)^2}}\cdot\dfrac{4x}{(x^2+1)^2}$"),
  step("(c)", r"(i) Simplify", ["A1", "A1"], r"$(x^2+1)^2-(x^2-1)^2=4x^2$, so $f'(x)=\dfrac{4x}{\sqrt{4x^2}\,(x^2+1)}=\dfrac{2x}{\sqrt{x^2}\,(x^2+1)}=\dfrac{2x}{|x|(x^2+1)}$"),
  step("(c)", r"(ii) Sign for $x<0$", ["A1", "A1", "R1"], r"For $x<0$, $|x|=-x$, so $f'(x)=\dfrac{2x}{-x(x^2+1)}=-\dfrac{2}{x^2+1}<0$, because the denominator is positive. Hence $f$ is decreasing for $x<0$."),
  step("(d)", r"Swap $x$ and $y$ and rearrange", ["M1", "A1", "A1"], r"$x=\arcsin\left(\dfrac{y^2-1}{y^2+1}\right)$, so $\sin x=\dfrac{y^2-1}{y^2+1}$. Then $y^2\sin x+\sin x=y^2-1$, which gives $y^2=\dfrac{1+\sin x}{1-\sin x}$."),
  step("(d)", r"Choose the root", ["R1", "A1"], r"The domain of $g$ is $x\ge0$, so the range of $g^{-1}$ is $y\ge0$. Take the positive root: $g^{-1}(x)=\sqrt{\dfrac{1+\sin x}{1-\sin x}}$."),
  step("(e)", r"Domain of $g^{-1}$", ["A1"], r"The domain of $g^{-1}$ is the range of $g$: $-\dfrac{\pi}{2}\le x<\dfrac{\pi}{2}$."),
  step("(f)", r"Sketch", ["A1", "A1", "A1"], r"The graph starts at $\left(-\frac{\pi}{2},\,0\right)$, passes through $(0,\,1)$ and increases without bound, with vertical asymptote $x=\dfrac{\pi}{2}$."),
 ],
 final=r"(b) $y=\frac{\pi}{2}$; (d) $g^{-1}(x)=\sqrt{\frac{1+\sin x}{1-\sin x}}$; (e) $-\frac{\pi}{2}\le x<\frac{\pi}{2}$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
