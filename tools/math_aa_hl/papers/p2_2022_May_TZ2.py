from common import *
A = dict(year=2022, session="May", paper="P2", tz="TZ2", section="A", calculator=True)
B = dict(year=2022, session="May", paper="P2", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2022-May-P2-TZ2_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.4", difficulty="Easy", pdf_page=4, secondary=["SL 3.2"], diagrams=[D + "4.png"],
 statement=r"The diagram shows a circle with centre $\mathrm O$ and radius $5$ metres. Points $\mathrm A$ and $\mathrm B$ lie on the circle and $\mathrm A\hat{\mathrm O}\mathrm B=1.9$ radians. The shaded sector is the major sector $\mathrm{AOB}$.",
 parts=[P("(a)", 3, r"Find the length of the chord $[\mathrm{AB}]$."),
        P("(b)", 3, r"Find the area of the shaded sector.")],
 steps=[
  step("(a)", r"Cosine rule", ["(M1)", "(A1)", "A1"], r"$\mathrm{AB}^2=5^2+5^2-2(5)(5)\cos1.9$, so $\mathrm{AB}=8.13$ m."),
  step("(b)", r"Reflex angle", ["(M1)"], r"The reflex angle is $2\pi-1.9=4.3831\ldots$"),
  step("(b)", r"Sector area", ["(A1)", "A1"], r"$\tfrac12(5^2)(4.3831\ldots)=54.8\text{ m}^2$"),
 ],
 final=r"(a) $8.13$ m; (b) $54.8\text{ m}^2$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 5.10", difficulty="Easy", pdf_page=5,
 statement=r"The derivative of a function $g$ is given by $g'(x)=3x^2+5\mathrm e^x$, where $x\in\mathbb R$. The graph of $g$ passes through the point $(0,4)$." "\n\n" r"Find $g(x)$.",
 parts=[P("", 5, r"Find $g(x)$.")],
 steps=[
  step("", r"Integrate", ["(M1)", "(A1)", "(A1)"], r"$g(x)=\displaystyle\int(3x^2+5\mathrm e^x)\,\mathrm dx=x^3+5\mathrm e^x+C$"),
  step("", r"Use the point $(0,4)$", ["(M1)", "A1"], r"$4=0+5+C$, so $C=-1$ and $g(x)=x^3+5\mathrm e^x-1$."),
 ],
 final=r"$g(x)=x^3+5\mathrm e^x-1$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=6, subtopic="SL 4.11", difficulty="Medium", pdf_page=6, secondary=["SL 4.6"],
 statement=r"Events $A$ and $B$ are independent and $\mathrm P(A)=3\,\mathrm P(B)$. Given that $\mathrm P(A\cup B)=0.68$, find $\mathrm P(B)$.",
 parts=[P("", 6, r"Find $\mathrm P(B)$.")],
 steps=[
  step("", r"Addition rule with independence", ["(M1)", "(M1)"], r"$\mathrm P(A\cup B)=\mathrm P(A)+\mathrm P(B)-\mathrm P(A)\mathrm P(B)=0.68$"),
  step("", r"Substitute $\mathrm P(A)=3\,\mathrm P(B)$", ["(M1)", "(A1)"], r"Let $p=\mathrm P(B)$: $3p+p-3p^2=0.68$, so $3p^2-4p+0.68=0$."),
  step("", r"Solve and reject", ["(M1)", "A1"], r"$p=0.2$ or $p=\dfrac{17}{15}$. A probability cannot exceed $1$, so $\mathrm P(B)=0.2$."),
 ],
 final=r"$\mathrm P(B)=0.2$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 4.2", difficulty="Easy", pdf_page=7, secondary=["SL 4.1"], diagrams=[D + "7.png"],
 statement=r"A random sample of nine adults was selected to see whether sleeping well affected their reaction times to a visual stimulus. Each adult's reaction time was measured twice." "\n\n" r"The first measurement was taken on a morning after the adult had slept well. The second measurement was taken on a morning after the same adult had not slept well. The box and whisker diagrams for the reaction times, in seconds, are shown. The white box is the first reaction time (slept well); the grey box is the second reaction time (not slept well).",
 parts=[P("(a)", 1, r"Considering the box and whisker diagram for the reaction times after sleeping well, state the median reaction time after sleeping well."),
        P("(b)", 3, r"Verify that the measurement of $0.46$ seconds is not an outlier."),
        P("(c)", 1, r"State why it appears that the mean reaction time is greater than the median reaction time."),
        P("(d)", 1, r"Now consider the two box and whisker diagrams. Comment on whether these diagrams provide any evidence that might suggest that not sleeping well causes an increase in reaction time.")],
 steps=[
  step("(a)", r"Read the median", ["A1"], r"$0.28$ s"),
  step("(b)", r"Upper fence", ["A1", "M1", "R1"], r"$\mathrm{IQR}=0.35-0.27=0.08$. Upper fence $=0.35+1.5(0.08)=0.47$. Since $0.46<0.47$, the value $0.46$ is not an outlier."),
  step("(c)", r"Skew", ["R1"], r"The median is much closer to the lower quartile and the upper whisker is long, so the data are positively skewed. This pulls the mean above the median."),
  step("(d)", r"Compare the distributions", ["R1"], r"The \"not slept well\" distribution is centred at higher reaction times (its median is about $0.35$ compared with $0.28$). This suggests reaction times may increase, although such a small sample cannot prove causation."),
 ],
 final=r"(a) $0.28$ s; (b) upper fence $0.47>0.46$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 5.9", difficulty="Medium", pdf_page=9,
 statement=r"A particle moves in a straight line such that its velocity, $v\text{ m s}^{-1}$, at time $t$ seconds is given by $v=\dfrac{(t^2+1)\cos t}{4}$, $0\le t\le3$.",
 parts=[P("(a)", 2, r"Determine when the particle changes its direction of motion."),
        P("(b)", 3, r"Find the times when the particle's acceleration is $-1.9\text{ m s}^{-2}$."),
        P("(c)", 2, r"Find the particle's acceleration when its speed is at its greatest.")],
 steps=[
  step("(a)", r"$v=0$", ["(M1)", "A1"], r"$\cos t=0$, so $t=\dfrac{\pi}{2}\ (1.57)$ s."),
  step("(b)", r"Solve $v'(t)=-1.9$", ["(M1)", "A1", "A1"], r"$a=v'(t)=\dfrac{2t\cos t-(t^2+1)\sin t}{4}=-1.9$, which gives $t=2.26$ s and $t=2.96$ s.", gdc=r"Graph the numerical derivative of $v$ and the line $y=-1.9$, and find the intersections."),
  step("(c)", r"Greatest speed at the endpoint", ["(A1)", "A1"], r"$|v|$ is greatest at $t=3$ ($|v|=2.47$). There, $a=v'(3)=-1.84\text{ m s}^{-2}$."),
 ],
 final=r"(a) $t=\frac{\pi}{2}$; (b) $2.26$ s, $2.96$ s; (c) $-1.84\text{ m s}^{-2}$", ms_notes=r"Speed is $|v|$. Check both endpoints as well as any turning points of $|v|$.")

