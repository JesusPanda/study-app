from common import *
A = dict(year=2024, session="May", paper="P1", tz="TZ2", section="A", calculator=False)
B = dict(year=2024, session="May", paper="P1", tz="TZ2", section="B", calculator=False)
D = "assets/pages/math-aa/2024-May-P1-TZ2_p"

Q1 = problem(**A, qnum=1, marks=4, subtopic="SL 3.8", difficulty="Easy", pdf_page=4, parts=[],
 statement=r"Solve $\tan(2x-5^\circ)=1$ for $0^\circ\le x\le180^\circ$.",
 steps=[step("", r"Reference angle", ["(A1)"], r"$\tan^{-1}1=45^\circ$"),
        step("", r"All angles in range", ["(M1)"], r"$2x-5^\circ=45^\circ,\ 225^\circ$"),
        step("", r"Solve", ["A1","A1"], r"$x=25^\circ,\ 115^\circ$")],
 final=r"$x=25^\circ,\ 115^\circ$", ms_notes=r"")

Q2 = problem(**A, qnum=2, marks=5, subtopic="SL 1.7", difficulty="Medium", pdf_page=5, secondary=["SL 2.7"], parts=[],
 statement=r"Solve $3\times9^x+5\times3^x-2=0$.",
 steps=[step("", r"Quadratic in $3^x$", ["(M1)"], r"$3(3^x)^2+5(3^x)-2=0$"),
        step("", r"Factorise", ["(M1)","(A1)"], r"$(3\cdot3^x-1)(3^x+2)=0$"),
        step("", r"Solve", ["(A1)","A1"], r"$3^x=\frac13$ ($3^x=-2$ has no solution), so $x=-1$")],
 final=r"$x=-1$", ms_notes=r"")

Q3 = problem(**A, qnum=3, marks=7, subtopic="SL 2.1", difficulty="Medium", pdf_page=6, diagrams=[D+"6.png"], secondary=["SL 3.1"],
 statement=r"Quadrilateral OABC is shown on a set of axes. OABC is symmetrical about [OB]. A has coordinates $(6,0)$ and C has coordinates $(3,3\sqrt3)$.",
 parts=[P("(a)", 4, r"(i) Write down the coordinates of the midpoint of [AC]. (ii) Hence or otherwise, find the equation of the line passing through the points O and B."),
        P("(b)", 3, r"Given that [OA] is perpendicular to [AB], find the area of the quadrilateral OABC.")],
 steps=[step("(a)(i)", r"Midpoint", ["A1"], r"$\left(\frac92,\frac{3\sqrt3}2\right)$"),
        step("(a)(ii)", r"Line through O and the midpoint", ["(M1)","(A1)","A1"], r"Gradient $\dfrac{3\sqrt3/2}{9/2}=\dfrac{\sqrt3}3$, so $y=\dfrac{\sqrt3}3x$"),
        step("(b)", r"B lies on $x=6$", ["(M1)","(A1)"], r"$y=\frac{\sqrt3}3(6)=2\sqrt3$, so $\mathrm B(6,2\sqrt3)$"),
        step("(b)", r"Area", ["A1"], r"Triangle OAB has area $\frac12\cdot6\cdot2\sqrt3=6\sqrt3$; by symmetry OABC has area $12\sqrt3$.")],
 final=r"(a) $\left(\frac92,\frac{3\sqrt3}2\right)$; $y=\frac{\sqrt3}3x$ &nbsp; (b) $12\sqrt3$", ms_notes=r"")

