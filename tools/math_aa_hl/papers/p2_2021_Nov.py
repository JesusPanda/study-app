from common import *
A = dict(year=2021, session="Nov", paper="P2", tz="", section="A", calculator=True)
B = dict(year=2021, session="Nov", paper="P2", tz="", section="B", calculator=True)
D = "assets/pages/math-aa/2021-Nov-P2_p"

Q1 = problem(**A, qnum=1, marks=7, subtopic="SL 4.4", difficulty="Easy", pdf_page=3,
 statement=r"In Lucy's music academy, eight students took their piano diploma examination and achieved scores out of $150$. For her records, Lucy decided to record the average number of hours per week each student reported practising in the weeks before their examination. The results are summarized in the table." "\n\n" "| Average weekly practice time ($h$) | $28$ | $13$ | $45$ | $33$ | $17$ | $29$ | $39$ | $36$ |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|\n| Diploma score ($D$) | $115$ | $82$ | $120$ | $116$ | $79$ | $101$ | $110$ | $121$ |" "\n\n" r"Lucy suspected that each student had not been practising as much as they reported. To compensate for this, Lucy deducted a fixed number of hours per week from each student's recorded hours.",
 parts=[P("(a)", 2, r"Find Pearson's product-moment correlation coefficient, $r$, for these data."),
        P("(b)", 1, r"The relationship between the variables can be modelled by the regression equation $D=ah+b$. Write down the value of $a$ and the value of $b$."),
        P("(c)", 2, r"One of these eight students was disappointed with her result and wished she had practised more. Based on the given data, determine how her score could have been expected to change had she practised an extra five hours per week."),
        P("(d)", 1, r"Lucy asserts that the number of hours a student practises has a direct effect on their final diploma result. Comment on the validity of Lucy's assertion."),
        P("(e)", 1, r"State how, if at all, the value of $r$ would be affected by Lucy's deduction.")],
 steps=[
  step("(a)", r"Correlation coefficient", ["(M1)", "A1"], r"$r=0.883529\ldots\approx0.884$", gdc=r"Run linear regression on the two lists with diagnostics on."),
  step("(b)", r"Regression coefficients", ["A1"], r"$a=1.36609\ldots\approx1.37$ and $b=64.5171\ldots\approx64.5$"),
  step("(c)", r"Change in predicted score", ["(M1)", "A1"], r"$5a=5\times1.36609\ldots=6.83$. Her score could have been expected to increase by about $7$ marks."),
  step("(d)", r"Correlation is not causation", ["R1"], r"Lucy is not justified. The data show a strong positive correlation, but correlation alone does not prove that practice causes the higher score."),
  step("(e)", r"Effect of a shift", ["A1"], r"There is no effect. Subtracting a constant from every $h$ value does not change $r$."),
 ],
 final=r"(a) $0.884$; (b) $a=1.37,\ b=64.5$; (c) increase of about $6.83$ (about $7$ marks); (e) no effect", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 3.2", difficulty="Medium", pdf_page=6,
 statement=r"Consider a triangle $\mathrm{ABC}$, where $\mathrm{AC}=12$, $\mathrm{CB}=7$ and $\mathrm B\hat{\mathrm A}\mathrm C=25^\circ$." "\n\n" r"Find the smallest possible perimeter of triangle $\mathrm{ABC}$.",
 parts=[P("", 5, r"Find the smallest possible perimeter of triangle $\mathrm{ABC}$.")],
 steps=[
  step("", r"Cosine rule with unknown $\mathrm{AB}$", ["(M1)", "(A1)"], r"$7^2=12^2+\mathrm{AB}^2-2(12)(\mathrm{AB})\cos25^\circ$, so $\mathrm{AB}^2-21.7513\ldots\mathrm{AB}+95=0$.", gdc=r"Solve the quadratic with the polynomial solver."),
  step("", r"Two possible triangles", ["(A1)"], r"$\mathrm{AB}=6.05068\ldots$ or $\mathrm{AB}=15.7007\ldots$ (this is the ambiguous case)."),
  step("", r"Minimum perimeter", ["(M1)", "A1"], r"Use the smaller value: $12+7+6.05068\ldots=25.0506\ldots\approx25.1$"),
 ],
 final=r"$25.1$", ms_notes=r"The sine rule finds the angle at $\mathrm B$ (two possible values) and then $\mathrm{AB}$. The cosine-rule quadratic gives both triangles directly.")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 4.8", difficulty="Medium", pdf_page=7, secondary=["SL 4.11"],
 statement=r"A factory manufactures lamps. The probability that a lamp is found to be defective is $0.05$. A random sample of $30$ lamps is tested.",
 parts=[P("(a)", 3, r"Find the probability that there is at least one defective lamp in the sample."),
        P("(b)", 4, r"Given that there is at least one defective lamp in the sample, find the probability that there are at most two defective lamps.")],
 steps=[
  step("(a)", r"Binomial model", ["(M1)", "(M1)", "A1"], r"$X\sim\mathrm B(30,\,0.05)$, so $\mathrm P(X\ge1)=1-0.95^{30}=0.785$."),
  step("(b)", r"Conditional probability", ["(M1)", "(A1)"], r"$\mathrm P(X\le2\mid X\ge1)=\dfrac{\mathrm P(1\le X\le2)}{\mathrm P(X\ge1)}$"),
  step("(b)", r"Evaluate", ["(A1)", "A1"], r"$=\dfrac{0.812178\ldots-0.214638\ldots}{0.785361\ldots}=\dfrac{0.597540\ldots}{0.785361\ldots}=0.761$", gdc=r"$\mathrm P(1\le X\le2)=\text{binomcdf}(30,0.05,2)-\text{binompdf}(30,0.05,0)$."),
 ],
 final=r"(a) $0.785$; (b) $0.761$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 3.4", difficulty="Medium", pdf_page=8, secondary=["SL 3.2", "SL 2.10"], diagrams=[D + "8.png"],
 statement=r"The diagram shows a semicircle with centre $\mathrm O$ and radius $r$. Points $\mathrm P$, $\mathrm Q$ and $\mathrm R$ lie on the circumference of the circle, such that $\mathrm{PQ}=2r$ and $\mathrm R\hat{\mathrm O}\mathrm Q=\theta$, where $0<\theta<\pi$. The shaded regions are triangle $\mathrm{POR}$ and the segment cut off by the chord $[\mathrm{RQ}]$.",
 parts=[P("(a)", 5, r"Given that the areas of the two shaded regions are equal, show that $\theta=2\sin\theta$."),
        P("(b)", 1, r"Hence determine the value of $\theta$.")],
 steps=[
  step("(a)", r"Area of the segment", ["M1", "A1"], r"$\text{segment}=\tfrac12r^2\theta-\tfrac12r^2\sin\theta$"),
  step("(a)", r"Area of triangle $\mathrm{POR}$", ["A1"], r"$\mathrm P\hat{\mathrm O}\mathrm R=\pi-\theta$, so $\text{triangle}=\tfrac12r^2\sin(\pi-\theta)$."),
  step("(a)", r"Equate and simplify", ["M1", "A1"], r"$\theta-\sin\theta=\sin(\pi-\theta)=\sin\theta$, so $\theta=2\sin\theta$."),
  step("(b)", r"Solve", ["A1"], r"$\theta=1.89549\ldots\approx1.90$ (radians)", gdc=r"Graph $y=x-2\sin x$ on $0<x<\pi$ and find the non-zero root."),
 ],
 final=r"(b) $\theta=1.90$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=9, subtopic="SL 1.8", difficulty="Medium", pdf_page=9, secondary=["SL 1.3"],
 statement=r"The sum of the first $n$ terms of a geometric sequence is given by $S_n=\displaystyle\sum_{r=1}^{n}\frac23\left(\frac78\right)^r$.",
 parts=[P("(a)", 2, r"Find the first term of the sequence, $u_1$."),
        P("(b)", 3, r"Find $S_\infty$."),
        P("(c)", 4, r"Find the least value of $n$ such that $S_\infty-S_n<0.001$.")],
 steps=[
  step("(a)", r"First term", ["(M1)", "A1"], r"$u_1=S_1=\dfrac23\cdot\dfrac78=\dfrac{7}{12}\ (0.583)$"),
  step("(b)", r"Sum to infinity", ["(A1)", "(M1)", "A1"], r"$r=\dfrac78$, so $S_\infty=\dfrac{7/12}{1-7/8}=\dfrac{14}{3}\ (4.67)$."),
  step("(c)", r"Set up the inequality", ["(M1)", "(M1)"], r"$S_\infty-S_n=\dfrac{14}{3}\left(\dfrac78\right)^n<0.001$"),
  step("(c)", r"Solve", ["(A1)", "A1"], r"$n>\dfrac{\ln(0.003/14)}{\ln(7/8)}=63.27\ldots$, so the least value is $n=64$.", gdc=r"Check with a table: $S_\infty-S_{63}=0.001036\ldots$ and $S_\infty-S_{64}=0.000906\ldots$"),
 ],
 final=r"(a) $\frac{7}{12}$; (b) $\frac{14}{3}$; (c) $n=64$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=8, subtopic="SL 2.7", difficulty="Hard", pdf_page=10, secondary=["SL 1.6"],
 statement=r"The equation $2x^2-5x+1=0$ has two real roots, $\alpha$ and $\beta$. Consider the equation $x^2+mx+n=0$, where $m,n\in\mathbb R$, which has roots $\dfrac{1}{\alpha^3}$ and $\dfrac{1}{\beta^3}$.",
 parts=[P("(a)", 2, r"Prove the identity $(p+q)^3-3pq(p+q)\equiv p^3+q^3$."),
        P("(b)", 6, r"Without solving $2x^2-5x+1=0$, determine the values of $m$ and $n$.")],
 steps=[
  step("(a)", r"Expand", ["M1", "A1"], r"$(p+q)^3-3pq(p+q)=p^3+3p^2q+3pq^2+q^3-3p^2q-3pq^2=p^3+q^3$"),
  step("(b)", r"Sum and product of the original roots", ["(A1)", "(A1)"], r"$\alpha+\beta=\dfrac52$ and $\alpha\beta=\dfrac12$"),
  step("(b)", r"Product of the new roots", ["M1", "A1"], r"$n=\dfrac{1}{\alpha^3}\cdot\dfrac{1}{\beta^3}=\dfrac{1}{(\alpha\beta)^3}=8$"),
  step("(b)", r"Sum of the new roots, using (a)", ["M1", "A1"], r"$\dfrac{1}{\alpha^3}+\dfrac{1}{\beta^3}=\dfrac{\alpha^3+\beta^3}{(\alpha\beta)^3}=\dfrac{(\alpha+\beta)^3-3\alpha\beta(\alpha+\beta)}{(\alpha\beta)^3}=\dfrac{\frac{125}{8}-\frac{15}{4}}{\frac18}=95$. So $-m=95$ and $m=-95$."),
 ],
 final=r"(b) $m=-95,\ n=8$", ms_notes=r"For $x^2+mx+n=0$, the sum of the roots is $-m$ and the product is $n$.")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 4.14", difficulty="Medium", pdf_page=11,
 statement=r"A continuous random variable $X$ has a probability density function given by" "\n\n" r"$$f(x)=\begin{cases}\arccos x, & 0\le x\le1\\ 0, & \text{otherwise}\end{cases}$$" "\n\n" r"The median of this distribution is $m$.",
 parts=[P("(a)", 2, r"Determine the value of $m$."),
        P("(b)", 4, r"Given that $\mathrm P(|X-m|\le a)=0.3$, determine the value of $a$.")],
 steps=[
  step("(a)", r"Median equation", ["(M1)", "A1"], r"$\displaystyle\int_0^m\arccos x\,\mathrm dx=0.5$, which gives $m=0.360034\ldots\approx0.360$.", gdc=r"Graph $y=\int_0^x\arccos t\,\mathrm dt-0.5$ and find the zero, or use the solver."),
  step("(b)", r"Rewrite the absolute value", ["(M1)", "(A1)"], r"$\mathrm P(m-a\le X\le m+a)=\displaystyle\int_{m-a}^{m+a}\arccos x\,\mathrm dx=0.3$"),
  step("(b)", r"Solve", ["(M1)", "A1"], r"$a=0.124861\ldots\approx0.125$", gdc=r"Store $m$ to full accuracy, then solve for $a$ numerically."),
 ],
 final=r"(a) $m=0.360$; (b) $a=0.125$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=8, subtopic="AHL 5.14", difficulty="Hard", pdf_page=12, secondary=["SL 5.4", "SL 5.6"],
 statement=r"Consider the curve $C$ given by $y=x-xy\ln(xy)$, where $x>0$, $y>0$.",
 parts=[P("(a)", 3, r"Show that $\dfrac{\mathrm dy}{\mathrm dx}+\left(x\dfrac{\mathrm dy}{\mathrm dx}+y\right)\big(1+\ln(xy)\big)=1$."),
        P("(b)", 5, r"Hence find the equation of the tangent to $C$ at the point where $x=1$.")],
 steps=[
  step("(a)", r"Implicit differentiation", ["M1", "A1"], r"Let $u=xy$, so $\dfrac{\mathrm du}{\mathrm dx}=x\dfrac{\mathrm dy}{\mathrm dx}+y$. Then $\dfrac{\mathrm dy}{\mathrm dx}=1-\left(\dfrac{\mathrm du}{\mathrm dx}\ln u+u\cdot\dfrac1u\dfrac{\mathrm du}{\mathrm dx}\right)=1-\left(x\dfrac{\mathrm dy}{\mathrm dx}+y\right)\big(\ln(xy)+1\big)$"),
  step("(a)", r"Rearrange", ["A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}+\left(x\dfrac{\mathrm dy}{\mathrm dx}+y\right)\big(1+\ln(xy)\big)=1$"),
  step("(b)", r"Find $y$ when $x=1$", ["(M1)", "A1"], r"$y=1-y\ln y$. Then $y=1$ works: $1=1-1\cdot0$."),
  step("(b)", r"Gradient", ["(M1)", "A1"], r"Substitute $x=1$, $y=1$: $\dfrac{\mathrm dy}{\mathrm dx}+\left(\dfrac{\mathrm dy}{\mathrm dx}+1\right)(1)=1$, so $2\dfrac{\mathrm dy}{\mathrm dx}=0$ and $\dfrac{\mathrm dy}{\mathrm dx}=0$."),
  step("(b)", r"Tangent", ["A1"], r"The tangent is horizontal: $y=1$."),
 ],
 final=r"(b) $y=1$", ms_notes=r"")

