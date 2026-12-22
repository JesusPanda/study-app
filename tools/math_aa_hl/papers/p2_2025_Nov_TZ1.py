from common import *
A = dict(year=2025, session="Nov", paper="P2", tz="TZ1", section="A", calculator=True)
B = dict(year=2025, session="Nov", paper="P2", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2025-Nov-P2-TZ1_p"

Q1 = problem(**A, qnum=1, marks=6, subtopic="SL 3.4", difficulty="Easy", pdf_page=3, secondary=["SL 3.2"], diagrams=[D + "3.png"],
 statement=r"The diagram shows a regular pentagon inscribed in a circle with centre $\mathrm O$ and radius $r$ cm (diagram not to scale). The angle $\mathrm A\hat{\mathrm O}\mathrm B$ is $\theta$, where $\theta$ is measured in radians. The arc $\mathrm{AB}$ is $12$ cm.",
 parts=[P("(a)(i)", 1, r"Find $\theta$."),
        P("(a)(ii)", 2, r"Find $r$."),
        P("(b)", 3, r"Find the area of the shaded region.")],
 steps=[
  step("(a)(i)", r"Regular pentagon", ["A1"], r"$\theta=\dfrac{2\pi}{5}=1.25663\ldots\approx1.26$"),
  step("(a)(ii)", r"Arc length", ["(A1)", "A1"], r"$\dfrac{2\pi}{5}r=12\Rightarrow r=\dfrac{30}{\pi}=9.54929\ldots\approx9.55$ cm"),
  step("(b)", r"One segment", ["(M1)", "(A1)"], r"Segment area $=\tfrac12r^2(\theta-\sin\theta)=57.2957\ldots-43.3629\ldots=13.9328\ldots$"),
  step("(b)", r"Five segments", ["A1"], r"Shaded area $=5\times13.9328\ldots=69.6640\ldots\approx69.7\text{ cm}^2$"),
 ],
 final=r"(a)(i) $\frac{2\pi}{5}\approx1.26$; (a)(ii) $9.55$ cm; (b) $69.7\text{ cm}^2$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=4, subtopic="AHL 1.10", difficulty="Easy", pdf_page=5,
 statement=r"A particular service group at a school has ten members." "\n\n" r"The group intends to select a committee of seven by first choosing a chairperson, a vice-chairperson and a treasurer, then selecting four additional members to complete the committee.",
 parts=[P("", 4, r"Determine the number of ways in which this committee can be chosen.")],
 steps=[
  step("", r"Officers (order matters)", ["(A1)"], r"${}^{10}P_3=10\times9\times8=720$"),
  step("", r"Remaining four members", ["(A1)"], r"${}^7C_4=35$"),
  step("", r"Multiplication principle", ["(M1)", "A1"], r"$720\times35=25\,200$"),
 ],
 final=r"$25\,200$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 4.4", difficulty="Medium", pdf_page=6, secondary=["SL 4.3"],
 statement=r"Data was collected on two variables, $x$ and $y$, from eight members of a population. The data is shown in the table below." "\n\n"
 r"| $x$ | $3.8$ | $6.3$ | $2.5$ | $2.4$ | $8.9$ | $10.7$ | $6.7$ | $10.3$ |" "\n" r"|---|---|---|---|---|---|---|---|---|" "\n" r"| $y$ | $11.8$ | $9.7$ | $6.1$ | $4.1$ | $p$ | $23.3$ | $13.7$ | $24.5$ |" "\n\n"
 r"The regression line of $y$ on $x$ for this data is $y=0.014375+2.1625x$.",
 parts=[P("(a)", 2, r"Find $\bar x$."),
        P("(b)(i)", 2, r"Find $\bar y$."),
        P("(b)(ii)", 2, r"Find the value of $p$."),
        P("(c)", 1, r"Hence, find Pearson's product-moment correlation coefficient, $r$.")],
 steps=[
  step("(a)", r"Mean of $x$", ["(M1)", "A1"], r"$\bar x=\dfrac{51.6}{8}=6.45$"),
  step("(b)(i)", r"Mean point lies on the line", ["(M1)", "A1"], r"$\bar y=0.014375+2.1625(6.45)=13.9625\approx14.0$"),
  step("(b)(ii)", r"Sum of $y$", ["(M1)", "A1"], r"$\sum y=8\times13.9625=111.7$, and $p+93.2=111.7$, so $p=18.5$."),
  step("(c)", r"Correlation", ["A1"], r"With $p=18.5$: $r=0.953958\ldots\approx0.954$", gdc=r"Enter both lists and run linear regression."),
 ],
 final=r"(a) $6.45$; (b)(i) $13.9625\approx14.0$; (b)(ii) $p=18.5$; (c) $r=0.954$", ms_notes=r"Substituting $x=8.9$ into the regression line to find $p$ is not valid: the data points do not lie on the line.")

Q4 = problem(**A, qnum=4, marks=7, subtopic="SL 3.7", difficulty="Medium", pdf_page=7, secondary=["SL 2.11"], diagrams=[D + "7.png"],
 statement=r"Consider the function $g(x)=a\cos(bx)-3$, where $x\in\mathbb R$ and $a,b\in\mathbb R$. The diagram shows part of the graph of $g$." "\n\n" r"The graph of $g$ has a local minimum at $(0,\,-8)$ and a local maximum at $(16,\,2)$.",
 parts=[P("(a)(i)", 1, r"Find the value of $a$."),
        P("(a)(ii)", 2, r"Find the value of $b$, where $b>0$."),
        P("(b)", 1, r"Write down the smallest positive value of the constant $k$ such that $g(x+k)=g(x)$ for all $x$."),
        P("(c)(i)", 2, r"The function $g(x)$ can be written in the form $f(x)=p\sin b(x-q)-3$ where $p,q\in\mathbb Z^+$. Find the smallest positive value of $q$."),
        P("(c)(ii)", 1, r"For this value of $q$, write down the value of $p$.")],
 steps=[
  step("(a)(i)", r"Amplitude and orientation", ["A1"], r"The graph starts at a minimum, so $a$ is negative: $a=-5$."),
  step("(a)(ii)", r"Period", ["(A1)", "A1"], r"Minimum to maximum is half a period, so the period is $32$ and $b=\dfrac{2\pi}{32}=\dfrac{\pi}{16}\approx0.196$."),
  step("(b)", r"Period", ["A1"], r"$k=32$"),
  step("(c)(i)", r"Horizontal translation", ["(M1)", "A1"], r"$p\sin$ with $p>0$ rises through its midline at $x=q$; $g$ crosses its midline going up at $x=8$, so $q=8$."),
  step("(c)(ii)", r"Amplitude", ["A1"], r"$p=5$"),
 ],
 final=r"(a)(i) $-5$; (a)(ii) $\frac{\pi}{16}$; (b) $32$; (c)(i) $q=8$; (c)(ii) $p=5$", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=5, subtopic="SL 4.3", difficulty="Easy", pdf_page=9, secondary=["SL 4.9"],
 statement=r"Consider the following grouped data set." "\n\n"
 r"| Class | Frequency |" "\n" r"|---|---|" "\n" r"| $15<y\le20$ | $31$ |" "\n" r"| $20<y\le25$ | $42$ |" "\n" r"| $25<y\le30$ | $61$ |" "\n" r"| $30<y\le35$ | $46$ |" "\n" r"| $35<y\le40$ | $29$ |" "\n\n"
 r"The data can be approximated by a normal distribution.",
 parts=[P("(a)(i)", 1, r"Find an estimate for the mean."),
        P("(a)(ii)", 1, r"Find an estimate for the standard deviation."),
        P("(b)", 3, r"Use this information and your mean and standard deviation found in part (a) to find an approximate value for the interquartile range correct to two significant figures.")],
 steps=[
  step("(a)(i)", r"Mid-interval values", ["A1"], r"Using midpoints $17.5,22.5,\ldots,37.5$: mean $\approx27.5$"),
  step("(a)(ii)", r"Standard deviation", ["A1"], r"$\sigma\approx6.26374\ldots\approx6.26$"),
  step("(b)", r"Quartiles from $\mathrm N(27.5,\,6.26^2)$", ["(A1)", "(A1)"], r"$Q_3=31.7248\ldots$ and $Q_1=23.2751\ldots$"),
  step("(b)", r"IQR", ["A1"], r"$\text{IQR}=8.44965\ldots\approx8.4$"),
 ],
 final=r"(a)(i) $27.5$; (a)(ii) $6.26$; (b) $8.4$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="SL 1.8", difficulty="Easy", pdf_page=10,
 statement=r"Consider the infinite series $\displaystyle\sum_{k=0}^{\infty}\left(\frac{53}{1000}\right)\left(\frac{1}{100}\right)^k$." "\n\n" r"Let $0.2\overline{53}$ represent the repeating decimal $0.2535353\ldots$",
 parts=[P("(a)", 3, r"Find the exact value of $S_\infty$."),
        P("(b)", 2, r"Use your answer from part (a) to express $0.2\overline{53}$ as a fraction such that the numerator and denominator have no common factors.")],
 steps=[
  step("(a)", r"Sum to infinity", ["(M1)", "(A1)", "A1"], r"$u_1=\dfrac{53}{1000}$, $r=\dfrac{1}{100}$: $S_\infty=\dfrac{53/1000}{1-1/100}=\dfrac{53}{990}$"),
  step("(b)", r"Add $0.2$", ["M1", "A1"], r"$0.2\overline{53}=0.2+\dfrac{53}{990}=\dfrac{198+53}{990}=\dfrac{251}{990}$"),
 ],
 final=r"(a) $\frac{53}{990}$; (b) $\frac{251}{990}$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="SL 4.8", difficulty="Medium", pdf_page=12, secondary=["SL 4.6"],
 statement=r"Two machines are used in a factory to manufacture semiconductors. Machine A manufactures defective semiconductors $10\%$ of the time, while machine B manufactures defective semiconductors $5\%$ of the time." "\n\n" r"A randomly selected machine manufactures ten semiconductors. Both machines are equally likely to be selected.",
 parts=[P("(a)", 4, r"Find the probability that exactly two semiconductors are defective."),
        P("(b)", 3, r"Given that exactly two semiconductors are defective, find the probability that they were manufactured by machine A.")],
 steps=[
  step("(a)", r"Binomial for each machine", ["(M1)", "(M1)"], r"$\mathrm B(10,0.1)$: $\mathrm P(2)=0.193710\ldots$; $\mathrm B(10,0.05)$: $\mathrm P(2)=0.0746347\ldots$"),
  step("(a)", r"Total probability", ["(A1)", "A1"], r"$0.5(0.193710\ldots)+0.5(0.0746347\ldots)=0.134172\ldots\approx0.134$"),
  step("(b)", r"Conditional probability", ["(M1)", "(A1)", "A1"], r"$\mathrm P(A\mid2)=\dfrac{0.5\times0.193710\ldots}{0.134172\ldots}=0.721870\ldots\approx0.722$"),
 ],
 final=r"(a) $0.134$; (b) $0.722$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 5.16", difficulty="Hard", pdf_page=13, diagrams=[D + "13.png"],
 statement=r"The diagram shows the graphs of two functions, $f$ and $g$, where" "\n\n" r"$$f(x)=\sqrt{x^2-16}\ \text{ for }4\le x\le5,\qquad g(x)=2+\frac{x^2}{25}\ \text{ for }0\le x\le5.$$" "\n\n"
 r"The graphs of $f$ and $g$ intersect at the point $(5,\,3)$." "\n\n" r"The region bounded by the graphs of $f$, $g$ and both axes is rotated $360^\circ$ about the $y$-axis to form a solid of revolution.",
 parts=[P("", 6, r"Find the volume of the solid formed.")],
 steps=[
  step("", r"Write $x^2$ in terms of $y$", ["M1", "A1"], r"For $f$: $x^2=y^2+16$ ($0\le y\le3$). For $g$: $x^2=25y-50$ ($2\le y\le3$)."),
  step("", r"Volume under $f$", ["A1"], r"$\pi\displaystyle\int_0^3(y^2+16)\,\mathrm dy=57\pi=179.0707\ldots$"),
  step("", r"Subtract the inner part", ["M1", "A1"], r"For $2\le y\le3$ the region lies between $g$ (inner) and $f$ (outer), so subtract $\pi\displaystyle\int_2^3(25y-50)\,\mathrm dy=\frac{25\pi}{2}=39.2699\ldots$"),
  step("", r"Volume", ["A1"], r"$V=57\pi-\dfrac{25\pi}{2}=\dfrac{89\pi}{2}=139.800\ldots\approx140$"),
 ],
 final=r"$\frac{89\pi}{2}\approx140$ cubic units", ms_notes=r"")

Q9 = problem(**A, qnum=9, marks=7, subtopic="AHL 5.14", difficulty="Hard", pdf_page=15, secondary=["SL 3.2"], diagrams=[D + "15.png"],
 statement=r"Consider triangle $\mathrm{ABC}$ with $\mathrm{AB}=15$ cm, $\mathrm{BC}=20$ cm, $\mathrm{AC}=x$ cm and $\mathrm A\hat{\mathrm B}\mathrm C=\theta$ where $0<\theta<\dfrac{\pi}{2}$ (diagram not to scale)." "\n\n" r"Angle $\theta$ is decreasing at the constant rate of $\dfrac{\pi}{60}$ radians per minute.",
 parts=[P("", 7, r"Determine how fast the length of $\mathrm{AC}$ is changing when the area of the triangle is $140\text{ cm}^2$.")],
 steps=[
  step("", r"Cosine rule", ["(M1)"], r"$x^2=15^2+20^2-2(15)(20)\cos\theta$, i.e. $x=\sqrt{625-600\cos\theta}$"),
  step("", r"Related rates", ["(M1)", "(A1)"], r"$\dfrac{\mathrm dx}{\mathrm dt}=\dfrac{\mathrm dx}{\mathrm d\theta}\cdot\dfrac{\mathrm d\theta}{\mathrm dt}$, where $\dfrac{\mathrm dx}{\mathrm d\theta}=\dfrac{600\sin\theta}{2\sqrt{625-600\cos\theta}}$"),
  step("", r"Angle when the area is $140$", ["(M1)", "(A1)"], r"$\tfrac12(15)(20)\sin\theta=140\Rightarrow\sin\theta=\dfrac{14}{15}$, $\cos\theta=\dfrac{\sqrt{29}}{15}$ ($\theta=1.20358\ldots$)"),
  step("", r"Substitute", ["(A1)", "A1"], r"$\dfrac{\mathrm dx}{\mathrm dt}=\dfrac{560}{2\sqrt{625-40\sqrt{29}}}\times\left(-\dfrac{\pi}{60}\right)=-0.724402\ldots\approx-0.724\text{ cm min}^{-1}$"),
 ],
 final=r"$\frac{\mathrm dx}{\mathrm dt}=-0.724\text{ cm min}^{-1}$ (AC decreasing)", ms_notes=r"A positive answer, $0.724$, loses the final mark.")

Q10 = problem(**B, qnum=10, marks=17, subtopic="SL 5.9", difficulty="Medium", pdf_page=16, secondary=["SL 5.5", "SL 2.10"], diagrams=[D + "16.png"],
 statement=r"An airplane lands on a runway $100$ metres in front of a stationary car. At the instant the airplane lands, the car begins to travel in the same direction towards the airplane (diagram not to scale)." "\n\n"
 r"Let $t$ represent the number of seconds after the airplane lands. For $t\ge0$, the velocities of the airplane and the car in $\text{m s}^{-1}$ can be modelled by" "\n\n" r"$$v_{\text{air}}=60\mathrm e^{-0.1t},\qquad v_{\text{car}}=5t.$$" "\n\n"
 r"Let $d(t)$ represent the distance, in metres, between the car and the back of the airplane after $t$ seconds.",
 parts=[P("(a)(i)", 1, r"When the airplane lands, write down the speed of the airplane."),
        P("(a)(ii)", 1, r"When the airplane lands, write down the speed of the car."),
        P("(b)(i)", 2, r"Find the value of $t$ when the airplane and the car have the same speed."),
        P("(b)(ii)", 1, r"Find the speed at this time."),
        P("(c)", 7, r"If $d(0)=100$, find $d(t)$."),
        P("(d)", 2, r"Hence, find how long it takes for the car to reach the back of the airplane."),
        P("(e)", 3, r"Find the distance travelled by the car when it reaches the back of the airplane.")],
 steps=[
  step("(a)(i)", r"At $t=0$", ["A1"], r"$60\text{ m s}^{-1}$"),
  step("(a)(ii)", r"At $t=0$", ["A1"], r"$0\text{ m s}^{-1}$"),
  step("(b)(i)", r"Equal speeds", ["(M1)", "A1"], r"$60\mathrm e^{-0.1t}=5t\Rightarrow t=6.35564\ldots\approx6.36$ s"),
  step("(b)(ii)", r"Speed", ["A1"], r"$5(6.35564\ldots)=31.7782\ldots\approx31.8\text{ m s}^{-1}$"),
  step("(c)", r"Integrate the velocities", ["(M1)", "(A1)", "(A1)"], r"$s_{\text{air}}=-600\mathrm e^{-0.1t}+c_1$ and $s_{\text{car}}=\tfrac52t^2+c_2$"),
  step("(c)", r"Gap between them", ["(M1)", "(M1)", "(A1)"], r"$d(t)=s_{\text{air}}-s_{\text{car}}=-600\mathrm e^{-0.1t}-\tfrac52t^2+C$. With $d(0)=100$: $100=-600+C$, so $C=700$."),
  step("(c)", r"Result", ["A1"], r"$d(t)=700-600\mathrm e^{-0.1t}-\tfrac52t^2$"),
  step("(d)", r"Solve $d(t)=0$", ["(M1)", "A1"], r"$t=15.0586\ldots\approx15.1$ s", gdc=r"Find the positive zero of $d(t)$."),
  step("(e)", r"Distance travelled by the car", ["(M1)", "(A1)", "A1"], r"$\displaystyle\int_0^{15.0586\ldots}5t\,\mathrm dt=\tfrac52(15.0586\ldots)^2=566.904\ldots\approx567$ m"),
 ],
 final=r"(a) $60$, $0\text{ m s}^{-1}$; (b) $t=6.36$ s, $31.8\text{ m s}^{-1}$; (c) $d(t)=700-600\mathrm e^{-0.1t}-\frac52t^2$; (d) $15.1$ s; (e) $567$ m", ms_notes=r"In (e), $570$ m is accepted when the 3 s.f. value from (d) is used.")

Q11 = problem(**B, qnum=11, marks=18, subtopic="AHL 4.14", difficulty="Hard", pdf_page=17, secondary=["AHL 5.15", "SL 4.7"],
 statement=r"The probability density function of a random variable $X$ is given by" "\n\n" r"$$f(x)=\begin{cases}3x\arccos\left(x^2\right), & 0\le x\le k\\ 0, & \text{otherwise.}\end{cases}$$",
 parts=[P("(a)", 4, r"Use integration by parts to find $\displaystyle\int\arccos x\,\mathrm dx$."),
        P("(b)(i)", 5, r"Show that $k^2\arccos\left(k^2\right)-\sqrt{1-k^4}+\dfrac13=0$."),
        P("(b)(ii)", 1, r"Hence, find the value of $k$. Give your answer correct to six significant figures."),
        P("(c)(i)", 2, r"Find $\mathrm E(X)$."),
        P("(c)(ii)", 3, r"Find $\mathrm{Var}(X)$."),
        P("(d)", 3, r"Given that $\mu=\mathrm E(X)$ and $\sigma^2=\mathrm{Var}(X)$, find $\mathrm P(\mu-\sigma<X<\mu+\sigma)$.")],
 steps=[
  step("(a)", r"Parts with $u=\arccos x$, $v'=1$", ["M1", "(A1)"], r"$\displaystyle\int\arccos x\,\mathrm dx=x\arccos x+\int\frac{x}{\sqrt{1-x^2}}\,\mathrm dx$"),
  step("(a)", r"Integrate by inspection", ["(M1)", "A1"], r"$\displaystyle\int\frac{x}{\sqrt{1-x^2}}\,\mathrm dx=-\sqrt{1-x^2}$, so the result is $x\arccos x-\sqrt{1-x^2}+C$."),
  step("(b)(i)", r"Total probability", ["(M1)"], r"$\displaystyle\int_0^k3x\arccos(x^2)\,\mathrm dx=1$"),
  step("(b)(i)", r"Substitute $u=x^2$", ["(M1)", "(A1)"], r"$\mathrm du=2x\,\mathrm dx$: $\displaystyle\frac32\int_0^{k^2}\arccos u\,\mathrm du=\frac32\Big[u\arccos u-\sqrt{1-u^2}\Big]_0^{k^2}$"),
  step("(b)(i)", r"Simplify", ["(A1)", "A1"], r"$\tfrac32\left(k^2\arccos(k^2)-\sqrt{1-k^4}+1\right)=1\Rightarrow k^2\arccos(k^2)-\sqrt{1-k^4}+\tfrac13=0$"),
  step("(b)(ii)", r"Solve", ["A1"], r"$k=0.713250$", gdc=r"Find the zero of the left-hand side for $0<k<1$."),
  step("(c)(i)", r"Expected value", ["(M1)", "A1"], r"$\mathrm E(X)=\displaystyle\int_0^k3x^2\arccos(x^2)\,\mathrm dx=0.456309\ldots\approx0.456$"),
  step("(c)(ii)", r"Variance", ["(A1)", "(M1)", "A1"], r"$\mathrm E(X^2)=0.237198\ldots$, so $\mathrm{Var}(X)=0.237198\ldots-0.456309\ldots^2=0.0289805\ldots\approx0.0290$"),
  step("(d)", r"Interval", ["(A1)", "(A1)", "A1"], r"$\sigma=0.170236\ldots$; $\displaystyle\int_{0.286073\ldots}^{0.626549\ldots}f(x)\,\mathrm dx=0.620012\ldots\approx0.620$"),
 ],
 final=r"(a) $x\arccos x-\sqrt{1-x^2}+C$; (b)(ii) $k=0.713250$; (c)(i) $0.456$; (c)(ii) $0.0290$; (d) $0.620$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=21, subtopic="AHL 3.17", difficulty="Hard", pdf_page=18, secondary=["AHL 3.16", "AHL 3.14", "AHL 3.15"],
 statement=r"The equations of two lines, $L_1$ and $L_2$, are given by:" "\n\n"
 r"$$L_1:\ \boldsymbol r_1=\begin{pmatrix}5\\4\\2\end{pmatrix}+s\begin{pmatrix}1\\-1\\1\end{pmatrix},\ s\in\mathbb R,\qquad L_2:\ \frac{x+1}{2}=y-7=\frac{z+5}{3}.$$" "\n\n"
 r"The plane $\Pi$ contains the lines $L_1$ and $L_2$." "\n\n"
 r"The plane intersects the coordinate axes at $\mathrm P(4.5,\,0,\,0)$, $\mathrm Q(0,\,q,\,0)$ and $\mathrm R(0,\,0,\,r)$." "\n\n"
 r"Another line, $L_3$, is normal to $\Pi$ and passes through the point of intersection of $L_1$ and $L_2$.",
 parts=[P("(a)", 3, r"Show that the position vector of the point of intersection of $L_1$ and $L_2$ is $\begin{pmatrix}1\\8\\-2\end{pmatrix}$."),
        P("(b)(i)", 1, r"Write down the equation of $\Pi$, giving your answer in the form $\boldsymbol r=\boldsymbol a+\lambda\boldsymbol b+\mu\boldsymbol c$ where $\lambda,\mu\in\mathbb R$."),
        P("(b)(ii)", 2, r"Given that $\boldsymbol b\times\boldsymbol c=\begin{pmatrix}-4\\-1\\3\end{pmatrix}$, show that the Cartesian equation of $\Pi$ is $4x+y-3z=18$."),
        P("(c)(i)", 1, r"Write down the value of $q$."),
        P("(c)(ii)", 1, r"Write down the value of $r$."),
        P("(d)", 5, r"Use a vector method to find the area of the triangle $\mathrm{PQR}$."),
        P("(e)", 2, r"Write down an equation for $L_3$ in the form $\boldsymbol r_3=\boldsymbol m+\gamma\boldsymbol n$."),
        P("(f)", 2, r"Given that the point $\mathrm S(-11,\,5,\,7)$ lies on the line $L_3$, find $\gamma$."),
        P("(g)", 4, r"Hence, find the volume of pyramid $\mathrm{PQRS}$.")],
 steps=[
  step("(a)", r"Equate the lines", ["M1"], r"$L_2$: $\boldsymbol r=(-1,7,-5)+t(2,1,3)$. Then $5+s=-1+2t$, $4-s=7+t$, $2+s=-5+3t$."),
  step("(a)", r"Solve", ["A1", "A1"], r"$t=1$, $s=-4$ (all three equations hold), giving $(5,4,2)-4(1,-1,1)=(1,8,-2)$."),
  step("(b)(i)", r"Vector equation", ["A1"], r"$\boldsymbol r=\begin{pmatrix}1\\8\\-2\end{pmatrix}+\lambda\begin{pmatrix}1\\-1\\1\end{pmatrix}+\mu\begin{pmatrix}2\\1\\3\end{pmatrix}$"),
  step("(b)(ii)", r"Normal form", ["M1", "A1"], r"$\boldsymbol r\cdot\begin{pmatrix}-4\\-1\\3\end{pmatrix}=\begin{pmatrix}5\\4\\2\end{pmatrix}\cdot\begin{pmatrix}-4\\-1\\3\end{pmatrix}=-18$, so $-4x-y+3z=-18$, i.e. $4x+y-3z=18$."),
  step("(c)(i)", r"Set $x=z=0$", ["A1"], r"$q=18$"),
  step("(c)(ii)", r"Set $x=y=0$", ["A1"], r"$r=-6$"),
  step("(d)", r"Edge vectors", ["(A1)", "(M1)"], r"$\overrightarrow{\mathrm{PQ}}=\begin{pmatrix}-4.5\\18\\0\end{pmatrix}$, $\overrightarrow{\mathrm{PR}}=\begin{pmatrix}-4.5\\0\\-6\end{pmatrix}$"),
  step("(d)", r"Cross product", ["A1"], r"$\overrightarrow{\mathrm{PQ}}\times\overrightarrow{\mathrm{PR}}=\begin{pmatrix}-108\\-27\\81\end{pmatrix}$"),
  step("(d)", r"Area", ["(M1)", "A1"], r"Area $=\tfrac12\sqrt{108^2+27^2+81^2}=\tfrac12\sqrt{18954}=\dfrac{27\sqrt{26}}{2}\approx68.8$"),
  step("(e)", r"Normal line", ["A1", "A1"], r"$\boldsymbol r_3=\begin{pmatrix}1\\8\\-2\end{pmatrix}+\gamma\begin{pmatrix}-4\\-1\\3\end{pmatrix}$"),
  step("(f)", r"Substitute $\mathrm S$", ["(M1)", "A1"], r"$1-4\gamma=-11$, $8-\gamma=5$, $-2+3\gamma=7$, so $\gamma=3$."),
  step("(g)", r"Height", ["(M1)", "A1"], r"The height is the distance from $\mathrm S$ to $\Pi$, which is $|3\boldsymbol n|=\left|\begin{pmatrix}-12\\-3\\9\end{pmatrix}\right|=\sqrt{234}=3\sqrt{26}$."),
  step("(g)", r"Volume", ["(M1)", "A1"], r"$V=\tfrac13\times\tfrac12\sqrt{18954}\times\sqrt{234}=351$ cubic units"),
 ],
 final=r"(a) shown; (b)(i) $\boldsymbol r=(1,8,-2)+\lambda(1,-1,1)+\mu(2,1,3)$; (c) $q=18$, $r=-6$; (d) $\frac{27\sqrt{26}}{2}\approx68.8$; (e) $\boldsymbol r_3=(1,8,-2)+\gamma(-4,-1,3)$; (f) $\gamma=3$; (g) $351$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