Q4 = problem(**A, qnum=4, marks=6, subtopic="SL 4.6", difficulty="Medium", pdf_page=7, diagrams=[D+"7.png"], secondary=["SL 2.7"],
 statement=r"A species of bird can nest in two seasons: Spring and Summer. The probability of nesting in Spring is $k$. The probability of nesting in Summer is $\frac k2$. This is shown in a tree diagram (Spring, then Summer).",
 parts=[P("(a)", 2, r"Complete the tree diagram to show the probabilities of not nesting in each season. Write your answers in terms of $k$."),
        P("(b)", 4, r"It is known that the probability of not nesting in Spring and not nesting in Summer is $\frac59$. (i) Show that $9k^2-27k+8=0$. (ii) Both $k=\frac13$ and $k=\frac83$ satisfy $9k^2-27k+8=0$. State why $k=\frac13$ is the only valid solution.")],
 steps=[step("(a)", r"Complements", ["A1","A1"], r"Not nesting in Spring: $1-k$; not nesting in Summer: $1-\frac k2$ (on both branches)."),
        step("(b)(i)", r"Multiply along the branches", ["(A1)","(M1)","A1","AG"], r"$(1-k)\left(1-\frac k2\right)=\frac59\Rightarrow1-\frac{3k}2+\frac{k^2}2=\frac59\Rightarrow9k^2-27k+8=0$"),
        step("(b)(ii)", r"Probability constraint", ["R1"], r"$\frac83>1$, and a probability cannot exceed $1$.")],
 final=r"(a) $1-k$, $1-\frac k2$ &nbsp; (b)(ii) $k=\frac83>1$ is not a probability", ms_notes=r"")

Q5 = problem(**A, qnum=5, marks=8, subtopic="SL 2.8", difficulty="Hard", pdf_page=9, diagrams=[D+"9.png"], secondary=["SL 2.7", "SL 5.4"],
 statement=r"A function $f$ is defined by $f(x)=\dfrac{2(x+3)}{3(x+2)}$, where $x\in\mathbb{R}$, $x\ne-2$. The graph of $y=f(x)$ is shown. Consider $g(x)=mx+1$, where $m\in\mathbb{R}$, $m\ne0$.",
 parts=[P("(a)", 1, r"Write down the equation of the horizontal asymptote."),
        P("(b)", 7, r"(i) Write down the number of solutions to $f(x)=g(x)$ for $m>0$. (ii) Determine the value of $m$ such that $f(x)=g(x)$ has only one solution for $x$. (iii) Determine the range of values for $m$, where $f(x)=g(x)$ has two solutions for $x\ge0$.")],
 steps=[step("(a)", r"Horizontal asymptote", ["A1"], r"$y=\frac23$"),
        step("(b)(i)", r"Lines through $(0,1)$ with positive gradient", ["A1"], r"$2$ solutions"),
        step("(b)(ii)", r"Form a quadratic", ["(M1)","A1"], r"$2(x+3)=3(x+2)(mx+1)\Rightarrow3mx^2+(6m+1)x=0$"),
        step("(b)(ii)", r"One solution needs a repeated root", ["(M1)","A1"], r"$x(3mx+6m+1)=0$; the second root equals $0$ when $6m+1=0$, so $m=-\frac16$ (the line is the tangent at $(0,1)$)."),
        step("(b)(iii)", r"Second root positive", ["A2"], r"Need $x=-\dfrac{6m+1}{3m}>0$ with $m<0$: $6m+1>0$, so $-\frac16<m<0$.")],
 final=r"(a) $y=\frac23$ &nbsp; (b) $2$; $m=-\frac16$; $-\frac16<m<0$", ms_notes=r"")

Q6 = problem(**A, qnum=6, marks=5, subtopic="SL 4.9", difficulty="Medium", pdf_page=10, secondary=["SL 4.11"],
 statement=r"A farmer grows eating apples, with weights normally distributed with mean $100$ g and standard deviation $20$ g, and cooking apples, with mean $140$ g and standard deviation $40$ g. For each type you can assume that $95\%$ of the weights are within two standard deviations of the mean.",
 parts=[P("(a)", 1, r"Find the percentage of eating apples that have a weight greater than $140$ g."),
        P("(b)", 4, r"The farmer grows a large number of apples of which $80\%$ are eating apples. Both types are mixed together, and a machine separates out those with a weight greater than $140$ g into a container. An apple is randomly selected from this container. Find the probability that it is an eating apple. Give your answer in the form $\frac cd$, where $c,d\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Two standard deviations above the mean", ["A1"], r"$\frac{5\%}2=2.5\%$"),
        step("(b)", r"Cooking apples above their mean", ["(A1)"], r"$\mathrm P(\text{cooking}>140)=0.5$"),
        step("(b)", r"Conditional probability", ["(M1)","(A1)"], r"$\dfrac{0.8\times0.025}{0.8\times0.025+0.2\times0.5}=\dfrac{0.02}{0.12}$"),
        step("(b)", r"Simplify", ["A1"], r"$\dfrac16$")],
 final=r"(a) $2.5\%$ &nbsp; (b) $\frac16$", ms_notes=r"")

