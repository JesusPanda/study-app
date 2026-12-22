from common import *
A = dict(year=2024, session="Nov", paper="P2", tz="", section="A", calculator=True)
B = dict(year=2024, session="Nov", paper="P2", tz="", section="B", calculator=True)
D = "assets/pages/math-aa/2024-Nov-P2_p"

Q1 = problem(**A, qnum=1, marks=7, subtopic="SL 2.3", difficulty="Easy", pdf_page=3, secondary=["SL 2.4"], diagrams=[D + "3.png"],
 statement=r"Consider the function $f(x)=11\sqrt{x}-2x-11$, where $0\le x\le20$.",
 parts=[P("(a)(i)", 1, r"Find the value of $f(0)$."),
        P("(a)(ii)", 1, r"Find the value of $f(20)$."),
        P("(b)", 2, r"Find the two roots of $f(x)=0$."),
        P("(c)", 3, r"Sketch the graph of $y=f(x)$ on the grid shown.")],
 steps=[
  step("(a)(i)", r"Substitute $x=0$", ["A1"], r"$f(0)=-11$"),
  step("(a)(ii)", r"Substitute $x=20$", ["A1"], r"$f(20)=11\sqrt{20}-51=22\sqrt5-51=-1.80650\ldots\approx-1.81$"),
  step("(b)", r"Roots", ["(M1)", "A1"], r"$x=1.72622\ldots\approx1.73$ and $x=17.5237\ldots\approx17.5$", gdc=r"Graph $f$ and use the zero tool twice."),
  step("(c)", r"Key features of the sketch", ["A1", "A1", "A1"], r"An inverted-U shaped curve from $(0,-11)$ to $(20,-1.81)$, crossing the $x$-axis at $x\approx1.73$ and $x\approx17.5$, with a maximum at approximately $(7.56,\,4.13)$."),
 ],
 final=r"(a)(i) $-11$; (a)(ii) $-1.81$; (b) $x=1.73$, $x=17.5$; (c) sketch: maximum near $(7.56,4.13)$, endpoints $(0,-11)$ and $(20,-1.81)$", ms_notes=r"The two shape marks in (c) need the approximate shape to be correct: left endpoint with $-12<y<-10$, right endpoint at $x=20$ with $-2<y<-1$, and the maximum in $6.5<x<8.5$, $3.5<y<5$.")

Q2 = problem(**A, qnum=2, marks=4, subtopic="SL 1.9", difficulty="Easy", pdf_page=5,
 statement=r"Consider the expansion of $(2x-5)^9$.",
 parts=[P("", 4, r"Find the coefficient of $x^6$ in the expansion of $(2x-5)^9$.")],
 steps=[
  step("", r"General term", ["(M1)", "(A1)", "(A1)"], r"The $x^6$ term is $\binom{9}{6}(2x)^6(-5)^3=84\times64x^6\times(-125)$."),
  step("", r"Coefficient", ["A1"], r"$-672\,000$"),
 ],
 final=r"$-672\,000$", ms_notes=r"Keep the negative sign of $(-5)^3$.")

