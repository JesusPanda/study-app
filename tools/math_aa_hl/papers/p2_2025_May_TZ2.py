from common import *
A = dict(year=2025, session="May", paper="P2", tz="TZ2", section="A", calculator=True)
B = dict(year=2025, session="May", paper="P2", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2025-May-P2-TZ2_p"

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 4.4", difficulty="Easy", pdf_page=3,
 statement=r"The following table shows the number of hours of play time, $x$, and sleep time, $y$, for a group of six children, over the period of one week." "\n\n"
 r"| Play time ($x$) | $11$ | $13$ | $14$ | $17$ | $22$ | $24$ |" "\n" r"|---|---|---|---|---|---|---|" "\n" r"| Sleep time ($y$) | $62$ | $65$ | $68$ | $75$ | $84$ | $87$ |" "\n\n"
 r"The regression line of $y$ on $x$ for this data can be written in the form $y=ax+b$.",
 parts=[P("(a)", 2, r"Find the value of $a$ and the value of $b$."),
        P("(b)", 2, r"Use the equation of the regression line to estimate the sleep time of a child whose weekly play time is $20$ hours.")],
 steps=[
  step("(a)", r"Linear regression", ["A1", "A1"], r"$a=1.97651\ldots\approx1.98$, $b=40.2286\ldots\approx40.2$", gdc=r"Enter the data in two lists and use linear regression $y=ax+b$."),
  step("(b)", r"Substitute", ["(M1)", "A1"], r"$y=1.97651\ldots(20)+40.2286\ldots=79.7589\ldots\approx79.8$ hours"),
 ],
 final=r"(a) $a=1.98$, $b=40.2$; (b) $79.8$ hours", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=6, subtopic="SL 3.1", difficulty="Easy", pdf_page=4, secondary=["SL 3.2"], diagrams=[D + "4.png"],
 statement=r"The diagram shows a square-based right pyramid with vertex $\mathrm V(1,\,7,\,0)$. Point $\mathrm X(-3,\,4,\,2)$ is the centre of the base $\mathrm{ABCD}$ (diagram not to scale)." "\n\n" r"The square base has side length $5$ cm.",
 parts=[P("(a)", 2, r"Find $\mathrm{VX}$."),
        P("(b)", 2, r"Find $\mathrm{AC}$."),
        P("(c)", 2, r"Find the size of the angle between the edge $[\mathrm{VC}]$ and the base of the pyramid.")],
 steps=[
  step("(a)", r"Distance between two points", ["(M1)", "A1"], r"$\mathrm{VX}=\sqrt{(-3-1)^2+(4-7)^2+(2-0)^2}=\sqrt{29}=5.38516\ldots\approx5.39$ cm"),
  step("(b)", r"Diagonal of the square", ["(M1)", "A1"], r"$\mathrm{AC}=\sqrt{5^2+5^2}=5\sqrt2=7.07106\ldots\approx7.07$ cm"),
  step("(c)", r"Triangle $\mathrm{VXC}$", ["(M1)", "A1"], r"$\mathrm{XC}=\frac12\mathrm{AC}=3.53553\ldots$, so $\tan\theta=\dfrac{\sqrt{29}}{3.53553\ldots}$, giving $\theta=56.7138\ldots^\circ\approx56.7^\circ$ ($0.990$ rad)."),
 ],
 final=r"(a) $\sqrt{29}\approx5.39$ cm; (b) $5\sqrt2\approx7.07$ cm; (c) $56.7^\circ$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 5.7", difficulty="Medium", pdf_page=5, secondary=["SL 5.3"],
 statement=r"The derivative of a function $f$ is given by $f'(x)=4+2x-3\mathrm e^x$, where $x\in\mathbb R$.",
 parts=[P("(a)", 3, r"Find the values of $x$ for which $f$ is decreasing."),
        P("(b)", 3, r"Find the values of $x$ for which the graph of $f$ is concave-up.")],
 steps=[
  step("(a)", r"Zeros of $f'$", ["(A1)", "(M1)"], r"$f$ is decreasing where $f'(x)<0$. $f'(x)=0$ at $x=-1.73554\ldots$ and $x=0.517999\ldots$", gdc=r"Graph $f'$ and find its zeros."),
  step("(a)", r"Solution set", ["A1"], r"$f'$ is negative outside its zeros: $x<-1.74$ or $x>0.518$."),
  step("(b)", r"Second derivative", ["(A1)", "(M1)"], r"$f''(x)=2-3\mathrm e^x>0\iff\mathrm e^x<\dfrac23\iff x<\ln\dfrac23=-0.405465\ldots$"),
  step("(b)", r"Answer", ["A1"], r"Concave-up for $x<\ln\frac23$ ($x<-0.405$)."),
 ],
 final=r"(a) $x<-1.74$ or $x>0.518$; (b) $x<\ln\frac23\approx-0.405$", ms_notes=r"Non-strict inequalities are also accepted in (a).")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 1.4", difficulty="Easy", pdf_page=6, secondary=["SL 1.5"],
 statement=r"Alex purchases a car for €$30\,000$. The value of the car depreciates at $15\%$ per annum." "\n\n" r"Alex invests €$50\,000$ in a bank account that pays a compound interest rate of $1.5\%$ per month. Inflation over the same time period was $0.8\%$ per month.",
 parts=[P("(a)", 2, r"Find the value of the car after ten years. Give your answer to two decimal places."),
        P("(b)", 4, r"Find the number of months required for the real value of the investment to first exceed €$55\,000$.")],
 steps=[
  step("(a)", r"Depreciation", ["(M1)", "A1"], r"$30\,000(0.85)^{10}=5906.232\ldots\approx$ €$5906.23$"),
  step("(b)", r"Real interest rate", ["(A1)"], r"$r=1.5-0.8=0.7\%$ per month"),
  step("(b)", r"Inequality", ["(M1)", "(A1)"], r"$50\,000(1.007)^n>55\,000\Rightarrow n>13.6633\ldots$ (check: $n=13$ gives €$54\,746.09$; $n=14$ gives €$55\,129.31$)."),
  step("(b)", r"Answer", ["A1"], r"$14$ months"),
 ],
 final=r"(a) €$5906.23$; (b) $14$ months", ms_notes=r"Using $\frac{1.015}{1.008}$ as the real growth factor also gives $14$ months.")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 5.9", difficulty="Medium", pdf_page=7, secondary=["SL 5.8"],
 statement=r"A particle $\mathrm P$ moves in a straight line. The velocity $v\text{ m s}^{-1}$ of $\mathrm P$, at time $t$ seconds is given by $v(t)=\mathrm e^{-\sin t}\cos(2t)$, for $0\le t\le5$.",
 parts=[P("(a)", 2, r"Find the maximum speed of $\mathrm P$."),
        P("(b)", 2, r"Find the total distance travelled by $\mathrm P$."),
        P("(c)", 3, r"Find the acceleration when $\mathrm P$ changes direction for the **second** time.")],
 steps=[
  step("(a)", r"Largest $|v|$", ["(M1)", "A1"], r"The minimum of $v$ is $v\left(\frac{3\pi}{2}\right)=-\mathrm e$, so the maximum speed is $\mathrm e\approx2.72\text{ m s}^{-1}$.", gdc=r"Graph $|v(t)|$ on $[0,5]$ and find its maximum."),
  step("(b)", r"Integrate the speed", ["(M1)", "A1"], r"$\displaystyle\int_0^5|v(t)|\,\mathrm dt=3.84591\ldots\approx3.85$ m"),
  step("(c)", r"Second zero of $v$", ["(M1)", "(A1)"], r"$v=0$ when $\cos2t=0$: $t=\frac{\pi}{4},\frac{3\pi}{4},\ldots$ The second change of direction is at $t=\frac{3\pi}{4}=2.35619\ldots$"),
  step("(c)", r"Acceleration", ["A1"], r"$a=v'\left(\frac{3\pi}{4}\right)=0.986137\ldots\approx0.986\text{ m s}^{-2}$ $\left(=2\mathrm e^{-\frac{1}{\sqrt2}}\right)$"),
 ],
 final=r"(a) $2.72\text{ m s}^{-1}$; (b) $3.85$ m; (c) $0.986\text{ m s}^{-2}$", ms_notes=r"In (b), integrate $|v|$, not $v$.")