Q7 = problem(**A, qnum=7, marks=7, subtopic="AHL 1.14", difficulty="Hard", pdf_page=11, secondary=["AHL 2.12"],
 statement=r"A function $g$ is defined by $g(x)=2x^3-7x^2+dx-e$, where $d,e\in\mathbb{R}$, with roots $\alpha,\beta,\gamma\in\mathbb{R}$. A function $h$ is defined by $h(z)=2z^5-11z^4+rz^3+sz^2+tz-20$, where $r,s,t\in\mathbb{R}$; $\alpha,\beta,\gamma$ are also roots of $h(z)=0$, and $h(z)=0$ is satisfied by $z=p+3i$.",
 parts=[P("(a)", 1, r"Write down the value of $\alpha+\beta+\gamma$."),
        P("(b)", 3, r"Show that $p=1$."),
        P("(c)", 3, r"It is now given that $h\left(\frac12\right)=0$, and $\alpha,\beta\in\mathbb{Z}^+$, $\alpha<\beta$ and $\gamma\in\mathbb{Q}$. (i) Find the value of the product $\alpha\beta$. (ii) Write down the value of $\alpha$ and the value of $\beta$.")],
 steps=[step("(a)", r"Sum of roots of $g$", ["A1"], r"$\frac72$"),
        step("(b)", r"Conjugate root and sum of all five roots", ["A1","(M1)","A1","AG"], r"$p-3i$ is also a root, and $(p+3i)+(p-3i)+\frac72=\frac{11}2\Rightarrow2p=2\Rightarrow p=1$"),
        step("(c)(i)", r"Product of the five roots", ["(M1)","A1"], r"$\gamma=\frac12$ and the product is $\frac{20}2=10$: $(1+3i)(1-3i)\cdot\frac12\cdot\alpha\beta=10\Rightarrow5\alpha\beta=10\Rightarrow\alpha\beta=2$"),
        step("(c)(ii)", r"Positive integers", ["A1"], r"$\alpha=1$, $\beta=2$")],
 final=r"(a) $\frac72$ &nbsp; (c) $\alpha\beta=2$; $\alpha=1$, $\beta=2$", ms_notes=r"")

Q8 = problem(**A, qnum=8, marks=6, subtopic="AHL 5.13", difficulty="Hard", pdf_page=13, parts=[],
 statement=r"Use l'Hôpital's rule to find $\displaystyle\lim_{x\to0}\frac{\sec^4x-\cos^2x}{x^4-x^2}$.",
 steps=[step("", r"First application ($\frac00$)", ["A1","A1"], r"$\displaystyle\lim_{x\to0}\frac{4\sec^4x\tan x+2\sin x\cos x}{4x^3-2x}$"),
        step("", r"Still $\frac00$: differentiate again", ["M1","A1","A1"], r"$\displaystyle\lim_{x\to0}\frac{16\sec^4x\tan^2x+4\sec^6x-2\sin^2x+2\cos^2x}{12x^2-2}$"),
        step("", r"Substitute $x=0$", ["A1"], r"$\dfrac{0+4-0+2}{-2}=-3$")],
 final=r"$-3$", ms_notes=r"Limit notation must be seen for the final A1.")