Q9 = problem(**B, qnum=9, marks=15, subtopic="SL 3.7", difficulty="Medium", pdf_page=13, secondary=["SL 3.8", "SL 2.11"], diagrams=[D + "13.png"],
 statement=r"The height of water, in metres, in Dungeness harbour is modelled by the function $H(t)=a\sin\big(b(t-c)\big)+d$, where $t$ is the number of hours after midnight, and $a$, $b$, $c$ and $d$ are constants, with $a>0$, $b>0$ and $c>0$. The graph shows the height of the water for $13$ hours, starting at midnight." "\n\n" r"The first high tide occurs at 04:30 and the next high tide occurs $12$ hours later. Throughout the day, the height of the water varies between $2.2$ m and $6.8$ m. All heights are given correct to one decimal place." "\n\n" r"A fisherman notes that the water height at nearby Folkestone harbour follows the same sinusoidal pattern as at Dungeness harbour, except that high tides (and low tides) occur $50$ minutes earlier than at Dungeness.",
 parts=[P("(a)", 1, r"Show that $b=\dfrac{\pi}{6}$."),
        P("(b)", 2, r"Find the value of $a$."),
        P("(c)", 2, r"Find the value of $d$."),
        P("(d)", 3, r"Find the smallest possible value of $c$."),
        P("(e)", 2, r"Find the height of the water at 12:00."),
        P("(f)", 3, r"Determine the number of hours, over a $24$-hour period, for which the tide is higher than $5$ metres."),
        P("(g)", 2, r"Find a suitable equation that may be used to model the tidal height of water at Folkestone harbour.")],
 steps=[
  step("(a)", r"Period", ["A1"], r"The period is $12$ hours, so $\dfrac{2\pi}{b}=12$ and $b=\dfrac{\pi}{6}$."),
  step("(b)", r"Amplitude", ["(M1)", "A1"], r"$a=\dfrac{6.8-2.2}{2}=2.3$"),
  step("(c)", r"Principal axis", ["(M1)", "A1"], r"$d=\dfrac{6.8+2.2}{2}=4.5$"),
  step("(d)", r"Use the high tide at $t=4.5$", ["(M1)", "(M1)", "A1"], r"$6.8=2.3\sin\left(\frac{\pi}{6}(4.5-c)\right)+4.5$, so $\sin\left(\frac{\pi}{6}(4.5-c)\right)=1$. Then $\frac{\pi}{6}(4.5-c)=\frac{\pi}{2}$, which gives $c=1.5$."),
  step("(e)", r"Evaluate at $t=12$", ["(M1)", "A1"], r"$H(12)=2.3\sin\left(\frac{\pi}{6}(10.5)\right)+4.5=2.87$ m"),
  step("(f)", r"Solve $H(t)=5$", ["(M1)", "(A1)"], r"$t=1.91852\ldots$ and $t=7.08147\ldots$ in the first cycle (and $13.918\ldots$, $19.081\ldots$ in the second).", gdc=r"Graph $H$ and $y=5$ on $0\le t\le24$ and use the intersect function."),
  step("(f)", r"Total time", ["A1"], r"$2\times(7.08147\ldots-1.91852\ldots)=10.3$ hours"),
  step("(g)", r"Shift by $50$ minutes", ["(M1)", "A1"], r"The high tide is now at $4.5-\frac56=\frac{11}{3}$ h, so $c=\frac23$ and $H_F(t)=2.3\sin\left(\dfrac{\pi}{6}\left(t-\dfrac23\right)\right)+4.5$."),
 ],
 final=r"(b) $2.3$; (c) $4.5$; (d) $1.5$; (e) $2.87$ m; (f) $10.3$ h; (g) $2.3\sin\left(\frac{\pi}{6}(t-\frac23)\right)+4.5$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=18, subtopic="SL 2.8", difficulty="Medium", pdf_page=14, secondary=["AHL 1.11", "SL 5.10"],
 statement=r"Consider the function $f(x)=\dfrac{x^2-x-12}{2x-15}$, $x\in\mathbb R$, $x\neq\dfrac{15}{2}$.",
 parts=[P("(a)", 3, r"Find the coordinates where the graph of $f$ crosses the (i) $x$-axis; (ii) $y$-axis."),
        P("(b)", 1, r"Write down the equation of the vertical asymptote of the graph of $f$."),
        P("(c)", 4, r"The oblique asymptote of the graph of $f$ can be written as $y=ax+b$, where $a,b\in\mathbb R$. Find the value of $a$ and the value of $b$."),
        P("(d)", 3, r"Sketch the graph of $f$ for $-30\le x\le30$, clearly indicating the points of intersection with each axis and any asymptotes."),
        P("(e)", 7, r"(i) Express $\dfrac{1}{f(x)}$ in partial fractions. (ii) Hence find the exact value of $\displaystyle\int_0^3\frac{1}{f(x)}\,\mathrm dx$, expressing your answer as a single logarithm.")],
 steps=[
  step("(a)", r"Intercepts", ["(M1)", "A1", "A1"], r"$x^2-x-12=(x+3)(x-4)=0$ gives $(-3,0)$ and $(4,0)$. Also $f(0)=\dfrac{-12}{-15}$, giving $\left(0,\dfrac45\right)$."),
  step("(b)", r"Vertical asymptote", ["A1"], r"$x=\dfrac{15}{2}$"),
  step("(c)", r"Compare coefficients", ["(M1)", "A1", "(M1)", "A1"], r"$(ax+b)(2x-15)+R\equiv x^2-x-12$. The $x^2$ terms give $2a=1$, so $a=\dfrac12$. The $x$ terms give $-\dfrac{15}{2}+2b=-1$, so $b=\dfrac{13}{4}$. The asymptote is $y=\dfrac x2+\dfrac{13}{4}$."),
  step("(d)", r"Sketch", ["A1", "A1", "A1"], r"The graph has two branches. The left branch passes through $(-3,0)$, $(0,0.8)$ and $(4,0)$, then falls to $-\infty$ as $x\to7.5^-$. The right branch comes down from $+\infty$ as $x\to7.5^+$ and then approaches the oblique asymptote $y=\frac x2+\frac{13}{4}$ from above. For large negative $x$, the left branch approaches the oblique asymptote from below."),
  step("(e)", r"(i) Partial fractions", ["(M1)", "A1", "A1"], r"$\dfrac{1}{f(x)}=\dfrac{2x-15}{(x+3)(x-4)}=\dfrac{A}{x+3}+\dfrac{B}{x-4}$, so $2x-15=A(x-4)+B(x+3)$. Putting $x=-3$ gives $A=3$; putting $x=4$ gives $B=-1$. So $\dfrac{1}{f(x)}=\dfrac{3}{x+3}-\dfrac{1}{x-4}$."),
  step("(e)", r"(ii) Integrate", ["(M1)", "A1"], r"$\displaystyle\int_0^3\left(\frac{3}{x+3}-\frac{1}{x-4}\right)\mathrm dx=\Big[3\ln|x+3|-\ln|x-4|\Big]_0^3=(3\ln6-\ln1)-(3\ln3-\ln4)$"),
  step("(e)", r"(ii) Single logarithm", ["A1", "A1"], r"$=3\ln2+\ln4=\ln8+\ln4=\ln32$"),
 ],
 final=r"(a) $(-3,0),(4,0)$; $(0,\frac45)$; (b) $x=\frac{15}{2}$; (c) $a=\frac12,\ b=\frac{13}{4}$; (e) $\frac{3}{x+3}-\frac{1}{x-4}$; $\ln32$", ms_notes=r"Keep the modulus signs: on $[0,3]$, $x-4<0$, so you need $\ln|x-4|$.")