Q6 = problem(**A, qnum=6, marks=6, subtopic="SL 3.4", difficulty="Medium", pdf_page=8, diagrams=[D + "8.png"],
 statement=r"The diagram shows a circle with centre $\mathrm O$ and radius $r$ cm. Points $\mathrm A$ and $\mathrm B$ lie on the circle and $\mathrm A\hat{\mathrm O}\mathrm B=\theta$ radians." "\n\n" r"Sector $\mathrm{OAB}$ is divided into two regions, a shaded segment $\mathrm P$ and a triangle $\mathrm Q$." "\n\n" r"The area of the shaded segment $\mathrm P$ is $12.8\text{ cm}^2$. The areas of $\mathrm P$ and $\mathrm Q$ are in the ratio $3:5$.",
 parts=[P("", 6, r"Find the value of $r$.")],
 steps=[
  step("", r"Use the ratio", ["(M1)", "A1"], r"$\dfrac{\text{segment}}{\text{triangle}}=\dfrac35$, so the triangle has area $21.333\ldots$ and the sector has area $34.133\ldots$"),
  step("", r"Equations in $r$ and $\theta$", ["(A1)", "A1"], r"$\tfrac12r^2\theta=34.133\ldots$ and $\tfrac12r^2\sin\theta=21.333\ldots$, which give $\dfrac{\theta-\sin\theta}{\sin\theta}=\dfrac35$ (or $\dfrac{\theta}{\sin\theta}=1.6$)."),
  step("", r"Solve", ["(M1)", "A1"], r"$\theta=1.59934\ldots$, so $r=\sqrt{\dfrac{2(34.133\ldots)}{1.59934\ldots}}=6.53330\ldots\approx6.53$ cm", gdc=r"Solve $\theta/\sin\theta=1.6$ graphically."),
 ],
 final=r"$r=6.53$ cm", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="SL 1.3", difficulty="Medium", pdf_page=9, secondary=["SL 1.2"],
 statement=r"A geometric sequence has first term $80$ and fourth term $0.74088$." "\n\n" r"The first two terms of this geometric sequence are also the first term and eleventh term respectively, of an arithmetic sequence. Let $S_n$ denote the sum of the first $n$ terms of the arithmetic sequence.",
 parts=[P("(a)", 3, r"Find the second term."),
        P("(b)", 4, r"Find the greatest value of $S_n$, giving your answer to two decimal places.")],
 steps=[
  step("(a)", r"Common ratio", ["(M1)", "(A1)"], r"$80r^3=0.74088\Rightarrow r=0.21$"),
  step("(a)", r"Second term", ["A1"], r"$u_2=80(0.21)=16.8$"),
  step("(b)", r"Common difference", ["(M1)", "(A1)"], r"$80+10d=16.8\Rightarrow d=-6.32$"),
  step("(b)", r"Maximise $S_n$", ["(M1)", "A1"], r"The terms stay positive up to $n=13$ ($u_{13}=4.16$, $u_{14}=-2.16$), so the maximum is $S_{13}=\dfrac{13}{2}\left(160-6.32\times12\right)=547.04$.", gdc=r"Use a table of values of $S_n$."),
 ],
 final=r"(a) $16.8$; (b) $547.04$", ms_notes=r"$n$ must be an integer: the vertex of the continuous graph, $(13.16,\,547.12)$, is not a valid answer.")

