from common import *
B = dict(year=2026, session="May", paper="P3", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2026-May-P3-TZ2_p"

Q1 = problem(**B, qnum=1, marks=26, subtopic="SL 4.5", difficulty="Hard", pdf_page=3, secondary=["SL 1.3", "SL 4.6", "AHL 1.15"], diagrams=[D + "4.png"],
 statement=r"**This question asks you to explore a game of chance.**" "\n\n"
 r"A game of chance involves attempting to win sweets from a basket through a series of rounds. The rules of the game are:" "\n\n"
 r"- The player starts the game with at least one sweet." "\n" r"- At the start of each round the player spins a spinner." "\n" r"- If the spinner shows \"win\", the player wins a sweet from the basket; otherwise, they must return one sweet to the basket." "\n" r"- The game is played until either all the sweets are won, or the player has no sweets remaining." "\n\n"
 r"Initially, consider the case where there is a total of three sweets in the game. Fiona starts the game with one sweet and there are two sweets in the basket to win. The probability of obtaining a \"win\" in any round is $\dfrac14$, independent of any other spin." "\n\n"
 r"The diagram shows the possible number of sweets that Fiona has at the start of each round, and the possible outcomes of the initial rounds. If Fiona wins round $1$ she will have exactly two sweets at the start of round $2$. If she loses round $1$, she will have no sweets remaining at the start of round $2$ and the game ends. The probability of Fiona having exactly one sweet at the start of round $3$ is $a$, and the probability of her having three sweets at the start of round $5$ is $b$." "\n\n"
 r"Now consider the case where there is a total of $w$ sweets in the game. Let $R_n$ denote the probability that Fiona will eventually have all $w$ sweets, when she starts a round with $n$ sweets. If Fiona finishes a round with no sweets, $R_0=0$ and the game ends. For $n>0$, if Fiona wins the next round, she will have $n+1$ sweets and the probability of her eventually having all $w$ sweets is now $R_{n+1}$; if she loses, it is $R_{n-1}$." "\n\n"
 r"The probability that the spinner shows \"win\" is now $p$, where $0<p<1$, and the probability that it shows \"not win\" is $q=1-p$, where $p\ne q$. At the start of each round, $R_n=qR_{n-1}+pR_{n+1}$, where $n>0$.",
 parts=[P("(a)(i)", 1, r"Show that $a=\dfrac3{16}$."),
        P("(a)(ii)", 2, r"Find the value of $b$."),
        P("(b)", 2, r"At the start of round $5$, Fiona has exactly one sweet. Write down the probability that she will still have one sweet after two more rounds."),
        P("(c)", 1, r"Consider the case where $w=4$ and $p=\dfrac14$. Write down an expression for $R_2$ in terms of $R_1$ and $R_3$."),
        P("(d)", 2, r"It is known that $R_1=0.025$ and $R_3=0.325$. Find the value of $R_2$."),
        P("(e)", 2, r"For general $w$ and $p$, by expressing $R_n$ as $(p+q)R_n$, show that $R_{n+1}-R_n=\dfrac qp\left(R_n-R_{n-1}\right)$."),
        P("(f)(i)", 1, r"Hence, find an expression for $R_2-R_1$ in terms of $p$, $q$ and $R_1$."),
        P("(f)(ii)", 2, r"Show that $R_3-R_2=\left(\dfrac qp\right)^2R_1$."),
        P("(f)(iii)", 1, r"Deduce an expression for $R_n-R_{n-1}$ in terms of $n$, $p$, $q$ and $R_1$."),
        P("(g)(i)", 4, r"By considering $(R_2-R_1)+(R_3-R_2)+(R_4-R_3)+\ldots+(R_n-R_{n-1})$, or otherwise, show that $R_n=R_1\left(1+\dfrac qp+\left(\dfrac qp\right)^2+\ldots+\left(\dfrac qp\right)^{n-1}\right)$."),
        P("(g)(ii)", 4, r"Hence, given that $R_1=\dfrac{1-\frac qp}{1-\left(\frac qp\right)^w}$, show that $R_n=\dfrac{1-\left(\frac qp\right)^n}{1-\left(\frac qp\right)^w}$."),
        P("(h)", 4, r"There is now a large number of sweets in the game. Fiona starts a game with $m$ sweets, where $p=0.495$. Once she has obtained $10$ additional sweets, she will have all the sweets and the game ends. Determine the minimum value of $m$ for Fiona to have at least an $80\%$ chance of winning $10$ additional sweets.")],
 steps=[
  step("(a)(i)", r"Win then lose", ["A1"], r"$a=\dfrac14\times\dfrac34=\dfrac3{16}$"),
  step("(a)(ii)", r"Path to three sweets", ["(M1)", "A1"], r"From one sweet at round $3$, win twice: $b=\dfrac3{16}\times\dfrac14\times\dfrac14=\dfrac3{256}\approx0.0117$"),
  step("(b)", r"Win then lose", ["(M1)", "A1"], r"She must win then lose: $\dfrac14\times\dfrac34=\dfrac3{16}=0.1875$"),
  step("(c)", r"Recurrence", ["A1"], r"$R_2=\dfrac34R_1+\dfrac14R_3$"),
  step("(d)", r"Substitute", ["(M1)", "A1"], r"$R_2=\dfrac34(0.025)+\dfrac14(0.325)=0.1$"),
  step("(e)", r"Rearrange", ["M1", "A1"], r"$(p+q)R_n=qR_{n-1}+pR_{n+1}\Rightarrow p\left(R_{n+1}-R_n\right)=q\left(R_n-R_{n-1}\right)\Rightarrow R_{n+1}-R_n=\dfrac qp\left(R_n-R_{n-1}\right)$"),
  step("(f)(i)", r"$n=1$", ["A1"], r"$R_2-R_1=\dfrac qp\left(R_1-R_0\right)=\dfrac qpR_1$"),
  step("(f)(ii)", r"$n=2$", ["M1", "A1"], r"$R_3-R_2=\dfrac qp\left(R_2-R_1\right)=\dfrac qp\cdot\dfrac qpR_1=\left(\dfrac qp\right)^2R_1$"),
  step("(f)(iii)", r"Pattern", ["A1"], r"$R_n-R_{n-1}=\left(\dfrac qp\right)^{n-1}R_1$"),
  step("(g)(i)", r"Telescoping sum", ["M1", "A1", "M1", "A1"], r"The left side telescopes to $R_n-R_1$, and the right side is $\dfrac qpR_1+\left(\dfrac qp\right)^2R_1+\ldots+\left(\dfrac qp\right)^{n-1}R_1$. So $R_n=R_1\left(1+\dfrac qp+\left(\dfrac qp\right)^2+\ldots+\left(\dfrac qp\right)^{n-1}\right)$."),
  step("(g)(ii)", r"Geometric sum", ["(M1)", "A1"], r"With first term $1$ and ratio $\dfrac qp\ne1$: $R_n=R_1\dfrac{1-\left(\frac qp\right)^n}{1-\frac qp}$"),
  step("(g)(ii)", r"Substitute $R_1$", ["(M1)", "A1"], r"$R_n=\dfrac{1-\frac qp}{1-\left(\frac qp\right)^w}\times\dfrac{1-\left(\frac qp\right)^n}{1-\frac qp}=\dfrac{1-\left(\frac qp\right)^n}{1-\left(\frac qp\right)^w}$"),
  step("(h)", r"Set up the inequality", ["(M1)", "(M1)"], r"$q=0.505$, $w=m+10$, $n=m$: $\dfrac{1-\left(\frac{0.505}{0.495}\right)^m}{1-\left(\frac{0.505}{0.495}\right)^{m+10}}\ge0.8$"),
  step("(h)", r"Solve", ["(A1)", "A1"], r"$m=108$ gives $0.799826\ldots$ and $m=109$ gives $0.800238\ldots$, so the minimum is $m=109$.", gdc=r"Tabulate the expression for integer $m$."),
 ],
 final=r"(a) $b=\frac3{256}$; (b) $\frac3{16}$; (d) $R_2=0.1$; (f) $R_n-R_{n-1}=\left(\frac qp\right)^{n-1}R_1$; (h) $m=109$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=29, subtopic="AHL 1.12", difficulty="Hard", pdf_page=7, secondary=["SL 3.1", "AHL 1.16", "SL 1.2"], diagrams=[D + "7.png"],
 statement=r"**This question asks you to explore the relationship between complex numbers and a cuboid whose dimensions and interior diagonal are all integer lengths. This cuboid is called a Pythagorean box.**" "\n\n"
 r"A Pythagorean box, denoted as $\mathrm{PB}(u,v,w,t)$, is a cuboid with dimensions $u\times v\times w$ and an interior diagonal of length $t$, where $u,v,w,t\in\mathbb Z^+$, as shown in the diagram." "\n\n"
 r"The complex numbers $z_1$ and $z_2$ are used to generate a Pythagorean box, $\mathrm{PB}(u,v,w,t)$, if $u=2\,\mathrm{Re}\left(z_1z_2^*\right)$, $v=2\,\mathrm{Im}\left(z_1z_2^*\right)$, $w=|z_1|^2-|z_2|^2$ and $t=|z_1|^2+|z_2|^2$, where $u,v,w,t\in\mathbb Z^+$. Conversely, for any Pythagorean box there exist two complex numbers $z_1$ and $z_2$ which satisfy these definitions." "\n\n"
 r"Consider the two complex numbers $z_1=a+b\mathrm i$ and $z_2=c+d\mathrm i$, where $a,b,c,d\in\mathbb Z^+$." "\n\n"
 r"There are three Pythagorean boxes with an interior diagonal of length $23$." "\n\n"
 r"The dimensions and interior diagonal of $\mathrm{PB}(u,v,w,t)$ can be used to form a complex number $z=\dfrac{u+v\mathrm i}{t-w}$. Consider the Pythagorean box $\mathrm{PB}(26,38,43,63)$. The complex number $z$ can also be written as $\dfrac{z_1}{z_2}$, where $z_1$ and $z_2$ generate $\mathrm{PB}(26,38,43,63)$. It is given that $\dfrac{z_1}{z_2}$ can be expressed as $\dfrac{z_1z_2^*}{|z_2|^2}$.",
 parts=[P("(a)", 2, r"For the case where $u=9$, $v=2$ and $w=6$, find the value of $t$."),
        P("(b)(i)", 2, r"Find an expression for $z_1z_2^*$ in terms of $a$, $b$, $c$ and $d$."),
        P("(b)(ii)", 1, r"Hence, find an expression for $v$ in terms of $a$, $b$, $c$ and $d$."),
        P("(c)(i)", 1, r"Consider the case where $z_1=3+7\mathrm i$ and $z_2=c+6\mathrm i$ are used to generate a Pythagorean box. Show that $v=14c-36$."),
        P("(c)(ii)", 4, r"Show that the only possible values of $c$ are $3$ and $4$."),
        P("(c)(iii)", 5, r"For $c=4$, find the values of $u$, $v$, $w$ and $t$."),
        P("(d)", 6, r"Given that $23=1^2+2^2+3^2+3^2$, determine the dimensions of one of the Pythagorean boxes with interior diagonal $23$."),
        P("(e)", 1, r"Show that, for $\mathrm{PB}(26,38,43,63)$, $z=\dfrac{13+19\mathrm i}{10}$."),
        P("(f)(i)", 2, r"By considering $t-w$, show that $c^2+d^2=10$."),
        P("(f)(ii)", 5, r"Hence, given that $c>d$, find $z_1$ and $z_2$.")],
 steps=[
  step("(a)", r"3D Pythagoras", ["(M1)", "A1"], r"$t=\sqrt{9^2+2^2+6^2}=\sqrt{121}=11$"),
  step("(b)(i)", r"Multiply by the conjugate", ["(M1)", "A1"], r"$z_1z_2^*=(a+b\mathrm i)(c-d\mathrm i)=(ac+bd)+(bc-ad)\mathrm i$"),
  step("(b)(ii)", r"Imaginary part", ["A1"], r"$v=2(bc-ad)$"),
  step("(c)(i)", r"Substitute", ["A1"], r"$v=2(7c-3\times6)=14c-36$"),
  step("(c)(ii)", r"Lower bound from $v>0$", ["M1", "A1"], r"$14c-36>0\Rightarrow c>\dfrac{18}7\approx2.57$, so $c\ge3$."),
  step("(c)(ii)", r"Upper bound from $w>0$", ["M1", "A1"], r"$w=(9+49)-(c^2+36)=22-c^2>0\Rightarrow c<\sqrt{22}\approx4.69$, so $c\le4$. Hence $c=3$ or $4$."),
  step("(c)(iii)", r"Compute $u$ and $v$", ["(M1)", "A1", "A1"], r"$(3+7\mathrm i)(4-6\mathrm i)=54+10\mathrm i$, so $u=108$, $v=20$."),
  step("(c)(iii)", r"Compute $w$ and $t$", ["(M1)", "A1"], r"$|z_1|^2=58$, $|z_2|^2=52$: $w=6$, $t=110$."),
  step("(d)", r"Assign $1,2,3,3$", ["(A1)", "(M1)", "(A1)", "(M1)"], r"$t=a^2+b^2+c^2+d^2=23$, so $\{a,b,c,d\}=\{1,2,3,3\}$. Need $v=2(bc-ad)>0$ and $w=a^2+b^2-c^2-d^2>0$. For example $a=2$, $b=3$, $c=3$, $d=1$."),
  step("(d)", r"Dimensions", ["(M1)", "A1"], r"$u=2(ac+bd)=2(6+3)=18$, $v=2(9-2)=14$, $w=13-10=3$: $\mathrm{PB}(18,14,3,23)$." "\n\n" r"(The other boxes are $\mathrm{PB}(18,6,13,23)$ and $\mathrm{PB}(22,6,3,23)$, up to order.)"),
  step("(e)", r"Substitute", ["A1"], r"$z=\dfrac{26+38\mathrm i}{63-43}=\dfrac{26+38\mathrm i}{20}=\dfrac{13+19\mathrm i}{10}$"),
  step("(f)(i)", r"Difference", ["A1", "A1"], r"$t-w=2|z_2|^2=2\left(c^2+d^2\right)=63-43=20$, so $c^2+d^2=10$."),
  step("(f)(ii)", r"Find $z_2$", ["A1"], r"$c,d\in\mathbb Z^+$ with $c>d$: $c=3$, $d=1$, so $z_2=3+\mathrm i$."),
  step("(f)(ii)", r"Find $z_1$", ["(A1)", "(M1)", "(A1)", "A1"], r"$z_1z_2^*=z|z_2|^2=13+19\mathrm i$, and $z_1z_2^*=(a+b\mathrm i)(3-\mathrm i)=(3a+b)+(3b-a)\mathrm i$." "\n\n" r"$3a+b=13$, $3b-a=19\Rightarrow a=2$, $b=7$. So $z_1=2+7\mathrm i$, $z_2=3+\mathrm i$."),
 ],
 final=r"(a) $11$; (b) $(ac+bd)+(bc-ad)\mathrm i$; $v=2(bc-ad)$; (c) $u=108,v=20,w=6,t=110$; (d) e.g. $\mathrm{PB}(18,14,3,23)$; (f) $z_1=2+7\mathrm i$, $z_2=3+\mathrm i$", ms_notes=r"In (d), any one of $\mathrm{PB}(18,6,13,23)$, $\mathrm{PB}(18,14,3,23)$, $\mathrm{PB}(22,6,3,23)$ is accepted.")

PROBLEMS = [Q1, Q2]