Q3 = problem(**A, qnum=3, marks=5, subtopic="SL 4.7", difficulty="Easy", pdf_page=6,
 statement=r"A discrete random variable, $X$, has the following probability distribution:" "\n\n" r"$$\mathrm P(X=x)=\frac{kx}{20}\quad\text{for }x\in\{3,5,8,11\}.$$",
 parts=[P("(a)", 2, r"Find the value of $k$."),
        P("(b)", 3, r"Find $\mathrm E(X)$.")],
 steps=[
  step("(a)", r"Probabilities sum to $1$", ["(M1)", "A1"], r"$\dfrac{3k+5k+8k+11k}{20}=1\Rightarrow\dfrac{27k}{20}=1\Rightarrow k=\dfrac{20}{27}\approx0.741$"),
  step("(b)", r"Probabilities", ["(A1)"], r"$\mathrm P(X=x)=\dfrac{x}{27}$: $\dfrac{3}{27},\dfrac{5}{27},\dfrac{8}{27},\dfrac{11}{27}$"),
  step("(b)", r"Expected value", ["(M1)", "A1"], r"$\mathrm E(X)=\dfrac{9+25+64+121}{27}=\dfrac{219}{27}=\dfrac{73}{9}\approx8.11$"),
 ],
 final=r"(a) $k=\frac{20}{27}\approx0.741$; (b) $\mathrm E(X)=\frac{73}{9}\approx8.11$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=8, subtopic="SL 3.3", difficulty="Medium", pdf_page=7, secondary=["SL 3.2"], diagrams=[D + "7.png", D + "8.png"],
 statement=r"The first diagram shows the cross section of the roof of a house (diagram not to scale). The cross section is symmetrical about the vertical line through points $\mathrm A$ and $\mathrm E$." "\n\n" r"The gradient of $[\mathrm{BA}]$ is $\dfrac{7}{12}$." "\n\n"
 r"A builder requires the lengths of the sides $[\mathrm{BA}]$ and $[\mathrm{CE}]$. The builder has the following measurements, shown in the second diagram:" "\n\n" r"$\mathrm A\hat{\mathrm B}\mathrm C=\mathrm B\hat{\mathrm C}\mathrm E=90^\circ$, $\mathrm{DC}=50$ cm, $\mathrm{BC}=30$ cm, and $\mathrm{DF}=700$ cm.",
 parts=[P("(a)", 3, r"Find the size of $\mathrm B\hat{\mathrm A}\mathrm E$, expressing your answer in degrees."),
        P("(b)(i)", 3, r"Find $\mathrm{CE}$."),
        P("(b)(ii)", 2, r"Find $\mathrm{BA}$.")],
 steps=[
  step("(a)", r"Right-angled trigonometry", ["(M1)", "(A1)"], r"$\mathrm{AE}$ is vertical and $[\mathrm{BA}]$ rises $7$ for every $12$ across, so $\tan\mathrm B\hat{\mathrm A}\mathrm E=\dfrac{12}{7}$."),
  step("(a)", r"Angle", ["A1"], r"$\mathrm B\hat{\mathrm A}\mathrm E=59.7435\ldots^\circ\approx59.7^\circ$"),
  step("(b)(i)", r"Find $\mathrm{DE}$", ["(M1)", "(A1)"], r"The horizontal distance from $\mathrm D$ to the line of symmetry is $350$ cm, and $[\mathrm{DE}]$ is parallel to $[\mathrm{BA}]$, so $\sin59.7435\ldots^\circ=\dfrac{350}{\mathrm{DE}}$, giving $\mathrm{DE}=405.196\ldots$"),
  step("(b)(i)", r"Add $\mathrm{CD}$", ["A1"], r"$\mathrm{CE}=405.196\ldots+50=455.196\ldots\approx455$ cm"),
  step("(b)(ii)", r"Extra length at the apex", ["(A1)"], r"At the apex, $\mathrm{BA}$ extends beyond the perpendicular from $\mathrm E$ by $x$, where $\tan59.7435\ldots^\circ=\dfrac{30}{x}$, i.e. $\dfrac{12}{7}=\dfrac{30}{x}$, so $x=17.5$."),
  step("(b)(ii)", r"Length of $\mathrm{BA}$", ["A1"], r"$\mathrm{BA}=455.196\ldots+17.5=472.696\ldots\approx473$ cm"),
 ],
 final=r"(a) $59.7^\circ$; (b)(i) $455$ cm; (b)(ii) $473$ cm", ms_notes=r"$\mathrm{DE}$ can also be found from $\mathrm{EG}=\frac{7}{12}\times350$ and Pythagoras, where $\mathrm G$ is the midpoint of $[\mathrm{DF}]$.")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 2.7", difficulty="Medium", pdf_page=9, secondary=["SL 1.5"],
 statement=r"Consider the function $h(x)=\log_{10}\!\left(4x^2-rx+r-1\right)$, where $x\in\mathbb R$.",
 parts=[P("", 5, r"Find the possible values of $r$.")],
 steps=[
  step("", r"Argument must be positive", ["R1"], r"For $h$ to be defined for all real $x$, we need $4x^2-rx+r-1>0$ for all $x$."),
  step("", r"Discriminant", ["(A1)"], r"$\Delta=r^2-16(r-1)=r^2-16r+16$"),
  step("", r"Critical values", ["(A1)"], r"$r^2-16r+16=0\Rightarrow r=8\pm4\sqrt3$, i.e. $1.07179\ldots$ and $14.9282\ldots$"),
  step("", r"Negative discriminant", ["(M1)", "A1"], r"$\Delta<0\Rightarrow 8-4\sqrt3<r<8+4\sqrt3$, i.e. $1.07<r<14.9$."),
 ],
 final=r"$8-4\sqrt3<r<8+4\sqrt3$ ($1.07<r<14.9$)", ms_notes=r"$1.08\le r\le14.9$ is also accepted.")