Q8 = problem(**A, qnum=8, marks=7, subtopic="SL 4.3", difficulty="Hard", pdf_page=10, secondary=["SL 2.10"],
 statement=r"The marks obtained by students in a class quiz are shown in the following table, where $p,q\in\mathbb Z^+$." "\n\n"
 r"| Marks | Frequency |" "\n" r"|---|---|" "\n" r"| $20$ | $12$ |" "\n" r"| $35$ | $q$ |" "\n" r"| $p$ | $8$ |" "\n\n" r"The mean and variance of the marks are $31$ and $124$ respectively.",
 parts=[P("", 7, r"Find the value of $p$ and the value of $q$.")],
 steps=[
  step("", r"Mean equation", ["M1", "A1"], r"$\dfrac{240+35q+8p}{20+q}=31\Rightarrow4q+8p=380$, i.e. $q+2p=95$."),
  step("", r"Variance equation", ["M1", "A1"], r"$\dfrac{12(20^2)+35^2q+8p^2}{20+q}-31^2=124$, i.e. $\dfrac{4800+1225q+8p^2}{20+q}=1085$."),
  step("", r"Substitute $q=95-2p$", ["M1", "A1"], r"$4800+1225(95-2p)+8p^2=1085(115-2p)$, which simplifies to $8p^2-280p-3600=0$, i.e. $p^2-35p-450=0$, so $(p-45)(p+10)=0$."),
  step("", r"Positive integer solution", ["A1"], r"$p=45$ and $q=95-90=5$."),
 ],
 final=r"$p=45$, $q=5$", ms_notes=r"Check: with $q=5$ the total frequency is $25$, the mean is $\frac{240+175+360}{25}=31$, and the variance is $\frac{4800+6125+16200}{25}-961=124$.")