Q9 = problem(**A, qnum=9, marks=7, subtopic="SL 1.9", difficulty="Hard", pdf_page=14, secondary=["AHL 1.10"],
 statement=r"A teacher takes $n$ students on a field trip. The students are assigned randomly into two groups: exactly three students in the first group and at least three students in the second group. The teacher randomly assigns three students to the first group and the other students to the second group.",
 parts=[P("(a)", 1, r"Write down an expression for the number of ways that the students could be assigned."),
        P("(b)", 6, r"Two of the students ask the teacher not to work in the same group. The teacher agrees and now finds that the number of ways to assign the students is halved. Determine the value of $n$.")],
 steps=[step("(a)", r"Choose the first group", ["A1"], r"${}^nC_3$"),
        step("(b)", r"Count with the two students apart", ["(A1)","(A1)"], r"One of the two goes into the first group ($2$ ways) with $2$ of the other $n-2$: $2\times{}^{n-2}C_2$"),
        step("(b)", r"Equation", ["M1","(M1)"], r"$\frac12\cdot\dfrac{n(n-1)(n-2)}6=2\cdot\dfrac{(n-2)(n-3)}2\Rightarrow n(n-1)=12(n-3)$"),
        step("(b)", r"Solve", ["A1","A1"], r"$n^2-13n+36=0\Rightarrow(n-9)(n-4)=0$; $n=4$ would leave only one student in the second group, so $n=9$.")],
 final=r"(a) ${}^nC_3$ &nbsp; (b) $n=9$", ms_notes=r"")

Q10 = problem(**B, qnum=10, marks=16, subtopic="SL 1.3", difficulty="Medium", pdf_page=15, secondary=["SL 1.2", "SL 1.5"],
 statement=r"Consider the arithmetic sequence $a,p,q,\dots$ and the geometric sequence $a,s,t,\dots$, where $a,p,q,s,t\ne0$. The first term of both sequences is $a$.",
 parts=[P("(a)", 2, r"Show that $2p-q=a$."), P("(b)", 2, r"Show that $s^2=at$."),
        P("(c)", 2, r"It is given that $q=t=1$. Show that $p>\frac12$."),
        P("(d)", 4, r"Consider the case where $a=9$, $s>0$ and $q=t=1$. Write down the first four terms of the (i) arithmetic sequence; (ii) geometric sequence."),
        P("(e)", 6, r"The two sequences are used to form a new arithmetic sequence $u_n$ with $u_1=9+\ln9$, $u_2=5+\ln3$ and $u_3=1+\ln1$. (i) Find the common difference of the new sequence in terms of $\ln3$. (ii) Show that $\displaystyle\sum_{i=1}^{10}u_i=-90-25\ln3$.")],
 steps=[step("(a)", r"Equal differences", ["(M1)","A1","AG"], r"$p-a=q-p\Rightarrow2p-q=a$"),
        step("(b)", r"Equal ratios", ["(M1)","A1","AG"], r"$\dfrac sa=\dfrac ts\Rightarrow s^2=at$"),
        step("(c)", r"Combine with $q=t=1$", ["A1","R1","AG"], r"$2p-1=a=s^2>0\Rightarrow p>\frac12$"),
        step("(d)", r"Sequences", ["A1","A1","A1","A1"], r"(i) $9,5,1,-3$ &nbsp; (ii) $9,3,1,\frac13$"),
        step("(e)(i)", r"Difference", ["(M1)","(A1)","A1"], r"$d=(5+\ln3)-(9+2\ln3)=-4-\ln3$"),
        step("(e)(ii)", r"Sum formula", ["(M1)","A1","A1","AG"], r"$S_{10}=5\big(2(9+2\ln3)+9(-4-\ln3)\big)=5(-18-5\ln3)=-90-25\ln3$")],
 final=r"(d) $9,5,1,-3$; $9,3,1,\frac13$ &nbsp; (e)(i) $-4-\ln3$", ms_notes=r"")