Q6 = problem(**A, qnum=6, marks=8, subtopic="AHL 4.14", difficulty="Medium", pdf_page=10, secondary=["SL 4.7"],
 statement=r"A continuous random variable $X$ has probability density function" "\n\n" r"$$f(x)=\begin{cases}\dfrac15, & 0\le x<2\\[4pt] -\dfrac{x}{30}+\dfrac{4}{15}, & 2\le x\le8\\[4pt] 0, & \text{otherwise.}\end{cases}$$",
 parts=[P("(a)", 3, r"Find $\mathrm E(X)$."),
        P("(b)", 2, r"Given that $\mathrm E(c-2X)=0$, where $c$ is a constant, determine the value of $c$."),
        P("(c)", 3, r"Find the median of $X$.")],
 steps=[
  step("(a)", r"Split the integral", ["(A1)", "(A1)"], r"$\mathrm E(X)=\displaystyle\int_0^2\frac{x}{5}\,\mathrm dx+\int_2^8x\left(-\frac{x}{30}+\frac{4}{15}\right)\mathrm dx=\frac25+\frac{12}{5}$"),
  step("(a)", r"Value", ["A1"], r"$\mathrm E(X)=\dfrac{14}{5}=2.8$"),
  step("(b)", r"Linearity of expectation", ["(M1)", "A1"], r"$\mathrm E(c-2X)=c-2\mathrm E(X)=0\Rightarrow c=\dfrac{28}{5}=5.6$"),
  step("(c)", r"Median lies in $[2,8]$", ["(M1)", "(A1)"], r"$\mathrm P(X<2)=0.4<0.5$, so $0.4+\displaystyle\int_2^m\left(-\frac{x}{30}+\frac{4}{15}\right)\mathrm dx=0.5$."),
  step("(c)", r"Solve", ["A1"], r"$m=2.52277\ldots\approx2.52$", gdc=r"Solve the integral equation numerically."),
 ],
 final=r"(a) $2.8$; (b) $c=5.6$; (c) $2.52$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=6, subtopic="AHL 1.10", difficulty="Medium", pdf_page=11, diagrams=[D + "11.png"],
 statement=r"A self-service sushi restaurant has a row of $12$ available seats, as shown in the diagram." "\n\n" r"Anvi, Vanya and Parita decide to go to the restaurant for lunch." "\n\n"
 r"The next day, Anvi, Vanya and Parita are joined by $3$ additional people in the same restaurant, and they sit in the same row of $12$ available seats. Anvi, Vanya and Parita now decide to sit next to each other as a group of $3$.",
 parts=[P("(a)", 3, r"Find the number of possible ways that they can be seated in this row, if they decide **not** to sit together as a group of $3$."),
        P("(b)", 3, r"Find the number of possible ways that these $6$ people can be seated.")],
 steps=[
  step("(a)", r"Total and together", ["(A1)"], r"Total: ${}^{12}P_3=1320$. Together: $10$ blocks of $3$ adjacent seats, times $3!$ orders, $=60$."),
  step("(a)", r"Subtract", ["(M1)", "A1"], r"$1320-60=1260$"),
  step("(b)", r"Seat the group, then the others", ["(M1)", "(A1)"], r"The group can sit in $3!\times10=60$ ways; the other $3$ people then choose from $9$ seats in $9\times8\times7=504$ ways."),
  step("(b)", r"Multiply", ["A1"], r"$60\times504=30\,240$"),
 ],
 final=r"(a) $1260$; (b) $30\,240$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 1.12", difficulty="Medium", pdf_page=12,
 statement=r"Two complex numbers $z$ and $w$ satisfy the following equations:" "\n\n" r"$$5w^*=(1-2\mathrm i)z^2,\qquad zw=10+10\mathrm i.$$",
 parts=[P("(a)", 2, r"Given that $w\in\mathbb C$, prove that $ww^*=|w|^2$."),
        P("(b)", 4, r"Given that $|w|=2\sqrt5$, find $z$, expressing your answer in the form $a+b\mathrm i$, where $a,b\in\mathbb Z$.")],
 steps=[
  step("(a)", r"Write $w=x+\mathrm iy$", ["M1", "A1"], r"$ww^*=(x+\mathrm iy)(x-\mathrm iy)=x^2+y^2=|w|^2$"),
  step("(b)", r"Multiply the first equation by $w$", ["M1"], r"$5w^*w=(1-2\mathrm i)z^2w=(1-2\mathrm i)z(zw)$"),
  step("(b)", r"Substitute", ["A1", "A1"], r"$5(2\sqrt5)^2=(1-2\mathrm i)(10+10\mathrm i)z\Rightarrow100=(30-10\mathrm i)z$"),
  step("(b)", r"Solve", ["A1"], r"$z=\dfrac{10}{3-\mathrm i}=\dfrac{10(3+\mathrm i)}{10}=3+\mathrm i$"),
 ],
 final=r"(a) proof; (b) $z=3+\mathrm i$", ms_notes=r"Check: $w=\frac{10+10\mathrm i}{3+\mathrm i}=4+2\mathrm i$, and $|w|=2\sqrt5$.")

