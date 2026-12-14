from common import *
A = dict(year=2022, session="May", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2022, session="May", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2022-May-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 4.3", difficulty="Easy", pdf_page=4,
 statement=r"The number of hours spent exercising each week by a group of students is shown in the following table." "\n\n" "| Exercising time (hours) | Number of students |\n|:-:|:-:|\n| $2$ | $5$ |\n| $3$ | $1$ |\n| $4$ | $4$ |\n| $5$ | $3$ |\n| $6$ | $x$ |" "\n\n" r"The median is $4.5$ hours.",
 parts=[P("(a)", 2, r"Find the value of $x$."), P("(b)", 2, r"Find the standard deviation.")],
 steps=[
  step("(a)", r"Median position", ["(M1)", "A1"], r"A median of $4.5$ lies between the $4$s and the $5$s. There are $5+1+4=10$ values at or below $4$, so the total must be $20$. Then $13+x=20$, which gives $x=7$."),
  step("(b)", r"Standard deviation", ["(M1)", "A1"], r"$\sigma=1.58429\ldots\approx1.58$", gdc=r"Enter the values in one list and the frequencies in another, then run 1-variable statistics. Use $\sigma_x$, not $s_x$."),
 ],
 final=r"(a) $x=7$; (b) $1.58$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 3.4", difficulty="Medium", pdf_page=5, diagrams=[D + "5a.png", D + "5b.png"],
 statement=r"A company is designing a new logo. The logo is created by removing two equal segments from a rectangle, as shown in the first diagram." "\n\n" r"The rectangle measures $5\text{ cm}$ by $4\text{ cm}$. The points $\mathrm A$ and $\mathrm B$ lie on a circle, with centre $\mathrm O$ and radius $2\text{ cm}$, such that $\mathrm A\hat{\mathrm O}\mathrm B=\theta$, where $0<\theta<\pi$. This information is shown in the second diagram.",
 parts=[P("(a)", 3, r"Find the area of one of the shaded segments in terms of $\theta$."),
        P("(b)", 3, r"Given that the area of the logo is $13.4\text{ cm}^2$, find the value of $\theta$.")],
 steps=[
  step("(a)", r"Sector minus triangle", ["(M1)", "A1", "A1"], r"$\text{segment}=\tfrac12(2)^2\theta-\tfrac12(2)^2\sin\theta=2\theta-2\sin\theta$"),
  step("(b)", r"Logo area", ["(M1)", "(A1)"], r"$5\times4-2(2\theta-2\sin\theta)=13.4$, so $\theta-\sin\theta=1.65$."),
  step("(b)", r"Solve", ["A1"], r"$\theta=2.35672\ldots\approx2.36$ (radians)", gdc=r"Graph $y=20-4x+4\sin x$ and $y=13.4$ in radian mode and find the intersection."),
 ],
 final=r"(a) $2\theta-2\sin\theta$; (b) $\theta=2.36$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 4.7", difficulty="Easy", pdf_page=7, secondary=["SL 2.7"],
 statement=r"A discrete random variable, $X$, has the following probability distribution." "\n\n" "| $x$ | $0$ | $1$ | $2$ | $3$ |\n|:-:|:-:|:-:|:-:|:-:|\n| $\\mathrm P(X=x)$ | $0.41$ | $k-0.28$ | $0.46$ | $0.29-2k^2$ |",
 parts=[P("(a)", 1, r"Show that $2k^2-k+0.12=0$."),
        P("(b)", 3, r"Find the value of $k$, giving a reason for your answer."),
        P("(c)", 2, r"Hence, find $\mathrm E(X)$.")],
 steps=[
  step("(a)", r"Probabilities sum to $1$", ["A1"], r"$0.41+k-0.28+0.46+0.29-2k^2=1$, which simplifies to $2k^2-k+0.12=0$."),
  step("(b)", r"Solve and reject", ["A1", "A1", "R1"], r"$k=0.2$ or $k=0.3$. If $k=0.2$ then $\mathrm P(X=1)=-0.08<0$, which is impossible. So $k=0.3$."),
  step("(c)", r"Expected value", ["(M1)", "A1"], r"$\mathrm E(X)=0(0.41)+1(0.02)+2(0.46)+3(0.29-0.18)=0.02+0.92+0.33=1.27$"),
 ],
 final=r"(b) $k=0.3$; (c) $1.27$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 5.9", difficulty="Easy", pdf_page=8,
 statement=r"A particle moves along a straight line so that its velocity, $v\text{ m s}^{-1}$, after $t$ seconds is given by $v(t)=\mathrm e^{\sin t}+4\sin t$ for $0\le t\le6$.",
 parts=[P("(a)", 2, r"Find the value of $t$ when the particle is at rest."),
        P("(b)", 3, r"Find the acceleration of the particle when it changes direction."),
        P("(c)", 2, r"Find the total distance travelled by the particle.")],
 steps=[
  step("(a)", r"Solve $v=0$", ["(M1)", "A1"], r"$t=3.34692\ldots\approx3.35$ s", gdc=r"Graph $v$ on $0\le t\le6$ and find the zero."),
  step("(b)", r"Acceleration at the turning point", ["(M1)", "(M1)", "A1"], r"The particle changes direction at $t=3.34692\ldots$. There, $a=v'(t)=\cos t\,\mathrm e^{\sin t}+4\cos t=-4.71\text{ m s}^{-2}$."),
  step("(c)", r"Integrate the speed", ["(M1)", "A1"], r"$\displaystyle\int_0^6|v(t)|\,\mathrm dt=20.7534\ldots\approx20.8$ m"),
 ],
 final=r"(a) $3.35$ s; (b) $-4.71\text{ m s}^{-2}$; (c) $20.8$ m", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=6, subtopic="SL 4.11", difficulty="Medium", pdf_page=9, secondary=["SL 4.6"],
 statement=r"Let $A$ and $B$ be two independent events such that $\mathrm P(A\cap B')=0.16$ and $\mathrm P(A'\cap B)=0.36$.",
 parts=[P("(a)", 4, r"Given that $\mathrm P(A\cap B)=x$, find the value of $x$."),
        P("(b)", 2, r"Find $\mathrm P(A'\mid B')$.")],
 steps=[
  step("(a)", r"Express $\mathrm P(A)$ and $\mathrm P(B)$", ["(A1)"], r"$\mathrm P(A)=x+0.16$ and $\mathrm P(B)=x+0.36$"),
  step("(a)", r"Independence", ["(M1)", "(A1)", "A1"], r"$x=(x+0.16)(x+0.36)$, so $x^2-0.48x+0.0576=0$. This is $(x-0.24)^2=0$, giving $x=0.24$."),
  step("(b)", r"Independent complements", ["(M1)", "A1"], r"$A'$ and $B'$ are also independent, so $\mathrm P(A'\mid B')=\mathrm P(A')=1-0.16-0.24=0.6$."),
 ],
 final=r"(a) $x=0.24$; (b) $0.6$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=6, subtopic="SL 2.10", difficulty="Medium", pdf_page=10, secondary=["SL 2.9", "SL 2.8"],
 statement=r"Consider the function $f(x)=2^x-\dfrac{1}{2^x}$, $x\in\mathbb R$." "\n\n" r"The function $g$ is given by $g(x)=\dfrac{x-1}{x^2-2x-3}$, where $x\in\mathbb R$, $x\neq-1$, $x\neq3$.",
 parts=[P("(a)", 2, r"Show that $f$ is an odd function."),
        P("(b)", 4, r"Solve the inequality $f(x)\ge g(x)$.")],
 steps=[
  step("(a)", r"Replace $x$ by $-x$", ["M1", "A1"], r"$f(-x)=2^{-x}-\dfrac{1}{2^{-x}}=\dfrac{1}{2^x}-2^x=-f(x)$, so $f$ is odd."),
  step("(b)", r"Intersections", ["(M1)"], r"$f(x)=g(x)$ at $x=-1.26686\ldots$, $x=0.177935\ldots$ and $x=3.06167\ldots$", gdc=r"Graph both functions, or graph $f-g$, and find the intersections. Note the vertical asymptotes of $g$ at $x=-1$ and $x=3$."),
  step("(b)", r"Solution set", ["A1", "A1", "A1"], r"$-1.27\le x<-1$ or $0.178\le x<3$ or $x\ge3.06$"),
 ],
 final=r"(b) $-1.27\le x<-1,\ 0.178\le x<3,\ x\ge3.06$", ms_notes=r"The inequality can change at the asymptotes of $g$. Exclude $x=-1$ and $x=3$ from the solution.")