Q11 = problem(**B, qnum=11, marks=19, subtopic="AHL 3.17", difficulty="Hard", pdf_page=16, secondary=["AHL 3.14", "AHL 3.18"],
 statement=r"The plane $\Pi_1$ has equation $2x+6y-2z=5$. The plane $\Pi_2$ is given by $(k^2-6)x+(2k+3)y+pz=q$, where $p,q,k\in\mathbb{R}$ and $p\ne0$.",
 parts=[P("(a)", 1, r"Verify that the point $\mathrm A\left(2,\frac12,1\right)$ lies on the plane $\Pi_1$."),
        P("(b)", 5, r"In the case where $p=-6$, $\Pi_2$ is perpendicular to $\Pi_1$ and A lies on $\Pi_2$. Find the value of $k$ and the value of $q$."),
        P("(c)", 2, r"For parts (c), (d) and (e) it is now given that $\Pi_2$ is parallel to $\Pi_1$ with $k=3$. Determine the value of $p$."),
        P("(d)", 7, r"It is also given that $q=-\frac{51}2$. The line through A that is perpendicular to $\Pi_1$ meets $\Pi_2$ at the point B. (i) Find the coordinates of B. (ii) Hence, show that the perpendicular distance between $\Pi_1$ and $\Pi_2$ is $\sqrt{11}$."),
        P("(e)", 4, r"Find the equation of a third parallel plane $\Pi_3$ which is also a perpendicular distance of $\sqrt{11}$ from $\Pi_1$.")],
 steps=[step("(a)", r"Substitute", ["A1"], r"$4+3-2=5$"),
        step("(b)", r"Perpendicular normals", ["(A1)","M1"], r"$2(k^2-6)+6(2k+3)+12=0\Rightarrow k^2+6k+9=0\Rightarrow k=-3$"),
        step("(b)", r"Find $q$ using A", ["A1","(M1)","A1"], r"$\Pi_2:3x-3y-6z=q$; at A: $6-\frac32-6=-\frac32$, so $q=-\frac32$"),
        step("(c)", r"Parallel normals", ["(M1)","A1"], r"$(3,9,p)\parallel(2,6,-2)$, i.e. $(1,3,-1)$, so $p=-3$"),
        step("(d)(i)", r"Line through A", ["(M1)","(A1)"], r"$\boldsymbol r=\left(2,\frac12,1\right)+\lambda(1,3,-1)$"),
        step("(d)(i)", r"Meet $\Pi_2:3x+9y-3z=-\frac{51}2$", ["(M1)","(A1)","A1"], r"$3(2+\lambda)+9\left(\frac12+3\lambda\right)-3(1-\lambda)=\frac{15}2+33\lambda=-\frac{51}2\Rightarrow\lambda=-1$, so $\mathrm B\left(1,-\frac52,2\right)$"),
        step("(d)(ii)", r"Distance AB", ["A1","AG"], r"$|\overrightarrow{\mathrm{AB}}|=|(-1,-3,1)|=\sqrt{1+9+1}=\sqrt{11}$"),
        step("(e)", r"Point on the other side of $\Pi_1$", ["A1","(M1)"], r"$\mathrm C=\mathrm A+(1,3,-1)=\left(3,\frac72,0\right)$"),
        step("(e)", r"Plane", ["(M1)","A1"], r"$x+3y-z=3+\frac{21}2=\frac{27}2$, i.e. $2x+6y-2z=27$")],
 final=r"(b) $k=-3$, $q=-\frac32$ &nbsp; (c) $p=-3$ &nbsp; (d) $\mathrm B\left(1,-\frac52,2\right)$ &nbsp; (e) $2x+6y-2z=27$", ms_notes=r"")

