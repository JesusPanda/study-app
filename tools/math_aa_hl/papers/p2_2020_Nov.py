from common import *
A = dict(year=2020, session="Nov", paper="P2", tz="", section="A", calculator=True)
B = dict(year=2020, session="Nov", paper="P2", tz="", section="B", calculator=True)
D1 = "assets/pages/math-aa/2020-Nov-P2_p3.png"
D3 = "assets/pages/math-aa/2020-Nov-P2_p5.png"

Q1 = problem(**A, qnum=1, marks=5, subtopic="SL 3.4", difficulty="Easy", pdf_page=3, secondary=["SL 3.2"], diagrams=[D1],
 statement=r"The diagram shows a sector $\mathrm{OAB}$ of radius $15\text{ cm}$. The length of the chord $[\mathrm{AB}]$ is $11\text{ cm}$. The shaded region lies between the chord $[\mathrm{AB}]$ and the arc $\mathrm{AB}$." "\n\n" r"Find the area of the shaded region.",
 parts=[P("", 5, r"Find the area of the shaded region.")],
 steps=[
  step("", r"Find angle $\hat{\mathrm{A}}\mathrm{O}\mathrm{B}$", ["(M1)", "A1"], r"Half the chord gives a right-angled triangle: $\sin\frac{\theta}{2}=\dfrac{5.5}{15}$, so $\theta=2\arcsin\dfrac{5.5}{15}=0.750847\ldots$ (about $43.0^\circ$). The cosine rule $11^2=15^2+15^2-2(15)(15)\cos\theta$ gives the same angle."),
  step("", r"Segment = sector $-$ triangle", ["(M1)", "(A1)"], r"$\text{Area}=\tfrac12 r^2(\theta-\sin\theta)=\tfrac12(15^2)(0.750847\ldots-\sin 0.750847\ldots)$", gdc=r"Store $\theta$ in memory so you do not round it before the final step."),
  step("", r"Evaluate", ["A1"], r"$\text{Area}=7.72\text{ cm}^2$"),
 ],
 final=r"$7.72\text{ cm}^2$", ms_notes=r"Your calculator must be in radian mode for $\tfrac12 r^2(\theta-\sin\theta)$.")

Q2 = problem(**A, qnum=2, marks=4, subtopic="SL 4.7", difficulty="Easy", pdf_page=4,
 statement=r"Jenna is a keen book reader. The number of books she reads in one week can be modelled by a Poisson distribution with mean $2.6$." "\n\n" r"Determine the expected number of weeks in one year of $52$ weeks during which Jenna reads at least four books.",
 parts=[P("", 4, r"Determine the expected number of weeks, out of $52$, in which Jenna reads at least four books.")],
 steps=[
  step("", r"Probability of at least four books in a week", ["(M1)", "(A1)"], r"$X\sim\mathrm{Po}(2.6)$, so $\mathrm P(X\ge 4)=1-\mathrm P(X\le 3)=0.263998\ldots$", gdc=r"Use the Poisson cumulative distribution function: $1-\text{poissoncdf}(2.6,\,0,\,3)$."),
  step("", r"Expected number of weeks", ["(M1)", "A1"], r"$52\times 0.263998\ldots=13.7$ weeks"),
 ],
 final=r"$13.7$ weeks", ms_notes=r"The Poisson distribution was on the pre-2021 syllabus and is no longer in AA HL. Here it is treated as a discrete distribution with a given probability formula.")