Q6 = problem(**A, qnum=6, marks=5, subtopic="AHL 5.16", difficulty="Hard", pdf_page=10, diagrams=[D + "10.png"],
 statement=r"The diagram shows the curve $\dfrac{x^2}{36}+\dfrac{(y-4)^2}{16}=1$, where $h\le y\le4$." "\n\n" r"The curve from point $\mathrm Q$ to point $\mathrm B$ is rotated $360^\circ$ about the $y$-axis to form the interior surface of a bowl. The rectangle $\mathrm{OPQR}$, of height $h$ cm, is rotated $360^\circ$ about the $y$-axis to form a solid base. The bowl is assumed to have negligible thickness." "\n\n" r"Given that the interior volume of the bowl is to be $285\text{ cm}^3$, determine the height of the base.",
 parts=[P("", 5, r"Determine the height of the base, $h$.")],
 steps=[
  step("", r"Express $x^2$ in terms of $y$", ["(M1)"], r"$x^2=36\left(1-\dfrac{(y-4)^2}{16}\right)$"),
  step("", r"Volume about the $y$-axis", ["(A1)"], r"$V=\pi\displaystyle\int_h^4 36\left(1-\frac{(y-4)^2}{16}\right)\mathrm dy$"),
  step("", r"Solve $V=285$", ["(M1)", "A2"], r"$\pi\displaystyle\int_h^4 36\left(1-\frac{(y-4)^2}{16}\right)\mathrm dy=285$ gives $h=0.793$ cm.", gdc=r"Define the integral as a function of $h$ and use the solver, or graph it against $y=285$."),
 ],
 final=r"$h=0.793$ cm", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=8, subtopic="AHL 5.13", difficulty="Hard", pdf_page=11, secondary=["AHL 3.9", "SL 5.6"],
 statement=r"Consider $\displaystyle\lim_{x\to0}\frac{\arctan(\cos x)-k}{x^2}$, where $k\in\mathbb R$.",
 parts=[P("(a)", 2, r"Show that a finite limit only exists for $k=\dfrac{\pi}{4}$."),
        P("(b)", 6, r"Using l'Hôpital's rule, show algebraically that the value of the limit is $-\dfrac14$.")],
 steps=[
  step("(a)", r"Indeterminate form needed", ["M1", "A1"], r"The denominator tends to $0$, so for a finite limit the numerator must also tend to $0$: $\arctan(\cos0)-k=\arctan1-k=0$. So $k=\dfrac{\pi}{4}$."),
  step("(b)", r"First application", ["M1", "A1"], r"$\displaystyle\lim_{x\to0}\frac{\arctan(\cos x)-\frac{\pi}{4}}{x^2}=\lim_{x\to0}\frac{\frac{-\sin x}{1+\cos^2x}}{2x}$, which is still of the form $\frac00$."),
  step("(b)", r"Second application", ["M1", "A1"], r"$=\displaystyle\lim_{x\to0}\frac{\frac{-\cos x(1+\cos^2x)-2\sin^2x\cos x}{(1+\cos^2x)^2}}{2}$"),
  step("(b)", r"Evaluate", ["M1", "A1"], r"At $x=0$: $\dfrac{\frac{-1(2)-0}{4}}{2}=\dfrac{-1/2}{2}=-\dfrac14$"),
 ],
 final=r"(a) $k=\frac{\pi}{4}$; (b) $-\frac14$", ms_notes=r"Alternatively, after the first application write $\dfrac{-\sin x}{2x(1+\cos^2x)}$ and use $\lim\frac{\sin x}{x}=1$: the result is $-\frac12\cdot\frac12=-\frac14$.")