Q9 = problem(**A, qnum=9, marks=7, subtopic="SL 1.8", difficulty="Medium", pdf_page=14, secondary=["SL 1.5"],
 statement=r"The sum of the first $n$ terms of a geometric sequence is given by $S_n=\displaystyle\sum_{r=0}^{n-1}5\left(\log_2c\right)^r$.",
 parts=[P("(a)", 3, r"Given that $S_n$ converges, find the range of possible values of $c$."),
        P("(b)", 4, r"In the case where $c=1.5$, find the least value of $n$ such that $|S_\infty-S_n|<0.1$.")],
 steps=[
  step("(a)", r"Convergence condition", ["(M1)", "(A1)"], r"The common ratio is $\log_2c$, so we need $|\log_2c|<1$, i.e. $-1<\log_2c<1$."),
  step("(a)", r"Range", ["A1"], r"$0.5<c<2$"),
  step("(b)", r"Sum to infinity", ["(M1)", "(A1)"], r"$S_\infty=\dfrac{5}{1-\log_21.5}=12.0471\ldots$"),
  step("(b)", r"Inequality", ["(M1)", "A1"], r"$\dfrac{5}{1-\log_21.5}-\dfrac{5\left(1-(\log_21.5)^n\right)}{1-\log_21.5}<0.1$ gives $n>8.93574\ldots$, so $n=9$.", gdc=r"Use a table of values of $S_\infty-S_n$."),
 ],
 final=r"(a) $0.5<c<2$; (b) $n=9$", ms_notes=r"In (a), $c\ne1$ may also be stated (the ratio $0$ case).")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 2.9", difficulty="Medium", pdf_page=15, secondary=["SL 4.4", "SL 5.1"],
 statement=r"The following table shows the population of Canada $t$ years after the year $2000$." "\n\n"
 r"| $t$ (years after 2000) | $0$ | $5$ | $10$ | $15$ | $20$ |" "\n" r"|---|---|---|---|---|---|" "\n" r"| $p$ (population in millions) | $30.7$ | $32.2$ | $34.0$ | $35.7$ | $37.9$ |" "\n\n"
 r"A student uses linear regression to model the population of Canada using these data. The student model is $p=at+b$." "\n\n"
 r"The student uses this model to predict the population of Canada in the year $2030$, where $t=30$, and calculates a population of approximately $41.3$ million people." "\n\n"
 r"A data scientist, Benoit, uses additional information to develop an exponential model for Canada's future population. In this model, $B(t)=33.5(1.005)^t$ represents the millions of people in Canada $t$ years after the year $2000$, where $25\le t\le100$." "\n\n"
 r"Another data scientist, Cecilia, develops a third model for the Canadian population. In this model, $C(t)=\dfrac{62}{1+\mathrm e^{-0.02t}}$ represents the millions of people in Canada $t$ years after the year $2000$, where $25\le t\le100$.",
 parts=[P("(a)(i)", 2, r"Write down the value of $a$ and the value of $b$."),
        P("(a)(ii)", 1, r"Interpret, in context, the value of $a$."),
        P("(b)", 1, r"Comment on the reliability of the student's prediction."),
        P("(c)(i)", 2, r"Use Benoit's model to predict the population of Canada in the year $2100$."),
        P("(c)(ii)", 1, r"Interpret, in context, the value $1.005$ in Benoit's model."),
        P("(d)", 1, r"Use Cecilia's model to predict the population of Canada in the year $2100$."),
        P("(e)", 3, r"Determine the year in which the difference between the predictions from Benoit's model and Cecilia's model is greatest."),
        P("(f)(i)", 1, r"Find the value of $B'(75)$."),
        P("(f)(ii)", 1, r"Find the value of $C'(75)$."),
        P("(g)", 2, r"Compare and interpret, in context, the values of $B'(75)$ and $C'(75)$.")],
 steps=[
  step("(a)(i)", r"Linear regression", ["A1", "A1"], r"$a=0.358$, $b=30.52\approx30.5$", gdc=r"Use linear regression on the lists of $t$ and $p$."),
  step("(a)(ii)", r"Interpret the gradient", ["R1"], r"$a$ is the (average) rate of increase of the population: about $0.358$ million people per year."),
  step("(b)", r"Extrapolation", ["R1"], r"Unreliable: $2030$ ($t=30$) is outside the range of the data, so this is extrapolation."),
  step("(c)(i)", r"Evaluate $B(100)$", ["(M1)", "A1"], r"$B(100)=33.5(1.005)^{100}=55.1633\ldots\approx55.2$ million"),
  step("(c)(ii)", r"Growth factor", ["A1"], r"The population grows by $0.5\%$ per year."),
  step("(d)", r"Evaluate $C(100)$", ["A1"], r"$C(100)=\dfrac{62}{1+\mathrm e^{-2}}=54.6094\ldots\approx54.6$ million"),
  step("(e)", r"Maximise the difference", ["(M1)", "(A1)"], r"Consider $C(t)-B(t)$ on $25\le t\le100$; its maximum is at $t=58.6283\ldots$"),
  step("(e)", r"Year", ["A1"], r"In the year $2058$ (accept $2059$)."),
  step("(f)(i)", r"Derivative of $B$", ["A1"], r"$B'(75)=0.242876\ldots\approx0.243$"),
  step("(f)(ii)", r"Derivative of $C$", ["A1"], r"$C'(75)=0.184941\ldots\approx0.185$", gdc=r"Use the numerical derivative at $t=75$."),
  step("(g)", r"Compare", ["A1", "R1"], r"$B'(75)>C'(75)$: in $2075$, the population in Benoit's model is increasing at a faster rate (about $0.243$ million per year) than in Cecilia's model (about $0.185$ million per year)."),
 ],
 final=r"(a) $a=0.358$, $b=30.5$; rate of increase in millions per year; (b) unreliable (extrapolation); (c) $55.2$ million; $0.5\%$ annual growth; (d) $54.6$ million; (e) $2058$; (f) $0.243$, $0.185$; (g) Benoit's population grows faster in $2075$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=18, subtopic="AHL 3.14", difficulty="Hard", pdf_page=17, secondary=["AHL 3.17", "AHL 3.13"],
 statement=r"A line $L$ is defined by $L:\ -\dfrac{x}{2}+1=y+4=\dfrac{z}{3}$." "\n\n" r"A plane $\Pi$ is defined by $\Pi:\ 6x-3y+5z=24$." "\n\n" r"A second line $M$ is parallel to $\Pi$. The line $M$ passes through the point $(4,1,2)$ and intersects the $z$-axis.",
 parts=[P("(a)", 3, r"Find the equation of $L$, expressing your answer in the form $\boldsymbol r=\boldsymbol a+\lambda\boldsymbol b$, where $\lambda\in\mathbb R$."),
        P("(b)", 5, r"Determine the minimum distance from the origin $\mathrm O$ to the line $L$."),
        P("(c)", 3, r"Verify that $\Pi$ contains $L$."),
        P("(d)", 7, r"Find the equation of $M$, expressing your answer in the form $\boldsymbol s=\boldsymbol c+\mu\boldsymbol d$, where $\mu\in\mathbb R$.")],
 steps=[
  step("(a)", r"Set each part equal to $\lambda$", ["(M1)", "(A1)"], r"$x=2-2\lambda$, $y=-4+\lambda$, $z=3\lambda$"),
  step("(a)", r"Vector form", ["A1"], r"$\boldsymbol r=\begin{pmatrix}2\\-4\\0\end{pmatrix}+\lambda\begin{pmatrix}-2\\1\\3\end{pmatrix}$"),
  step("(b)", r"Distance to a general point", ["(A1)", "(M1)", "(A1)"], r"For $\mathrm P(2-2\lambda,-4+\lambda,3\lambda)$ on $L$: $\mathrm{OP}^2=(2-2\lambda)^2+(-4+\lambda)^2+(3\lambda)^2=14\lambda^2-16\lambda+20$."),
  step("(b)", r"Minimise", ["(M1)", "A1"], r"The minimum is at $\lambda=\frac47=0.571428\ldots$, where $\mathrm{OP}^2=15.4285\ldots$, so the minimum distance is $\dfrac{6\sqrt{21}}{7}=3.92792\ldots\approx3.93$."),
  step("(c)", r"Substitute the line into the plane", ["M1", "A1", "A1"], r"$6(2-2\lambda)-3(-4+\lambda)+5(3\lambda)=12-12\lambda+12-3\lambda+15\lambda=24$ for all $\lambda$, so every point of $L$ lies in $\Pi$."),
  step("(d)", r"Direction of $M$", ["(M1)", "(A1)"], r"$M$ meets the $z$-axis at $(0,0,z)$, so its direction is $\begin{pmatrix}4\\1\\2-z\end{pmatrix}$."),
  step("(d)", r"Perpendicular to the normal", ["(A1)", "(M1)", "A1"], r"The normal to $\Pi$ is $\begin{pmatrix}6\\-3\\5\end{pmatrix}$. Then $\begin{pmatrix}4\\1\\2-z\end{pmatrix}\cdot\begin{pmatrix}6\\-3\\5\end{pmatrix}=24-3+10-5z=0$, so $z=\dfrac{31}{5}$."),
  step("(d)", r"Equation", ["M1", "A1"], r"The direction is $\begin{pmatrix}4\\1\\-21/5\end{pmatrix}$, or $\begin{pmatrix}20\\5\\-21\end{pmatrix}$, so $\boldsymbol s=\begin{pmatrix}4\\1\\2\end{pmatrix}+\mu\begin{pmatrix}20\\5\\-21\end{pmatrix}$."),
 ],
 final=r"(a) $\boldsymbol r=(2,-4,0)+\lambda(-2,1,3)$; (b) $\frac{6\sqrt{21}}{7}\approx3.93$; (c) verified; (d) $\boldsymbol s=(4,1,2)+\mu(20,5,-21)$", ms_notes=r"In (b), the foot of the perpendicular can also be found with the scalar product $\overrightarrow{\mathrm{OP}}\cdot\boldsymbol b=0$.")