Q9 = problem(**A, qnum=9, marks=8, subtopic="AHL 3.18", difficulty="Hard", pdf_page=11, secondary=["AHL 3.17", "AHL 3.16"],
 statement=r"A line $L_1$ has vector equation $\boldsymbol r=\begin{pmatrix}0\\0\\2\end{pmatrix}+t\begin{pmatrix}1\\0\\1\end{pmatrix}$, where $t\in\mathbb R$." "\n\n" r"The plane $\Pi_1$ contains the line $L_1$ and passes through the point $(2,\,1,\,5)$." "\n\n"
 r"Consider the three planes" "\n\n" r"$$\Pi_1:\ x+y-z=-2,\qquad\Pi_2:\ 2x+by-z=3,\qquad\Pi_3:\ x-y+2z=d,$$" "\n\n" r"where $b,d\in\mathbb Q^+$. The three planes intersect in a line.",
 parts=[P("(a)", 4, r"Show that the Cartesian equation of the plane $\Pi_1$ is $x+y-z=-2$."),
        P("(b)", 4, r"Find the value of $b$ and the value of $d$.")],
 steps=[
  step("(a)", r"Second direction in the plane", ["A1"], r"From $(0,0,2)$ to $(2,1,5)$: $\begin{pmatrix}2\\1\\3\end{pmatrix}$"),
  step("(a)", r"Normal vector", ["M1", "A1"], r"$\begin{pmatrix}2\\1\\3\end{pmatrix}\times\begin{pmatrix}1\\0\\1\end{pmatrix}=\begin{pmatrix}1\\1\\-1\end{pmatrix}$"),
  step("(a)", r"Constant term", ["A1"], r"$\begin{pmatrix}0\\0\\2\end{pmatrix}\cdot\begin{pmatrix}1\\1\\-1\end{pmatrix}=-2$, so $\Pi_1:\ x+y-z=-2$."),
  step("(b)", r"Eliminate $x$", ["M1", "A1", "A1"], r"$\Pi_2-2\Pi_1$: $(b-2)y+z=7$. $\Pi_1-\Pi_3$: $2y-3z=-2-d$. Eliminating $z$: $(3b-4)y=19-d$."),
  step("(b)", r"Condition for a line of intersection", ["A1"], r"For infinitely many solutions both sides must be zero: $b=\dfrac43$ and $d=19$."),
 ],
 final=r"(a) shown; (b) $b=\frac43$, $d=19$", ms_notes=r"If $3b-4=0$ but $19-d\ne0$, the system has no solution.")