Q7 = problem(**A, qnum=7, marks=9, subtopic="AHL 3.13", difficulty="Medium", pdf_page=11, secondary=["AHL 3.12"],
 statement=r"Consider the vectors $\boldsymbol a$ and $\boldsymbol b$ such that $\boldsymbol a=\begin{pmatrix}12\\-5\end{pmatrix}$ and $|\boldsymbol b|=15$." "\n\n" r"Consider the vector $\boldsymbol p$ such that $\boldsymbol p=\boldsymbol a+\boldsymbol b$." "\n\n" r"Consider the vector $\boldsymbol q$ such that $\boldsymbol q=\begin{pmatrix}x\\y\end{pmatrix}$, where $x,y\in\mathbb R^+$.",
 parts=[P("(a)", 2, r"Find the possible range of values for $|\boldsymbol a+\boldsymbol b|$."),
        P("(b)", 2, r"Given that $|\boldsymbol a+\boldsymbol b|$ is a minimum, find $\boldsymbol p$."),
        P("(c)", 5, r"Find $\boldsymbol q$ such that $|\boldsymbol q|=|\boldsymbol b|$ and $\boldsymbol q$ is perpendicular to $\boldsymbol a$.")],
 steps=[
  step("(a)", r"Triangle inequality", ["(A1)", "A1"], r"$|\boldsymbol a|=\sqrt{144+25}=13$, so $15-13\le|\boldsymbol a+\boldsymbol b|\le15+13$, that is $2\le|\boldsymbol a+\boldsymbol b|\le28$."),
  step("(b)", r"$\boldsymbol b$ opposite to $\boldsymbol a$", ["(M1)", "A1"], r"$\boldsymbol b=-\dfrac{15}{13}\boldsymbol a$, so $\boldsymbol p=\boldsymbol a-\dfrac{15}{13}\boldsymbol a=-\dfrac{2}{13}\begin{pmatrix}12\\-5\end{pmatrix}=\begin{pmatrix}-24/13\\10/13\end{pmatrix}\approx\begin{pmatrix}-1.85\\0.769\end{pmatrix}$"),
  step("(c)", r"Perpendicular direction", ["(M1)", "(A1)"], r"$\begin{pmatrix}5\\12\end{pmatrix}\cdot\begin{pmatrix}12\\-5\end{pmatrix}=0$, so $\boldsymbol q=k\begin{pmatrix}5\\12\end{pmatrix}$ with $k>0$ (because $x,y>0$)."),
  step("(c)", r"Magnitude", ["(M1)", "(A1)", "A1"], r"$13k=15$, so $k=\dfrac{15}{13}$ and $\boldsymbol q=\begin{pmatrix}75/13\\180/13\end{pmatrix}\approx\begin{pmatrix}5.77\\13.8\end{pmatrix}$."),
 ],
 final=r"(a) $2\le|\boldsymbol a+\boldsymbol b|\le28$; (b) $\left(-\frac{24}{13},\frac{10}{13}\right)$; (c) $\left(\frac{75}{13},\frac{180}{13}\right)$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=4, subtopic="SL 2.7", difficulty="Medium", pdf_page=12,
 statement=r"Consider the equation $kx^2-(k+3)x+2k+9=0$, where $k\in\mathbb R$.",
 parts=[P("(a)", 1, r"Write down an expression for the product of the roots, in terms of $k$."),
        P("(b)", 3, r"Hence or otherwise, determine the values of $k$ such that the equation has one positive and one negative real root.")],
 steps=[
  step("(a)", r"Product of roots", ["A1"], r"$\dfrac{2k+9}{k}$"),
  step("(b)", r"Product negative", ["(M1)", "(A1)", "A1"], r"One positive and one negative root means the product is negative: $\dfrac{2k+9}{k}<0$. The critical values are $k=0$ and $k=-\dfrac92$, so $-\dfrac92<k<0$."),
 ],
 final=r"(a) $\frac{2k+9}{k}$; (b) $-\frac92<k<0$", ms_notes=r"A negative product forces the discriminant to be positive, so the two real roots are guaranteed.")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 1.10", difficulty="Hard", pdf_page=13,
 statement=r"Mary, three female friends, and her brother, Peter, attend the theatre. In the theatre there is a row of $10$ empty seats. For the first half of the show, they decide to sit next to each other in this row." "\n\n" r"For the second half of the show, they return to the same row of $10$ empty seats. The four girls decide to sit at least one seat apart from Peter. The four girls do not have to sit next to each other.",
 parts=[P("(a)", 3, r"Find the number of ways these five people can be seated in this row for the first half."),
        P("(b)", 4, r"Find the number of ways these five people can now be seated in this row for the second half.")],
 steps=[
  step("(a)", r"Block of five", ["(A1)", "(M1)", "A1"], r"A block of $5$ adjacent seats can start in $6$ positions, and the $5$ people can be arranged in $5!$ ways within it: $6\times5!=720$."),
  step("(b)", r"Case 1: Peter in an end seat", ["(M1)", "A1"], r"One seat next to Peter is barred, leaving $8$ seats for the girls: $2\times{}^8P_4=2\times1680=3360$."),
  step("(b)", r"Case 2: Peter not in an end seat", ["A1"], r"Two seats next to Peter are barred, leaving $7$ seats: $8\times{}^7P_4=8\times840=6720$."),
  step("(b)", r"Total", ["A1"], r"$3360+6720=10\,080$"),
 ],
 final=r"(a) $720$; (b) $10\,080$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=20, subtopic="AHL 5.16", difficulty="Medium", pdf_page=14, secondary=["SL 2.5", "AHL 5.14"],
 statement=r"Consider the function $f(x)=\sqrt{x^2-1}$, where $1\le x\le2$." "\n\n" r"The curve $y=f(x)$ is rotated $2\pi$ about the $y$-axis to form a solid of revolution that is used to model a water container." "\n\n" r"At $t=0$, the container is empty. Water is then added to the container at a constant rate of $0.4\text{ m}^3\text{ s}^{-1}$.",
 parts=[P("(a)", 2, r"Sketch the curve $y=f(x)$, clearly indicating the coordinates of the endpoints."),
        P("(b)", 5, r"(i) Show that the inverse function of $f$ is given by $f^{-1}(x)=\sqrt{x^2+1}$. (ii) State the domain and range of $f^{-1}$."),
        P("(c)", 5, r"(i) Show that the volume, $V\text{ m}^3$, of water in the container when it is filled to a height of $h$ metres is given by $V=\pi\left(\dfrac13h^3+h\right)$. (ii) Hence, determine the maximum volume of the container."),
        P("(d)", 2, r"Find the time it takes to fill the container to its maximum volume."),
        P("(e)", 6, r"Find the rate of change of the height of the water when the container is filled to half its maximum volume.")],
 steps=[
  step("(a)", r"Sketch", ["A1", "A1"], r"An increasing, concave-down curve from $(1,0)$ to $\left(2,\sqrt3\right)\approx(2,1.73)$."),
  step("(b)", r"(i) Swap $x$ and $y$", ["M1", "A1", "A1"], r"$x=\sqrt{y^2-1}$, so $x^2=y^2-1$ and $y=\sqrt{x^2+1}$ (taking the positive root, because $y\ge1$). Hence $f^{-1}(x)=\sqrt{x^2+1}$."),
  step("(b)", r"(ii) Domain and range", ["A1", "A1"], r"Domain: $0\le x\le\sqrt3$. Range: $1\le f^{-1}(x)\le2$."),
  step("(c)", r"(i) Volume about the $y$-axis", ["M1", "A1"], r"$V=\pi\displaystyle\int_0^h x^2\,\mathrm dy=\pi\int_0^h\left(y^2+1\right)\mathrm dy$"),
  step("(c)", r"(i) Integrate", ["A1"], r"$V=\pi\left[\dfrac{y^3}{3}+y\right]_0^h=\pi\left(\dfrac13h^3+h\right)$"),
  step("(c)", r"(ii) Full height $h=\sqrt3$", ["(M1)", "A1"], r"$V_{\max}=\pi\left(\dfrac{3\sqrt3}{3}+\sqrt3\right)=2\sqrt3\pi\approx10.9\text{ m}^3$"),
  step("(d)", r"Time to fill", ["(M1)", "A1"], r"$t=\dfrac{2\sqrt3\pi}{0.4}=5\sqrt3\pi\approx27.2$ s"),
  step("(e)", r"Height at half volume", ["(M1)", "A1"], r"$\pi\left(\dfrac13h^3+h\right)=\sqrt3\pi$, so $h=1.18182\ldots$.", gdc=r"Use the solver, or the intersection of $y=\pi(x^3/3+x)$ and $y=\sqrt3\pi$."),
  step("(e)", r"Chain rule", ["(M1)", "A1"], r"$\dfrac{\mathrm dV}{\mathrm dh}=\pi(h^2+1)$, so $\dfrac{\mathrm dh}{\mathrm dt}=\dfrac{1}{\pi(h^2+1)}\cdot\dfrac{\mathrm dV}{\mathrm dt}$."),
  step("(e)", r"Evaluate", ["(M1)", "A1"], r"$\dfrac{\mathrm dh}{\mathrm dt}=\dfrac{0.4}{\pi(1.18182\ldots^2+1)}=0.0531\text{ m s}^{-1}$"),
 ],
 final=r"(b)(ii) domain $[0,\sqrt3]$, range $[1,2]$; (c)(ii) $2\sqrt3\pi\approx10.9\text{ m}^3$; (d) $27.2$ s; (e) $0.0531\text{ m s}^{-1}$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=16, subtopic="SL 4.9", difficulty="Medium", pdf_page=15, secondary=["SL 4.8", "SL 4.13", "SL 4.12"],
 statement=r"A bakery makes two types of muffins: chocolate muffins and banana muffins. The weights, $C$ grams, of the chocolate muffins are normally distributed with a mean of $62$ g and standard deviation of $2.9$ g." "\n\n" r"The weights, $B$ grams, of the banana muffins are normally distributed with a mean of $68$ g and standard deviation of $3.4$ g. Each day $60\%$ of the muffins made are chocolate. On a particular day, a muffin is randomly selected from all those made at the bakery." "\n\n" r"The machine that makes the chocolate muffins is then adjusted so that the mean weight of the chocolate muffins stays the same but their standard deviation changes to $\sigma$ g. The machine that makes the banana muffins is not adjusted. The probability that the weight of a randomly selected muffin from these machines is less than $61$ g is now $0.157$.",
 parts=[P("(a)", 2, r"Find the probability that a randomly selected chocolate muffin weighs less than $61$ g."),
        P("(b)", 2, r"In a random selection of $12$ chocolate muffins, find the probability that exactly $5$ weigh less than $61$ g."),
        P("(c)", 7, r"(i) Find the probability that the randomly selected muffin weighs less than $61$ g. (ii) Given that a randomly selected muffin weighs less than $61$ g, find the probability that it is chocolate."),
        P("(d)", 5, r"Find the value of $\sigma$.")],
 steps=[
  step("(a)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(C<61)=0.365112\ldots\approx0.365$"),
  step("(b)", r"Binomial", ["(M1)", "A1"], r"$X\sim\mathrm B(12,\,0.365112\ldots)$, so $\mathrm P(X=5)=0.214$.", gdc=r"Use binompdf$(12,\,p,\,5)$."),
  step("(c)", r"(i) Total probability", ["(A1)", "(M1)", "(A1)", "A1"], r"$\mathrm P(B<61)=0.0197555\ldots$, so $\mathrm P(W<61)=0.6(0.365112\ldots)+0.4(0.0197555\ldots)=0.227$."),
  step("(c)", r"(ii) Bayes", ["(M1)", "(A1)", "A1"], r"$\mathrm P(\text{choc}\mid W<61)=\dfrac{0.6\times0.365112\ldots}{0.226969\ldots}=0.965$"),
  step("(d)", r"New equation", ["(M1)", "(A1)"], r"$0.6\,\mathrm P(C<61)+0.4(0.0197555\ldots)=0.157$, so $\mathrm P(C<61)=0.248496\ldots$."),
  step("(d)", r"Solve for $\sigma$", ["(M1)", "(A1)", "A1"], r"$\mathrm P\left(Z<\dfrac{61-62}{\sigma}\right)=0.248496\ldots$, so $-\dfrac1\sigma=-0.67923\ldots$ and $\sigma=1.47$ g.", gdc=r"Use invNorm$(0.248496\ldots)$ to find $z$, then solve $z=-1/\sigma$."),
 ],
 final=r"(a) $0.365$; (b) $0.214$; (c)(i) $0.227$, (ii) $0.965$; (d) $\sigma=1.47$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=19, subtopic="AHL 5.18", difficulty="Hard", pdf_page=16, secondary=["AHL 5.17", "AHL 1.11"],
 statement=r"Consider the differential equation $x^2\dfrac{\mathrm dy}{\mathrm dx}=y^2-2x^2$ for $x>0$ and $y>2x$. It is given that $y=3$ when $x=1$.",
 parts=[P("(a)", 4, r"Use Euler's method, with a step length of $0.1$, to find an approximate value of $y$ when $x=1.5$."),
        P("(b)", 3, r"Use the substitution $y=vx$ to show that $x\dfrac{\mathrm dv}{\mathrm dx}=v^2-v-2$."),
        P("(c)", 12, r"(i) By solving the differential equation, show that $y=\dfrac{8x+x^4}{4-x^3}$. (ii) Find the actual value of $y$ when $x=1.5$. (iii) Using the graph of $y=\dfrac{8x+x^4}{4-x^3}$, suggest a reason why the approximation given by Euler's method in part (a) is not a good estimate of the actual value of $y$ at $x=1.5$.")],
 steps=[
  step("(a)", r"Euler iteration", ["(M1)", "(A1)"], r"$y_{n+1}=y_n+0.1\cdot\dfrac{y_n^2-2x_n^2}{x_n^2}$, $x_{n+1}=x_n+0.1$. The intermediate $y$-values are $3.7,\ 4.63140\ldots,\ 5.92098\ldots,\ 7.79542\ldots$", gdc=r"Use the sequence or recursion mode, or a spreadsheet, to iterate five steps."),
  step("(a)", r"Final value", ["A1", "A1"], r"$y(1.5)\approx10.6958\ldots\approx10.7$"),
  step("(b)", r"Substitute", ["M1", "M1"], r"$y=vx$, so $\dfrac{\mathrm dy}{\mathrm dx}=v+x\dfrac{\mathrm dv}{\mathrm dx}$. Then $x^2\left(v+x\dfrac{\mathrm dv}{\mathrm dx}\right)=v^2x^2-2x^2$."),
  step("(b)", r"Simplify", ["A1"], r"Divide by $x^2$: $v+x\dfrac{\mathrm dv}{\mathrm dx}=v^2-2$, so $x\dfrac{\mathrm dv}{\mathrm dx}=v^2-v-2$."),
  step("(c)", r"(i) Separate and use partial fractions", ["(M1)", "(A1)", "M1", "A1"], r"$\displaystyle\int\frac{\mathrm dv}{(v-2)(v+1)}=\int\frac{\mathrm dx}{x}$, where $\dfrac{1}{(v-2)(v+1)}=\dfrac13\left(\dfrac{1}{v-2}-\dfrac{1}{v+1}\right)$."),
  step("(c)", r"(i) Integrate", ["A1"], r"$\dfrac13\big(\ln|v-2|-\ln|v+1|\big)=\ln x+c$"),
  step("(c)", r"(i) Find $c$", ["M1", "(M1)"], r"At $x=1$, $y=3$, so $v=3$ and $c=\dfrac13\ln\dfrac14$. Then $\ln\dfrac{v-2}{v+1}=\ln\dfrac{x^3}{4}$, so $\dfrac{v-2}{v+1}=\dfrac{x^3}{4}$ (with $v>2$ because $y>2x$)."),
  step("(c)", r"(i) Back-substitute $v=\frac yx$", ["M1", "M1", "A1"], r"$\dfrac{y-2x}{y+x}=\dfrac{x^3}{4}$, so $4y-8x=x^3y+x^4$. Then $y(4-x^3)=8x+x^4$, giving $y=\dfrac{8x+x^4}{4-x^3}$."),
  step("(c)", r"(ii) Exact value", ["A1"], r"$y(1.5)=\dfrac{12+5.0625}{4-3.375}=27.3$"),
  step("(c)", r"(iii) Reason", ["R1"], r"The curve has a vertical asymptote at $x=\sqrt[3]4\approx1.587$, close to $x=1.5$. The gradient grows very rapidly over the interval, so Euler's fixed steps badly underestimate $y$."),
 ],
 final=r"(a) $10.7$; (c)(ii) $27.3$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