Q3 = problem(**A, qnum=3, marks=8, subtopic="SL 3.7", difficulty="Medium", pdf_page=5, secondary=["SL 5.11"], diagrams=[D3],
 statement=r"The diagram shows part of the graph of $y=p+q\sin(rx)$. The graph has a local maximum point at $\left(-\dfrac{9\pi}{4},\,5\right)$ and a local minimum point at $\left(-\dfrac{3\pi}{4},\,-1\right)$. A region below the $x$-axis, around the minimum point, is shaded.",
 parts=[P("(a)", 4, r"Determine the values of $p$, $q$ and $r$."), P("(b)", 4, r"Hence find the area of the shaded region.")],
 steps=[
  step("(a)", r"Principal axis and amplitude", ["A1", "A1"], r"$p=\dfrac{5+(-1)}{2}=2$ and $q=\dfrac{5-(-1)}{2}=3$"),
  step("(a)", r"Period", ["(M1)", "A1"], r"From the maximum to the next minimum is half a period: $-\frac{3\pi}{4}-\left(-\frac{9\pi}{4}\right)=\frac{3\pi}{2}$, so the period is $3\pi$. Then $\dfrac{2\pi}{r}=3\pi$, which gives $r=\dfrac23$. So $y=2+3\sin\left(\dfrac{2x}{3}\right)$."),
  step("(b)", r"Find the roots that bound the region", ["(A1)"], r"Solve $2+3\sin\left(\frac{2x}{3}\right)=0$ near $x=-\frac{3\pi}{4}$: $x=-3.617797\ldots$ and $x=-1.094592\ldots$", gdc=r"Graph the function and use the zero function on each side of the minimum."),
  step("(b)", r"Integrate", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int_{-3.6178}^{-1.0946}\left(2+3\sin\frac{2x}{3}\right)\mathrm dx=-1.66179\ldots$, so the area is $1.66$ units$^2$."),
 ],
 final=r"(a) $p=2,\ q=3,\ r=\dfrac23$; (b) $1.66$", ms_notes=r"The integral is negative because the region lies below the $x$-axis. Give the area as a positive value.")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 1.9", difficulty="Medium", pdf_page=7, secondary=["AHL 1.10"],
 statement=r"Find the term independent of $x$ in the expansion of $\dfrac{1}{x^3}\left(\dfrac{1}{3x^2}-\dfrac{x}{2}\right)^9$.",
 parts=[P("", 6, r"Find the term independent of $x$.")],
 steps=[
  step("", r"General term", ["(M1)", "(A1)"], r"A general term of $\left(\frac{1}{3x^2}-\frac{x}{2}\right)^9$ is $\binom{9}{r}\left(\frac{1}{3x^2}\right)^{9-r}\left(-\frac{x}{2}\right)^{r}$, which has power $x^{3r-18}$."),
  step("", r"Find the powers needed", ["(M1)", "(A1)"], r"Multiplying by $x^{-3}$ gives $x^{3r-21}$. For this to equal $x^0$ we need $r=7$, so the powers of the two terms are $2$ and $7$."),
  step("", r"Constant term", ["(M1)", "A1"], r"$\binom{9}{2}\left(\frac13\right)^2\left(-\frac12\right)^7=36\cdot\frac19\cdot\left(-\frac{1}{128}\right)=-\dfrac{1}{32}$"),
 ],
 final=r"$-\dfrac{1}{32}\ (=-0.03125)$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=7, subtopic="SL 4.8", difficulty="Medium", pdf_page=8,
 statement=r"A survey of British holidaymakers found that $15\%$ of those surveyed took a holiday in the Lake District in 2019.",
 parts=[P("(a)", 4, r"A random sample of $16$ British holidaymakers was taken. The number of people in the sample who took a holiday in the Lake District in 2019 can be modelled by a binomial distribution. (i) State two assumptions made in order for this model to be valid. (ii) Find the probability that at least three people in the sample took a holiday in the Lake District in 2019."),
        P("(b)", 3, r"A random sample of $n$ British holidaymakers is taken. Find the least value of $n$ for which the probability that at least one of them took a holiday in the Lake District in 2019 is greater than $0.999$.")],
 steps=[
  step("(a)", r"(i) Assumptions", ["R1", "R1"], r"People's holidays are independent of each other, and the probability stays constant at $0.15$ for each person."),
  step("(a)", r"(ii) Binomial probability", ["(M1)", "A1"], r"$X\sim\mathrm B(16,0.15)$, so $\mathrm P(X\ge3)=1-\mathrm P(X\le2)=0.439$", gdc=r"Use $1-\text{binomcdf}(16,\,0.15,\,2)$."),
  step("(b)", r"Set up the inequality", ["(A1)"], r"$1-0.85^n>0.999$, which is the same as $0.85^n<0.001$"),
  step("(b)", r"Solve", ["(M1)", "A1"], r"$n>\dfrac{\ln 0.001}{\ln 0.85}=42.50\ldots$, so the least possible $n$ is $43$."),
 ],
 final=r"(a)(ii) $0.439$; (b) $n=43$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=7, subtopic="AHL 1.15", difficulty="Hard", pdf_page=9, secondary=["AHL 5.12"],
 statement=r"Use mathematical induction to prove that $\dfrac{\mathrm d^n}{\mathrm dx^n}\left(x\mathrm e^{px}\right)=p^{\,n-1}(px+n)\mathrm e^{px}$ for $n\in\mathbb Z^+$ and $p\in\mathbb Q$.",
 parts=[P("", 7, r"Prove the result by mathematical induction.")],
 steps=[
  step("", r"Base case $n=1$", ["A1"], r"$\text{LHS}=\dfrac{\mathrm d}{\mathrm dx}(x\mathrm e^{px})=px\mathrm e^{px}+\mathrm e^{px}=(px+1)\mathrm e^{px}$ and $\text{RHS}=p^0(px+1)\mathrm e^{px}$. They are equal, so the result is true for $n=1$."),
  step("", r"Inductive assumption", ["M1"], r"Assume the result is true for $n=k$: $\dfrac{\mathrm d^k}{\mathrm dx^k}(x\mathrm e^{px})=p^{k-1}(px+k)\mathrm e^{px}$"),
  step("", r"Differentiate once more", ["M1", "A1"], r"$\dfrac{\mathrm d^{k+1}}{\mathrm dx^{k+1}}(x\mathrm e^{px})=\dfrac{\mathrm d}{\mathrm dx}\left[p^{k-1}(px+k)\mathrm e^{px}\right]=p^{k-1}(px+k)p\mathrm e^{px}+p^{k-1}\cdot p\,\mathrm e^{px}$"),
  step("", r"Simplify to the $n=k+1$ form", ["A1", "A1"], r"$=p^k(px+k)\mathrm e^{px}+p^k\mathrm e^{px}=p^k(px+k+1)\mathrm e^{px}=p^{(k+1)-1}\big(px+(k+1)\big)\mathrm e^{px}$"),
  step("", r"Conclusion", ["R1"], r"The result is true for $n=1$, and if it is true for $n=k$ then it is true for $n=k+1$. So, by mathematical induction, it is true for all $n\in\mathbb Z^+$."),
 ],
 final=r"Proof by induction", ms_notes=r"The assumption must be stated as an assumption (\"assume true for $n=k$\"). The final R1 is only awarded if at least four of the earlier marks have been awarded.")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 1.10", difficulty="Medium", pdf_page=10,
 statement=r"At a gathering of $12$ teachers, seven are male and five are female. A group of five of these teachers go out for a meal together. Determine the possible number of groups in each of the following situations.",
 parts=[P("(a)", 4, r"There are more males than females in the group."),
        P("(b)", 3, r"Two of the teachers, Gary and Gerwyn, refuse to go out for a meal together.")],
 steps=[
  step("(a)", r"Identify the cases", ["(M1)"], r"More males than females means $5M\,0F$, $4M\,1F$ or $3M\,2F$."),
  step("(a)", r"Count each case", ["(A1)", "(A1)", "A1"], r"$\binom75+\binom74\binom51+\binom73\binom52=21+175+350=546$"),
  step("(b)", r"Split by who goes", ["(M1)", "(A1)"], r"The groups are: Gary goes without Gerwyn, Gerwyn goes without Gary, or neither goes. That gives $\binom{10}{4}+\binom{10}{4}+\binom{10}{5}=210+210+252$."),
  step("(b)", r"Total", ["A1"], r"$672$. Alternatively, subtract the groups with both from all groups: $\binom{12}{5}-\binom{10}{3}=792-120=672$."),
 ],
 final=r"(a) $546$; (b) $672$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 5.14", difficulty="Medium", pdf_page=11, secondary=["SL 5.6"],
 statement=r"A small bead is free to move along a smooth wire in the shape of the curve $y=\dfrac{10}{3-2\mathrm e^{-0.5x}}$, $x\ge0$, where $x$ and $y$ are in metres.",
 parts=[P("(a)", 3, r"Find $\dfrac{\mathrm dy}{\mathrm dx}$."),
        P("(b)", 3, r"When $x=4$, $\dfrac{\mathrm dy}{\mathrm dt}=-0.1\text{ m s}^{-1}$. Find $\dfrac{\mathrm dx}{\mathrm dt}$ at this point.")],
 steps=[
  step("(a)", r"Chain rule", ["(M1)", "A1", "A1"], r"$y=10\left(3-2\mathrm e^{-0.5x}\right)^{-1}$, so $\dfrac{\mathrm dy}{\mathrm dx}=-10\left(3-2\mathrm e^{-0.5x}\right)^{-2}\cdot\mathrm e^{-0.5x}=\dfrac{-10\mathrm e^{-0.5x}}{\left(3-2\mathrm e^{-0.5x}\right)^2}$"),
  step("(b)", r"Related rates", ["(M1)", "(A1)"], r"$\dfrac{\mathrm dy}{\mathrm dt}=\dfrac{\mathrm dy}{\mathrm dx}\cdot\dfrac{\mathrm dx}{\mathrm dt}$. At $x=4$, $\dfrac{\mathrm dy}{\mathrm dx}=\dfrac{-10\mathrm e^{-2}}{(3-2\mathrm e^{-2})^2}=-0.181676\ldots$", gdc=r"Use the numerical derivative at $x=4$ to check this value."),
  step("(b)", r"Solve", ["A1"], r"$\dfrac{\mathrm dx}{\mathrm dt}=\dfrac{-0.1}{-0.181676\ldots}=0.550\text{ m s}^{-1}$"),
 ],
 final=r"(a) $\dfrac{-10\mathrm e^{-0.5x}}{(3-2\mathrm e^{-0.5x})^2}$; (b) $0.550\text{ m s}^{-1}$", ms_notes=r"")