Q12 = problem(**B, qnum=12, marks=20, subtopic="AHL 5.19", difficulty="Hard", pdf_page=17, secondary=["AHL 1.15", "AHL 1.10"],
 statement=r"Let $f(x)=(1-ax)^{-\frac12}$, where $ax<1$, $a\ne0$. The $n$th derivative of $f(x)$ is denoted by $f^{(n)}(x)$, $n\in\mathbb{Z}^+$.",
 parts=[P("(a)", 8, r"Prove by induction that $f^{(n)}(x)=\dfrac{a^n(2n-1)!\,(1-ax)^{-\frac{2n+1}2}}{2^{2n-1}(n-1)!}$, $n\in\mathbb{Z}^+$."),
        P("(b)", 2, r"By using part (a) or otherwise, show that the Maclaurin series for $f(x)$ up to and including the $x^2$ term is $1+\frac12ax+\frac38a^2x^2$."),
        P("(c)", 4, r"Hence, show that $(1-2x)^{-\frac12}(1-4x)^{-\frac12}\approx\dfrac{2+6x+19x^2}2$."),
        P("(d)", 1, r"Given that the series expansion for $f(x)$ is convergent for $|ax|<1$, state the restriction which must be placed on $x$ for the approximation in (c) to be valid."),
        P("(e)", 5, r"Use $x=\frac1{10}$ to determine an approximate value for $\sqrt3$. Give your answer in the form $\frac cd$, where $c,d\in\mathbb{Z}^+$.")],
 steps=[step("(a)", r"Base case $n=1$", ["A1","R1"], r"$f'(x)=\frac12a(1-ax)^{-\frac32}$, and the formula gives $\dfrac{a\cdot1!\,(1-ax)^{-\frac32}}{2\cdot0!}$, the same."),
        step("(a)", r"Assume true for $n=k$", ["M1"], r"$f^{(k)}(x)=\dfrac{a^k(2k-1)!(1-ax)^{-\frac{2k+1}2}}{2^{2k-1}(k-1)!}$"),
        step("(a)", r"Differentiate", ["M1","A1"], r"$f^{(k+1)}(x)=\dfrac{a^k(2k-1)!}{2^{2k-1}(k-1)!}\cdot\dfrac{2k+1}2\cdot a(1-ax)^{-\frac{2k+3}2}$"),
        step("(a)", r"Rewrite", ["A1","A1"], r"Multiply numerator and denominator by $2k$: $=\dfrac{a^{k+1}(2k+1)!\,(1-ax)^{-\frac{2(k+1)+1}2}}{2^{2k+1}k!}$, the formula with $n=k+1$."),
        step("(a)", r"Conclude", ["R1"], r"True for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb{Z}^+$."),
        step("(b)", r"Values at $0$", ["A1","A1","AG"], r"$f(0)=1$, $f'(0)=\frac a2$, $f''(0)=\frac{3a^2}4$, so $f(x)\approx1+\frac12ax+\frac{3a^2}{8}x^2$."),
        step("(c)", r"Use $a=2$ and $a=4$", ["M1","A1"], r"$(1-2x)^{-\frac12}\approx1+x+\frac32x^2$, $(1-4x)^{-\frac12}\approx1+2x+6x^2$"),
        step("(c)", r"Multiply", ["A1","AG"], r"$1+3x+\left(6+2+\frac32\right)x^2=1+3x+\frac{19}2x^2=\dfrac{2+6x+19x^2}2$"),
        step("(d)", r"Both expansions must converge", ["A1"], r"$|4x|<1\Rightarrow|x|<\frac14$"),
        step("(e)", r"Evaluate the left side at $x=\frac1{10}$", ["A1","(M1)","A1"], r"$(0.8\times0.6)^{-\frac12}=\dfrac1{\sqrt{0.48}}=\dfrac{5}{2\sqrt3}=\dfrac{5\sqrt3}6$"),
        step("(e)", r"Right side and solve", ["A1","A1"], r"$\dfrac{2+0.6+0.19}2=\dfrac{279}{200}$, so $\sqrt3\approx\dfrac65\cdot\dfrac{279}{200}=\dfrac{837}{500}$")],
 final=r"(d) $|x|<\frac14$ &nbsp; (e) $\sqrt3\approx\frac{837}{500}$", ms_notes=r"")

PROBLEMS = [Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12]