Q11 = problem(**B, qnum=11, marks=21, subtopic="AHL 3.17", difficulty="Hard", pdf_page=15, secondary=["AHL 3.16", "AHL 3.18", "AHL 3.14"],
 statement=r"Three points $\mathrm A(3,0,0)$, $\mathrm B(0,-2,0)$ and $\mathrm C(1,1,-7)$ lie on the plane $\Pi_1$." "\n\n" r"The plane $\Pi_2$ has equation $3x-y+2z=2$. The line $L$ is the intersection of $\Pi_1$ and $\Pi_2$." "\n\n" r"The plane $\Pi_3$ is given by $2x-2z=3$. The line $L$ and the plane $\Pi_3$ intersect at the point $\mathrm P$.",
 parts=[P("(a)", 7, r"(i) Find the vector $\overrightarrow{\mathrm{AB}}$ and the vector $\overrightarrow{\mathrm{AC}}$. (ii) Hence find the equation of $\Pi_1$, expressing your answer in the form $ax+by+cz=d$, where $a,b,c,d\in\mathbb Z$."),
        P("(b)", 2, r"Verify that the vector equation of $L$ can be written as $\boldsymbol r=\begin{pmatrix}0\\-2\\0\end{pmatrix}+\lambda\begin{pmatrix}1\\1\\-1\end{pmatrix}$."),
        P("(c)", 3, r"(i) Show that at the point $\mathrm P$, $\lambda=\dfrac34$. (ii) Hence find the coordinates of $\mathrm P$."),
        P("(d)", 9, r"The point $\mathrm B(0,-2,0)$ lies on $L$. (i) Find the reflection of the point $\mathrm B$ in the plane $\Pi_3$. (ii) Hence find the vector equation of the line formed when $L$ is reflected in the plane $\Pi_3$.")],
 steps=[
  step("(a)", r"(i) Vectors", ["(M1)", "A1", "A1"], r"$\overrightarrow{\mathrm{AB}}=\begin{pmatrix}-3\\-2\\0\end{pmatrix}$ and $\overrightarrow{\mathrm{AC}}=\begin{pmatrix}-2\\1\\-7\end{pmatrix}$"),
  step("(a)", r"(ii) Normal vector", ["(M1)", "A1"], r"$\overrightarrow{\mathrm{AB}}\times\overrightarrow{\mathrm{AC}}=\begin{pmatrix}14\\-21\\-7\end{pmatrix}$, which is parallel to $\begin{pmatrix}2\\-3\\-1\end{pmatrix}$."),
  step("(a)", r"(ii) Equation", ["(M1)", "A1"], r"Substitute $\mathrm A(3,0,0)$: $2(3)=6$, so $\Pi_1:\ 2x-3y-z=6$."),
  step("(b)", r"Substitute the line into both planes", ["M1", "A1"], r"$\Pi_1$: $2\lambda-3(-2+\lambda)-(-\lambda)=6$ ✓. $\Pi_2$: $3\lambda-(-2+\lambda)+2(-\lambda)=2$ ✓. Both equations hold for every $\lambda$, so $L$ lies in both planes."),
  step("(c)", r"(i) Meet $\Pi_3$", ["(M1)", "A1"], r"$2\lambda-2(-\lambda)=3$, so $4\lambda=3$ and $\lambda=\dfrac34$."),
  step("(c)", r"(ii) Coordinates", ["A1"], r"$\mathrm P\left(\dfrac34,\,-\dfrac54,\,-\dfrac34\right)$"),
  step("(d)", r"(i) Normal line through $\mathrm B$", ["(A1)", "(M1)", "A1"], r"The normal to $\Pi_3$ is $\begin{pmatrix}2\\0\\-2\end{pmatrix}$, so the normal line through $\mathrm B$ is $\boldsymbol r=\begin{pmatrix}0\\-2\\0\end{pmatrix}+t\begin{pmatrix}2\\0\\-2\end{pmatrix}$."),
  step("(d)", r"(i) Foot of the perpendicular", ["(M1)", "A1"], r"$2(2t)-2(-2t)=3$, so $t=\dfrac38$. The foot is $\left(\dfrac34,\,-2,\,-\dfrac34\right)$."),
  step("(d)", r"(i) Reflected point", ["(M1)", "A1"], r"Double the parameter, $t=\dfrac34$: $\mathrm B'=\left(\dfrac32,\,-2,\,-\dfrac32\right)$."),
  step("(d)", r"(ii) Reflected line through $\mathrm P$ and $\mathrm B'$", ["(M1)", "A1"], r"$\overrightarrow{\mathrm{PB'}}=\begin{pmatrix}\frac34\\-\frac34\\-\frac34\end{pmatrix}$, which is parallel to $\begin{pmatrix}1\\-1\\-1\end{pmatrix}$. The reflected line is $\boldsymbol r=\begin{pmatrix}\frac32\\-2\\-\frac32\end{pmatrix}+\mu\begin{pmatrix}1\\-1\\-1\end{pmatrix}$."),
 ],
 final=r"(a) $2x-3y-z=6$; (c) $\mathrm P\left(\frac34,-\frac54,-\frac34\right)$; (d) $\mathrm B'\left(\frac32,-2,-\frac32\right)$; $\boldsymbol r=\left(\frac32,-2,-\frac32\right)+\mu(1,-1,-1)$", ms_notes=r"$\mathrm P$ lies on $\Pi_3$, so it is its own reflection. The reflected line passes through $\mathrm P$ and $\mathrm B'$.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11]