Q10 = problem(**B, qnum=10, marks=17, subtopic="SL 4.9", difficulty="Medium", pdf_page=12, secondary=["SL 4.8", "SL 4.12"],
 statement=r"At Adam's Apple Orchard the weights of apples, $W$, in grams, are normally distributed with a mean $175$ grams and standard deviation $8$ grams." "\n\n"
 r"All orchards classify an apple as premium when its weight is between $170$ and $185$ grams." "\n\n"
 r"After orders are completed, there are many apples left over. Boxes are filled with randomly chosen left-over apples. Each box contains $40$ apples." "\n\n"
 r"At a neighbouring orchard the weights of apples, $M$, in grams, are normally distributed with mean $\mu$ and standard deviation $\sigma$. It is known that:" "\n\n"
 r"- $82\%$ of their apples are classified as premium" "\n" r"- the percentage of apples that weigh less than $170$ grams is twice the percentage of apples that weigh more than $185$ grams.",
 parts=[P("(a)", 2, r"Find the probability that a randomly chosen apple weighs less than $170$ grams."),
        P("(b)", 2, r"It is found that $20\%$ of the apples weigh more than $w$ grams. Find $w$, correct to four significant figures."),
        P("(c)", 2, r"Find the percentage of apples that are classified as premium at Adam's Apple Orchard."),
        P("(d)", 3, r"Find the probability that a randomly chosen box contains at least $30$ premium apples."),
        P("(e)", 2, r"If $10$ of these boxes are randomly selected, find the probability that exactly $4$ boxes have at least $30$ premium apples."),
        P("(f)", 6, r"Find the value of $\mu$.")],
 steps=[
  step("(a)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(W<170)=0.265985\ldots\approx0.266$"),
  step("(b)", r"Inverse normal", ["(M1)", "A1"], r"$\mathrm P(W>w)=0.2\Rightarrow w=181.732\ldots\approx181.7$ g"),
  step("(c)", r"Premium probability", ["(M1)", "A1"], r"$\mathrm P(170<W<185)=0.628364\ldots$, i.e. $62.8\%$"),
  step("(d)", r"Binomial model", ["(M1)", "(A1)"], r"$X\sim\mathrm B(40,\,0.628364\ldots)$"),
  step("(d)", r"Probability", ["A1"], r"$\mathrm P(X\ge30)=0.073861\ldots\approx0.0739$"),
  step("(e)", r"Second binomial", ["(A1)", "A1"], r"$Y\sim\mathrm B(10,\,0.073861\ldots)$: $\mathrm P(Y=4)=0.003944\ldots\approx0.00394$"),
  step("(f)", r"Tail probabilities", ["(A1)"], r"The tails share $18\%$ in the ratio $2:1$: $\mathrm P(M<170)=0.12$ and $\mathrm P(M>185)=0.06$."),
  step("(f)", r"$z$-scores", ["(M1)", "(A1)", "(A1)"], r"$\dfrac{170-\mu}{\sigma}=-1.174986\ldots$ and $\dfrac{185-\mu}{\sigma}=1.554773\ldots$"),
  step("(f)", r"Solve", ["(M1)", "A1"], r"$\sigma=5.49498\ldots$ and $\mu=176.456\ldots\approx176$ g"),
 ],
 final=r"(a) $0.266$; (b) $181.7$ g; (c) $62.8\%$; (d) $0.0739$; (e) $0.00394$; (f) $\mu=176$ g", ms_notes=r"In (b), the answer must be given to four significant figures.")