Q9 = problem(**B, qnum=9, marks=14, subtopic="SL 4.9", difficulty="Medium", pdf_page=12, secondary=["SL 4.11", "SL 4.8"],
 statement=r"The weights of coffee packets, $X$ grams, are normally distributed with $X\sim\mathrm N(102,\,8^2)$.",
 parts=[P("(a)", 2, r"Find the probability that a randomly chosen packet weighs less than $100$ g."),
        P("(b)", 2, r"Given that $\mathrm P(X>w)=0.444$, find $w$."),
        P("(c)", 3, r"A packet is known to weigh more than $105$ g. Find the probability that it weighs more than $110$ g."),
        P("(d)", 3, r"Out of $500$ packets, find the expected number whose weight is within $1.5$ standard deviations of the mean."),
        P("(e)", 4, r"A batch of $80$ packets is chosen at random. Find the probability that at least $20$ of them weigh less than $95$ g.")],
 steps=[
  step("(a)", r"Normal probability", ["(M1)", "A1"], r"$\mathrm P(X<100)=0.401$", gdc=r"Use normalcdf with lower bound $-10^{99}$, upper bound $100$, $\mu=102$, $\sigma=8$."),
  step("(b)", r"Inverse normal", ["(M1)", "A1"], r"$\mathrm P(X<w)=0.556$, so $w=103\text{ g}$ ($103.13\ldots$)", gdc=r"Use invNorm with area $0.556$, or the right tail of $0.444$ if your calculator allows it."),
  step("(c)", r"Conditional probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(X>110\mid X>105)=\dfrac{\mathrm P(X>110)}{\mathrm P(X>105)}=\dfrac{0.15865\ldots}{0.35383\ldots}=0.448$"),
  step("(d)", r"Within $1.5\sigma$", ["(A1)", "(M1)", "A1"], r"$\mathrm P(90<X<114)=0.866\ldots$, so the expected number is $500\times0.866\ldots=433$."),
  step("(e)", r"Binomial model", ["(A1)", "(M1)", "(M1)", "A1"], r"$p=\mathrm P(X<95)=0.19078\ldots$, and $Y\sim\mathrm B(80,\,0.19078\ldots)$. Then $\mathrm P(Y\ge20)=1-\mathrm P(Y\le19)=0.116$", gdc=r"Store $p$ to full accuracy and use $1-\text{binomcdf}(80,\,p,\,19)$."),
 ],
 final=r"(a) $0.401$; (b) $103$ g; (c) $0.448$; (d) $433$; (e) $0.116$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="AHL 3.18", difficulty="Medium", pdf_page=13, secondary=["AHL 3.17", "AHL 3.16", "AHL 3.13"],
 statement=r"The plane $\Pi_1$ has equation $3x-y+z=-13$. The line $L$ has equation $\boldsymbol r=\begin{pmatrix}1\\2\\-2\end{pmatrix}+\lambda\begin{pmatrix}-3\\-1\\4\end{pmatrix}$.",
 parts=[P("(a)", 4, r"Given that $L$ meets $\Pi_1$ at the point $P$, find the coordinates of $P$."),
        P("(b)", 4, r"Find the shortest distance from the point $O(0,0,0)$ to $\Pi_1$."),
        P("(c)", 3, r"The plane $\Pi_2$ contains $O$ and the line $L$. Find the equation of $\Pi_2$ in the form $\boldsymbol r\cdot\boldsymbol n=d$."),
        P("(d)", 5, r"Determine the acute angle between $\Pi_1$ and $\Pi_2$.")],
 steps=[
  step("(a)", r"Substitute the line into the plane", ["(M1)", "(A1)"], r"$3(1-3\lambda)-(2-\lambda)+(-2+4\lambda)=-13$, which simplifies to $-1-4\lambda=-13$, so $\lambda=3$."),
  step("(a)", r"Find the point", ["(M1)", "A1"], r"$\boldsymbol r=\begin{pmatrix}1\\2\\-2\end{pmatrix}+3\begin{pmatrix}-3\\-1\\4\end{pmatrix}=\begin{pmatrix}-8\\-1\\10\end{pmatrix}$, so $P(-8,-1,10)$."),
  step("(b)", r"Line through $O$ along the normal", ["M1", "A1"], r"$\boldsymbol r=\mu\begin{pmatrix}3\\-1\\1\end{pmatrix}$ meets $\Pi_1$ when $9\mu+\mu+\mu=-13$, so $\mu=-\dfrac{13}{11}$."),
  step("(b)", r"Distance", ["(M1)", "A1"], r"$\text{distance}=\dfrac{13}{11}\sqrt{3^2+(-1)^2+1^2}=\dfrac{13}{\sqrt{11}}=3.92$"),
  step("(c)", r"Normal from the cross product", ["(A1)", "(M1)"], r"$\Pi_2$ contains the vectors $\begin{pmatrix}1\\2\\-2\end{pmatrix}$ and $\begin{pmatrix}-3\\-1\\4\end{pmatrix}$. Their cross product is $\boldsymbol n=\begin{pmatrix}1\\2\\-2\end{pmatrix}\times\begin{pmatrix}-3\\-1\\4\end{pmatrix}=\begin{pmatrix}6\\2\\5\end{pmatrix}$."),
  step("(c)", r"Equation", ["A1"], r"$\Pi_2$ passes through $O$, so $\Pi_2:\ \boldsymbol r\cdot\begin{pmatrix}6\\2\\5\end{pmatrix}=0$."),
  step("(d)", r"Angle between the normals", ["(A1)", "M1", "A1"], r"$\cos\theta=\dfrac{\begin{pmatrix}3\\-1\\1\end{pmatrix}\cdot\begin{pmatrix}6\\2\\5\end{pmatrix}}{\sqrt{11}\sqrt{65}}=\dfrac{21}{\sqrt{11}\sqrt{65}}$"),
  step("(d)", r"Evaluate", ["(A1)", "A1"], r"$\cos\theta=0.785\ldots$, so $\theta=0.668$ (about $38.2^\circ$)"),
 ],
 final=r"(a) $(-8,-1,10)$; (b) $3.92$; (c) $\boldsymbol r\cdot(6,2,5)=0$; (d) $0.668$ ($38.2^\circ$)", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=20, subtopic="SL 5.9", difficulty="Hard", pdf_page=14, secondary=["AHL 5.15", "SL 3.8"],
 statement=r"A particle $P$ moves in a straight line such that after time $t$ seconds its velocity, $v$ in $\text{m s}^{-1}$, is given by $v=\mathrm e^{-3t}\sin 6t$, where $0<t<\dfrac{\pi}{2}$. At time $t$, $P$ has displacement $s(t)$, and $s(0)=0$.",
 parts=[P("(a)", 2, r"Find the times when $P$ comes to instantaneous rest."),
        P("(b)", 7, r"Find an expression for $s$ in terms of $t$."),
        P("(c)", 2, r"Find the maximum displacement of $P$, in metres, from its initial position."),
        P("(d)", 2, r"Find the total distance travelled by $P$ in the first $1.5$ seconds of its motion."),
        P("(e)", 7, r"At successive times when the acceleration of $P$ is $0\text{ m s}^{-2}$, the velocities of $P$ form a geometric sequence. The acceleration is zero at times $t_1<t_2<t_3$, and the respective velocities are $v_1,v_2,v_3$. (i) Show that, at these times, $\tan 6t=2$. (ii) Hence show that $\dfrac{v_2}{v_1}=\dfrac{v_3}{v_2}=-\mathrm e^{-\pi/2}$.")],
 steps=[
  step("(a)", r"Solve $v=0$", ["A1", "A1"], r"$\sin6t=0$ with $0<t<\frac{\pi}{2}$ gives $t=\dfrac{\pi}{6}\ (0.524)$ and $t=\dfrac{\pi}{3}\ (1.05)$."),
  step("(b)", r"Integration by parts, twice", ["M1", "A1", "A1"], r"Let $I=\displaystyle\int\mathrm e^{-3t}\sin6t\,\mathrm dt$. Then $I=-\dfrac{\mathrm e^{-3t}\sin6t}{3}+2\displaystyle\int\mathrm e^{-3t}\cos6t\,\mathrm dt=-\dfrac{\mathrm e^{-3t}\sin6t}{3}-\dfrac{2\mathrm e^{-3t}\cos6t}{3}-4I$"),
  step("(b)", r"Solve for the integral", ["M1", "A1"], r"$5I=-\dfrac{\mathrm e^{-3t}(\sin6t+2\cos6t)}{3}$, so $s=-\dfrac{\mathrm e^{-3t}(\sin6t+2\cos6t)}{15}+c$"),
  step("(b)", r"Use $s(0)=0$", ["M1", "A1"], r"$0=-\dfrac{2}{15}+c$, so $c=\dfrac{2}{15}$ and $s=\dfrac{2}{15}-\dfrac{\mathrm e^{-3t}(\sin6t+2\cos6t)}{15}$"),
  step("(c)", r"Maximum at the first rest point", ["(M1)", "A1"], r"At $t=\frac{\pi}{6}$: $s=\dfrac{2}{15}-\dfrac{\mathrm e^{-\pi/2}(0-2)}{15}=\dfrac{2}{15}\left(1+\mathrm e^{-\pi/2}\right)=0.161\text{ m}$"),
  step("(d)", r"Integrate the speed", ["(M1)", "A1"], r"$\displaystyle\int_0^{1.5}\left|\mathrm e^{-3t}\sin6t\right|\mathrm dt=0.201\text{ m}$", gdc=r"Integrate $|v|$ directly. Do not integrate $v$, which gives displacement, not distance."),
  step("(e)", r"(i) Acceleration", ["M1", "A1"], r"$a=\dfrac{\mathrm dv}{\mathrm dt}=6\mathrm e^{-3t}\cos6t-3\mathrm e^{-3t}\sin6t=3\mathrm e^{-3t}(2\cos6t-\sin6t)$. Setting $a=0$ gives $\tan6t=2$."),
  step("(e)", r"(ii) Successive times", ["M1", "A1"], r"$6t_1=\arctan2$, $6t_2=\pi+\arctan2$, $6t_3=2\pi+\arctan2$, so $t_{n+1}=t_n+\dfrac{\pi}{6}$."),
  step("(e)", r"Ratio of the sines", ["M1", "A1"], r"$6t_{n+1}=6t_n+\pi$, so $\sin6t_{n+1}=-\sin6t_n$ (each sine is $\pm\frac{2}{\sqrt5}$)."),
  step("(e)", r"Ratio of the exponentials", ["M1"], r"$\dfrac{\mathrm e^{-3t_{n+1}}}{\mathrm e^{-3t_n}}=\mathrm e^{-3\cdot\pi/6}=\mathrm e^{-\pi/2}$. Hence $\dfrac{v_{n+1}}{v_n}=-\mathrm e^{-\pi/2}$, which gives $\dfrac{v_2}{v_1}=\dfrac{v_3}{v_2}=-\mathrm e^{-\pi/2}$."),
 ],
 final=r"(a) $t=\frac{\pi}{6},\frac{\pi}{3}$; (b) $s=\frac{2}{15}-\frac{\mathrm e^{-3t}(\sin6t+2\cos6t)}{15}$; (c) $0.161$ m; (d) $0.201$ m", ms_notes=r"In (b), the integral $I$ appears again after the second integration by parts. Collect it on one side and do not integrate a third time.")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11]