Q8 = problem(**A, qnum=8, marks=7, subtopic="SL 4.9", difficulty="Hard", pdf_page=12, secondary=["SL 4.8", "SL 4.6"],
 statement=r"Rachel and Sophia are competing in a javelin-throwing competition. The distances, $R$ metres, thrown by Rachel can be modelled by a normal distribution with mean $56.5$ and standard deviation $3$. The distances, $S$ metres, thrown by Sophia can be modelled by a normal distribution with mean $57.5$ and standard deviation $1.8$." "\n\n" r"In the first round of competition, each competitor must have five throws. To qualify for the next round, a competitor must record at least one throw of $60$ metres or greater in the first round." "\n\n" r"Find the probability that only one of Rachel or Sophia qualifies for the next round of competition.",
 parts=[P("", 7, r"Find the probability that only one of Rachel or Sophia qualifies.")],
 steps=[
  step("", r"Single-throw probabilities", ["(A1)", "(A1)"], r"$\mathrm P(R\ge60)=0.1216\ldots$ and $\mathrm P(S\ge60)=0.0824\ldots$"),
  step("", r"Binomial over five throws", ["(M1)", "(A1)", "(A1)"], r"$\mathrm P(\text{Rachel qualifies})=1-(1-0.1216\ldots)^5=0.4772\ldots$ and $\mathrm P(\text{Sophia qualifies})=1-(1-0.0824\ldots)^5=0.3495\ldots$"),
  step("", r"Exactly one qualifies", ["(M1)", "A1"], r"$0.4772\ldots\times0.6504\ldots+0.3495\ldots\times0.5227\ldots=0.493$"),
 ],
 final=r"$0.493$", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=4, subtopic="AHL 1.10", difficulty="Medium", pdf_page=13,
 statement=r"Consider the set of six-digit positive integers that can be formed from the digits $0,1,2,3,4,5,6,7,8$ and $9$." "\n\n" r"Find the total number of six-digit positive integers that can be formed such that",
 parts=[P("(a)", 2, r"the digits are distinct;"),
        P("(b)", 2, r"the digits are distinct and are in increasing order.")],
 steps=[
  step("(a)", r"First digit non-zero", ["(M1)", "A1"], r"$9\times9\times8\times7\times6\times5=136\,080$"),
  step("(b)", r"Choose a subset", ["(M1)", "A1"], r"$0$ cannot appear: in increasing order it would be the leading digit. Each choice of $6$ digits from $\{1,\ldots,9\}$ gives exactly one number, so the count is $\binom96=84$."),
 ],
 final=r"(a) $136\,080$; (b) $84$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=15, subtopic="SL 3.8", difficulty="Medium", pdf_page=14, secondary=["SL 5.3", "SL 2.10"],
 statement=r"A scientist conducted a nine-week experiment on two plants, $A$ and $B$, of the same species. He wanted to determine the effect of using a new plant fertilizer. Plant $A$ was given fertilizer regularly, while Plant $B$ was not." "\n\n" r"The height of Plant $A$, $h_A$ cm, at time $t$ weeks can be modelled by $h_A(t)=\sin(2t+6)+9t+27$, where $0\le t\le9$." "\n\n" r"The height of Plant $B$, $h_B$ cm, at time $t$ weeks can be modelled by $h_B(t)=8t+32$, where $0\le t\le9$.",
 parts=[P("(a)", 3, r"Use the scientist's models to find the initial height of (i) Plant $B$; (ii) Plant $A$, correct to three significant figures."),
        P("(b)", 3, r"Find the values of $t$ when $h_A(t)=h_B(t)$."),
        P("(c)", 3, r"For $t>6$, prove that Plant $A$ was always taller than Plant $B$."),
        P("(d)", 6, r"For $0\le t\le9$, find the total amount of time when the rate of growth of Plant $B$ was greater than the rate of growth of Plant $A$.")],
 steps=[
  step("(a)", r"Substitute $t=0$", ["A1", "(M1)", "A1"], r"$h_B(0)=32$ cm and $h_A(0)=\sin6+27=26.7$ cm"),
  step("(b)", r"Solve", ["(M1)", "A1", "A1"], r"$t=4.01,\ 4.70,\ 5.88$ weeks", gdc=r"Graph $h_A-h_B$ and find the zeros. Use radian mode."),
  step("(c)", r"Difference", ["A1", "R1", "R1"], r"$h_A-h_B=\sin(2t+6)+t-5$. For $t>6$, $t-5>1$, and $\sin(2t+6)\ge-1$. So $h_A-h_B>0$, and Plant $A$ is taller."),
  step("(d)", r"Compare growth rates", ["(M1)", "(M1)"], r"$h_A'(t)=2\cos(2t+6)+9$ and $h_B'(t)=8$. We need $2\cos(2t+6)+9<8$, that is $\cos(2t+6)<-\dfrac12$."),
  step("(d)", r"Intervals", ["A1", "A1"], r"$1.18879<t<2.23598$, $4.33038<t<5.37758$, $7.47197<t<8.51917$"),
  step("(d)", r"Total time", ["(M1)", "A1"], r"Each interval has length $\dfrac{\pi}{3}$, so the total is $3\times\dfrac{\pi}{3}=\pi\approx3.14$ weeks."),
 ],
 final=r"(a) $32$ cm, $26.7$ cm; (b) $4.01,4.70,5.88$; (d) $\pi\approx3.14$ weeks", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="AHL 3.14", difficulty="Medium", pdf_page=15, secondary=["AHL 3.13", "AHL 3.15"],
 statement=r"Two airplanes, $A$ and $B$, have position vectors with respect to an origin $O$ given by $\boldsymbol r_A=\begin{pmatrix}19\\-1\\1\end{pmatrix}+t\begin{pmatrix}-6\\2\\4\end{pmatrix}$ and $\boldsymbol r_B=\begin{pmatrix}1\\0\\12\end{pmatrix}+t\begin{pmatrix}4\\2\\-2\end{pmatrix}$, where $t$ represents the time in minutes and $0\le t\le2.5$." "\n\n" r"Entries in each column vector give the displacement east of $O$, the displacement north of $O$ and the distance above sea level, all measured in kilometres." "\n\n" r"The two airplanes' lines of flight cross at point $P$. Let $D(t)$ represent the distance between airplane $A$ and airplane $B$ for $0\le t\le2.5$.",
 parts=[P("(a)", 2, r"Find the three-figure bearing on which airplane $B$ is travelling."),
        P("(b)", 2, r"Show that airplane $A$ travels at a greater speed than airplane $B$."),
        P("(c)", 4, r"Find the acute angle between the two airplanes' lines of flight. Give your answer in degrees."),
        P("(d)", 7, r"(i) Find the coordinates of $P$. (ii) Determine the length of time between the first airplane arriving at $P$ and the second airplane arriving at $P$."),
        P("(e)", 5, r"Find the minimum value of $D(t)$.")],
 steps=[
  step("(a)", r"Horizontal direction", ["(M1)", "A1"], r"$B$ moves $4$ east and $2$ north per minute, so the bearing is $\arctan\dfrac42=63.4^\circ$, which is $063^\circ$."),
  step("(b)", r"Speeds", ["(M1)", "A1"], r"$|\boldsymbol v_A|=\sqrt{36+4+16}=\sqrt{56}=7.48$ and $|\boldsymbol v_B|=\sqrt{16+4+4}=\sqrt{24}=4.90$ (km min$^{-1}$). So $A$ is faster."),
  step("(c)", r"Angle between the direction vectors", ["(M1)", "(A1)"], r"$\cos\theta=\dfrac{-24+4-8}{\sqrt{56}\sqrt{24}}=-\dfrac{28}{\sqrt{1344}}=-0.7637\ldots$"),
  step("(c)", r"Acute angle", ["(M1)", "A1"], r"$\theta=139.8^\circ$, so the acute angle is $180^\circ-139.8^\circ=40.2^\circ$."),
  step("(d)", r"(i) Equate the lines with different parameters", ["(M1)", "A1"], r"$19-6t_1=1+4t_2$, $-1+2t_1=2t_2$, $1+4t_1=12-2t_2$"),
  step("(d)", r"(i) Solve", ["(M1)", "A1", "(M1)", "A1"], r"$t_1=2$ and $t_2=\dfrac32$, which gives $P(7,\,3,\,9)$."),
  step("(d)", r"(ii) Time difference", ["A1"], r"$t_1-t_2=2-1.5=0.5$ minutes ($30$ s)"),
  step("(e)", r"Relative position", ["(M1)", "A1"], r"$\boldsymbol r_B-\boldsymbol r_A=\begin{pmatrix}-18\\1\\11\end{pmatrix}+t\begin{pmatrix}10\\0\\-6\end{pmatrix}$, so $D(t)=\sqrt{(10t-18)^2+1+(11-6t)^2}$."),
  step("(e)", r"Minimise", ["(M1)", "(A1)", "A1"], r"$D'(t)=0$ at $t=\dfrac{123}{68}=1.8088\ldots$, which gives $D_{\min}=\sqrt{\dfrac{35}{34}}\approx1.01$ km.", gdc=r"Graph $D(t)$ on $0\le t\le2.5$ and use the minimum function."),
 ],
 final=r"(a) $063^\circ$; (c) $40.2^\circ$; (d) $P(7,3,9)$, $0.5$ min; (e) $1.01$ km", ms_notes=r"In (d), the two lines meet at $P$, but the airplanes reach $P$ at different times. Use separate parameters $t_1$ and $t_2$.")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 5.17", difficulty="Hard", pdf_page=16, secondary=["AHL 1.11", "SL 5.7", "SL 5.8"],
 statement=r"The population, $P$, of a particular species of marsupial on a small remote island can be modelled by the logistic differential equation $\dfrac{\mathrm dP}{\mathrm dt}=kP\left(1-\dfrac PN\right)$, where $t$ is the time measured in years and $k$, $N$ are positive constants." "\n\n" r"The constant $N$ represents the maximum population of this species of marsupial that the island can sustain indefinitely. Let $P_0$ be the initial population of marsupials." "\n\n" r"After $10$ years, the population of marsupials is $3P_0$. It is known that $N=4P_0$.",
 parts=[P("(a)", 1, r"In the context of the population model, interpret the meaning of $\dfrac{\mathrm dP}{\mathrm dt}$."),
        P("(b)", 4, r"Show that $\dfrac{\mathrm d^2P}{\mathrm dt^2}=k^2P\left(1-\dfrac PN\right)\left(1-\dfrac{2P}{N}\right)$."),
        P("(c)", 5, r"Hence show that the population of marsupials will increase at its maximum rate when $P=\dfrac N2$. Justify your answer."),
        P("(d)", 2, r"Hence determine the maximum value of $\dfrac{\mathrm dP}{\mathrm dt}$ in terms of $k$ and $N$."),
        P("(e)", 7, r"By solving the logistic differential equation, show that its solution can be expressed in the form $kt=\ln\left(\dfrac{P}{P_0}\left(\dfrac{N-P_0}{N-P}\right)\right)$."),
        P("(f)", 2, r"Find the value of $k$ for this population model.")],
 steps=[
  step("(a)", r"Interpretation", ["R1"], r"The rate of change (growth rate) of the marsupial population with respect to time."),
  step("(b)", r"Differentiate with respect to $t$", ["M1", "A1"], r"$\dfrac{\mathrm dP}{\mathrm dt}=kP-\dfrac{kP^2}{N}$, so $\dfrac{\mathrm d^2P}{\mathrm dt^2}=k\dfrac{\mathrm dP}{\mathrm dt}-\dfrac{2kP}{N}\dfrac{\mathrm dP}{\mathrm dt}$"),
  step("(b)", r"Factorise", ["A1", "AG"], r"$=k\dfrac{\mathrm dP}{\mathrm dt}\left(1-\dfrac{2P}{N}\right)=k^2P\left(1-\dfrac PN\right)\left(1-\dfrac{2P}{N}\right)$"),
  step("(c)", r"Solve $\dfrac{\mathrm d^2P}{\mathrm dt^2}=0$", ["M1", "A1"], r"$P=0,\ \dfrac N2,\ N$. Only $P=\dfrac N2$ gives a non-zero growth rate."),
  step("(c)", r"Justify the maximum", ["R1", "R1", "A1"], r"For $0<P<\frac N2$, $\frac{\mathrm d^2P}{\mathrm dt^2}>0$; for $\frac N2<P<N$, $\frac{\mathrm d^2P}{\mathrm dt^2}<0$. So $\frac{\mathrm dP}{\mathrm dt}$ has a local maximum at $P=\frac N2$. (Equivalently, $\frac{\mathrm dP}{\mathrm dt}$ is a downward quadratic in $P$ with vertex at $\frac N2$.)"),
  step("(d)", r"Substitute $P=\frac N2$", ["M1", "A1"], r"$\dfrac{\mathrm dP}{\mathrm dt}=k\cdot\dfrac N2\left(1-\dfrac12\right)=\dfrac{kN}{4}$"),
  step("(e)", r"Separate and use partial fractions", ["M1", "M1", "A1"], r"$\displaystyle\int\frac{N}{P(N-P)}\mathrm dP=\int k\,\mathrm dt$, where $\dfrac{N}{P(N-P)}=\dfrac1P+\dfrac{1}{N-P}$."),
  step("(e)", r"Integrate", ["A1"], r"$\ln P-\ln(N-P)=kt+C$"),
  step("(e)", r"Initial condition", ["M1", "A1", "A1"], r"At $t=0$, $C=\ln P_0-\ln(N-P_0)$. So $kt=\ln\dfrac{P}{N-P}-\ln\dfrac{P_0}{N-P_0}=\ln\left(\dfrac{P}{P_0}\cdot\dfrac{N-P_0}{N-P}\right)$."),
  step("(f)", r"Substitute", ["M1", "A1"], r"$10k=\ln\left(3\cdot\dfrac{3P_0}{P_0}\right)=\ln9$, so $k=\dfrac{\ln9}{10}=\dfrac{\ln3}{5}\approx0.220$."),
 ],
 final=r"(d) $\frac{kN}{4}$; (f) $k=\frac{\ln 3}{5}\approx0.220$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