Q11 = problem(**B, qnum=11, marks=14, subtopic="AHL 4.14", difficulty="Hard", pdf_page=13, secondary=["AHL 1.10", "AHL 5.13", "AHL 5.15"],
 statement=r"A mathematics class of $15$ students plays a game which requires three equal size teams." "\n\n"
 r"The game involves the spinning of a top. The time, $T$, in minutes that the spinning top is in motion can be modelled by the probability density function $f$ where" "\n\n"
 r"$$f(t)=\begin{cases}kt\mathrm e^{-3t}, & t\ge0\\ 0, & \text{otherwise}\end{cases}$$" "\n\n" r"and $k\in\mathbb Z^+$.",
 parts=[P("(a)", 3, r"Find the total number of ways that the three teams can be chosen."),
        P("(b)", 4, r"Show that $\displaystyle\int_0^a f(t)\,\mathrm dt=\frac{k}{9}\left[1-(3a+1)\mathrm e^{-3a}\right]$, where $a\in\mathbb R^+$."),
        P("(c)(i)", 2, r"Use l'Hôpital's rule to find $\displaystyle\lim_{x\to\infty}(3x+1)\mathrm e^{-3x}$."),
        P("(c)(ii)", 3, r"Hence, by considering $\displaystyle\lim_{a\to\infty}\int_0^a f(t)\,\mathrm dt$, find the value of $k$."),
        P("(d)", 2, r"Find the median length of time that a spinning top is in motion.")],
 steps=[
  step("(a)", r"Choose the teams", ["(M1)", "(A1)"], r"$\dfrac{{}^{15}C_5\times{}^{10}C_5\times{}^5C_5}{3!}=\dfrac{3003\times252}{6}$ (divide by $3!$ because the teams are not labelled)."),
  step("(a)", r"Count", ["A1"], r"$126\,126$"),
  step("(b)", r"Integration by parts", ["M1", "A1"], r"With $u=t$, $v'=\mathrm e^{-3t}$: $\displaystyle\int_0^a t\mathrm e^{-3t}\,\mathrm dt=\left[-\tfrac13t\mathrm e^{-3t}\right]_0^a+\tfrac13\int_0^a\mathrm e^{-3t}\,\mathrm dt$"),
  step("(b)", r"Evaluate", ["A1", "A1"], r"$=-\tfrac13a\mathrm e^{-3a}-\tfrac19\mathrm e^{-3a}+\tfrac19=\tfrac19\left[1-(3a+1)\mathrm e^{-3a}\right]$, so $\displaystyle\int_0^a f(t)\,\mathrm dt=\frac k9\left[1-(3a+1)\mathrm e^{-3a}\right]$."),
  step("(c)(i)", r"l'Hôpital's rule", ["M1", "A1"], r"$\displaystyle\lim_{x\to\infty}\frac{3x+1}{\mathrm e^{3x}}$ has the form $\frac{\infty}{\infty}$, so it equals $\displaystyle\lim_{x\to\infty}\frac{3}{3\mathrm e^{3x}}=0$."),
  step("(c)(ii)", r"Total probability", ["M1", "R1", "A1"], r"$\displaystyle\lim_{a\to\infty}\frac k9\left[1-(3a+1)\mathrm e^{-3a}\right]=\frac k9(1-0)=\frac k9$. The total area under a pdf is $1$, so $k=9$."),
  step("(d)", r"Median", ["(M1)", "A1"], r"$1-(3m+1)\mathrm e^{-3m}=0.5\Rightarrow m=0.559448\ldots\approx0.559$ minutes ($33.6$ s)", gdc=r"Solve the equation graphically."),
 ],
 final=r"(a) $126\,126$; (b) shown; (c)(i) $0$; (c)(ii) $k=9$; (d) $0.559$ min", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=22, subtopic="AHL 5.14", difficulty="Hard", pdf_page=14, secondary=["AHL 5.16", "SL 2.7"], diagrams=[D + "14.png"],
 statement=r"The curve $C$ has equation $4x^2+y^2-24x+4y+20=0$. The diagram shows $C$ with a maximum point at $\mathrm A$." "\n\n"
 r"A line $y=mx$ is a tangent to $C$, where $m\in\mathbb Z$." "\n\n" r"The line $y=-4x$ touches $C$ at point $\mathrm B$." "\n\n"
 r"The region bounded by the curve $C$, the $y$-axis and the lines $y=y_{\mathrm A}$ and $y=y_{\mathrm B}$ is rotated $360^\circ$ about the $y$-axis to form a solid of revolution.",
 parts=[P("(a)", 4, r"Use implicit differentiation to show that $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{4(3-x)}{y+2}$."),
        P("(b)", 4, r"Hence, determine the domain of $C$. Give your answer in the form $3-\sqrt a\le x\le3+\sqrt a$, where $a\in\mathbb Z^+$."),
        P("(c)", 3, r"Find $(x_{\mathrm A},\,y_{\mathrm A})$, the coordinates of $\mathrm A$."),
        P("(d)", 4, r"Find the possible values of $m$."),
        P("(e)", 3, r"Find $y_{\mathrm B}$, the $y$-coordinate of $\mathrm B$."),
        P("(f)", 4, r"Find the volume of the solid formed.")],
 steps=[
  step("(a)", r"Differentiate implicitly", ["(M1)", "A1", "A1"], r"$8x+2y\dfrac{\mathrm dy}{\mathrm dx}-24+4\dfrac{\mathrm dy}{\mathrm dx}=0$"),
  step("(a)", r"Rearrange", ["A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{24-8x}{2y+4}=\dfrac{4(3-x)}{y+2}$"),
  step("(b)", r"Vertical tangents", ["(M1)", "(A1)"], r"The extreme values of $x$ occur where $\frac{\mathrm dy}{\mathrm dx}$ is undefined: $y+2=0$, i.e. $y=-2$."),
  step("(b)", r"Solve for $x$", ["(M1)", "A1"], r"$4x^2+4-24x-8+20=0\Rightarrow x^2-6x+4=0\Rightarrow x=3\pm\sqrt5$. Domain: $3-\sqrt5\le x\le3+\sqrt5$ ($a=5$)."),
  step("(c)", r"Horizontal tangent", ["A1", "(M1)"], r"$\frac{\mathrm dy}{\mathrm dx}=0\Rightarrow x_{\mathrm A}=3$. Substituting: $y^2+4y-16=0$."),
  step("(c)", r"Maximum point", ["A1"], r"$y_{\mathrm A}=-2+2\sqrt5\approx2.47$, so $\mathrm A(3,\,-2+2\sqrt5)$."),
  step("(d)", r"Substitute $y=mx$", ["(A1)", "A1"], r"$(4+m^2)x^2+(4m-24)x+20=0$, with discriminant $(4m-24)^2-80(4+m^2)$."),
  step("(d)", r"Tangency", ["M1", "A1"], r"Setting the discriminant to $0$: $16m^2-192m+576-320-80m^2=0\Rightarrow m^2+3m-4=0$, so $m=-4$ or $m=1$."),
  step("(e)", r"Substitute $x=-\frac y4$", ["(M1)", "(A1)"], r"$4\left(\frac{y^2}{16}\right)+y^2+6y+4y+20=0\Rightarrow\frac54y^2+10y+20=0\Rightarrow y^2+8y+16=0$"),
  step("(e)", r"Double root", ["A1"], r"$(y+4)^2=0$, so $y_{\mathrm B}=-4$."),
  step("(f)", r"Left branch in terms of $y$", ["(M1)", "(A1)"], r"Completing the square, $4(x-3)^2=16-4y-y^2$; the left part of the curve is $x=3-\dfrac{\sqrt{16-4y-y^2}}{2}$."),
  step("(f)", r"Volume integral", ["(M1)", "A1"], r"$V=\pi\displaystyle\int_{-4}^{-2+2\sqrt5}\left(3-\frac{\sqrt{16-4y-y^2}}{2}\right)^2\mathrm dy=29.708\ldots\approx29.7$"),
 ],
 final=r"(a) shown; (b) $3-\sqrt5\le x\le3+\sqrt5$; (c) $\mathrm A(3,\,-2+2\sqrt5)$; (d) $m=-4$ or $m=1$; (e) $y_{\mathrm B}=-4$; (f) $29.7$", ms_notes=r"In (a), the implicit differentiation must be seen. In (f), use the left branch, because the region is bounded by the $y$-axis.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