Q12 = problem(**B, qnum=12, marks=21, subtopic="SL 5.6", difficulty="Hard", pdf_page=18, secondary=["SL 5.7", "SL 2.8", "SL 2.7"],
 statement=r"A curve $C$ has equation $y=\dfrac{2x^2+6x-3}{x+k}$, $x\in\mathbb R$, $x\ne-k$, where $k$ is a real positive constant.",
 parts=[P("(a)", 4, r"Show that $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{2x^2+4kx+6k+3}{(x+k)^2}$."),
        P("(b)", 4, r"Find the range of values of $k$ for which a local minimum or maximum point exists."),
        P("(c)", 1, r"Consider the curve $C$ when $k=2$. Write down the equation of the vertical asymptote."),
        P("(d)", 4, r"Find the equation of the oblique asymptote."),
        P("(e)", 4, r"Show that $\dfrac{\mathrm dy}{\mathrm dx}>2$, for $x\in\mathbb R$, $x\ne-2$."),
        P("(f)", 4, r"Sketch the curve $C$, showing clearly both asymptotes and the general behaviour of $C$ as it approaches each asymptote. [You are not required to find any axes intercepts.]")],
 steps=[
  step("(a)", r"Quotient rule", ["M1", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{(x+k)(4x+6)-(2x^2+6x-3)}{(x+k)^2}$"),
  step("(a)", r"Expand and simplify", ["A1", "A1"], r"$=\dfrac{4x^2+4kx+6x+6k-2x^2-6x+3}{(x+k)^2}=\dfrac{2x^2+4kx+6k+3}{(x+k)^2}$"),
  step("(b)", r"Numerator must have real roots", ["M1"], r"Stationary points need $2x^2+4kx+6k+3=0$ to have real solutions, so $\Delta\ge0$; turning points need $\Delta>0$."),
  step("(b)", r"Discriminant", ["M1"], r"$(4k)^2-8(6k+3)>0\iff2k^2-6k-3>0$"),
  step("(b)", r"Critical values", ["M1"], r"$k=\dfrac{3\pm\sqrt{15}}{2}$, i.e. $3.43649\ldots$ or $-0.436491\ldots$"),
  step("(b)", r"Range", ["A1"], r"Since $k>0$: $k>\dfrac{3+\sqrt{15}}{2}\approx3.44$"),
  step("(c)", r"Vertical asymptote", ["A1"], r"$x=-2$"),
  step("(d)", r"Polynomial division", ["(A1)", "M1", "(A1)"], r"$\dfrac{2x^2+6x-3}{x+2}=2x+2-\dfrac{7}{x+2}$"),
  step("(d)", r"Oblique asymptote", ["A1"], r"$y=2x+2$"),
  step("(e)", r"Derivative for $k=2$", ["A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{2x^2+8x+15}{(x+2)^2}$"),
  step("(e)", r"Rewrite", ["M1", "A1"], r"$\dfrac{2x^2+8x+15}{(x+2)^2}=\dfrac{2(x+2)^2+7}{(x+2)^2}=2+\dfrac{7}{(x+2)^2}$"),
  step("(e)", r"Conclude", ["R1"], r"Since $\dfrac{7}{(x+2)^2}>0$ for $x\ne-2$, $\dfrac{\mathrm dy}{\mathrm dx}>2$."),
  step("(f)", r"Sketch", ["A1", "A1", "A1", "A1"], r"Two increasing branches, with the vertical asymptote $x=-2$ and the oblique asymptote $y=2x+2$. Since $y=2x+2-\frac{7}{x+2}$: for $x>-2$ the curve lies below the oblique asymptote and $y\to-\infty$ as $x\to-2^+$ (the $y$-intercept is $-1.5$); for $x<-2$ the curve lies above the oblique asymptote and $y\to+\infty$ as $x\to-2^-$."),
 ],
 final=r"(a) shown; (b) $k>\frac{3+\sqrt{15}}{2}\approx3.44$; (c) $x=-2$; (d) $y=2x+2$; (e) shown, since $\frac{\mathrm dy}{\mathrm dx}=2+\frac{7}{(x+2)^2}$; (f) sketch with two increasing branches", ms_notes=r"In (f), marks are for: the curve in approximately the correct place (negative $y$-intercept, part in the fourth quadrant), both branches, both asymptotes, and the correct asymptotic behaviour.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
