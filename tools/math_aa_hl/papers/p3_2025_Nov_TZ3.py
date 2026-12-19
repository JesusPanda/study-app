from common import *
B = dict(year=2025, session="Nov", paper="P3", tz="TZ3", section="B", calculator=True)

Q1 = problem(**B, qnum=1, marks=26, subtopic="AHL 1.15", difficulty="Hard", pdf_page=3, secondary=["SL 5.6", "AHL 5.13", "SL 2.5"],
 statement=r"**The following question explores features of composed trigonometric functions, such as $\sin(\sin x)$, $\sin(\sin(\sin x))$.**" "\n\n"
 r"Suppose $S_n(x)$ denotes the function $\sin x$ composed within itself $n-1$ times, defined for $n\ge1$, $n\in\mathbb Z^+$, where $0\le x\le2\pi$. For example, $S_1(x)=\sin x$ and $S_2(x)=\sin(\sin x)$ where $0\le x\le2\pi$." "\n\n"
 r"The derivative $S_n'(x)=\dfrac{\mathrm d}{\mathrm dx}\left(S_n(x)\right)$ can be expressed as a product of cosine functions, as follows:" "\n\n"
 r"$$S_n'(x)=\cos\left(S_{n-1}(x)\right)\cos\left(S_{n-2}(x)\right)\cdots\cos\left(S_1(x)\right)\cos x.$$",
 parts=[P("(a)", 4, r"On the same axes, sketch and label the graphs of $y=S_1(x)$ and $y=S_2(x)$. On your sketch, show the values of the intercepts with the axes."),
        P("(b)(i)", 1, r"Determine the maximum value of $S_1(x)$."),
        P("(b)(ii)", 1, r"Determine the maximum value of $S_2(x)$."),
        P("(b)(iii)", 1, r"Determine the maximum value of $S_3(x)$."),
        P("(c)", 3, r"Find the least value of $n$ for which the maximum value of $S_n(x)$ is less than $0.6$."),
        P("(d)", 6, r"Consider the graph of $y=S_2(x)$. By considering the equation $\dfrac{\mathrm dy}{\mathrm dx}=0$, show that there are exactly two points of zero gradient, one at $x=\dfrac\pi2$ and one at $x=\dfrac{3\pi}2$."),
        P("(e)", 1, r"Hence, show that $S_3'(x)=\cos(\sin(\sin x))\cos(\sin x)\cos x$."),
        P("(f)", 6, r"Use mathematical induction to prove that for all $n\in\mathbb Z^+$, $S_n'(x)=\cos\left(S_{n-1}(x)\right)\cos\left(S_{n-2}(x)\right)\cdots\cos\left(S_1(x)\right)\cos x$."),
        P("(g)", 3, r"Use l'Hôpital's rule to show that $\displaystyle\lim_{x\to0}\frac{S_n(x)}{x}=1$, for $n\in\mathbb Z^+$.")],
 steps=[
  step("(a)", r"Sketch", ["A1", "A1", "A1", "A1"], r"$y=\sin x$ on $0\le x\le2\pi$ with $x$-intercepts $0,\pi,2\pi$; $y=\sin(\sin x)$ has the same $x$-intercepts and a similar shape but a smaller maximum ($0.841$) and a larger minimum ($-0.841$).", gdc=r"Graph both on $0\le x\le2\pi$."),
  step("(b)(i)", r"Maximum", ["A1"], r"$1$"),
  step("(b)(ii)", r"Maximum", ["A1"], r"$\sin1=0.841470\ldots\approx0.841$"),
  step("(b)(iii)", r"Maximum", ["A1"], r"$\sin(\sin1)=0.745624\ldots\approx0.746$"),
  step("(c)", r"Iterate", ["(M1)", "A2"], r"The maximum is $S_n\left(\frac\pi2\right)$: $S_4=0.678430\ldots$, $S_5=0.627571\ldots$, $S_6=0.587180\ldots$. Least $n=6$.", gdc=r"Use a table of iterated values of $\sin$ starting from $1$."),
  step("(d)", r"Chain rule", ["(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=\cos(\sin x)\cos x=0$"),
  step("(d)", r"Case $\cos x=0$", ["M1", "A1"], r"$x=\dfrac\pi2$ or $x=\dfrac{3\pi}2$"),
  step("(d)", r"Case $\cos(\sin x)=0$", ["M1", "R1"], r"This needs $\sin x=\pm\dfrac\pi2$, impossible since $|\sin x|\le1<\dfrac\pi2$. So there are exactly two points of zero gradient, at $x=\dfrac\pi2$ and $x=\dfrac{3\pi}2$."),
  step("(e)", r"Apply the formula", ["A1"], r"$S_3'(x)=\cos\left(S_2(x)\right)\cos\left(S_1(x)\right)\cos x=\cos(\sin(\sin x))\cos(\sin x)\cos x$"),
  step("(f)", r"Base case", ["A1"], r"$n=1$: $\dfrac{\mathrm d}{\mathrm dx}(\sin x)=\cos x$ = RHS (empty product times $\cos x$). True for $n=1$."),
  step("(f)", r"Assume for $n=k$", ["M1"], r"Assume $S_k'(x)=\cos\left(S_{k-1}(x)\right)\cdots\cos\left(S_1(x)\right)\cos x$."),
  step("(f)", r"Inductive step", ["M1", "A1", "A1"], r"$S_{k+1}(x)=\sin\left(S_k(x)\right)$, so by the chain rule $S_{k+1}'(x)=\cos\left(S_k(x)\right)S_k'(x)=\cos\left(S_k(x)\right)\cos\left(S_{k-1}(x)\right)\cdots\cos\left(S_1(x)\right)\cos x$."),
  step("(f)", r"Conclusion", ["R1"], r"True for $n=1$, and true for $n=k+1$ whenever true for $n=k$, so true for all $n\in\mathbb Z^+$ by mathematical induction."),
  step("(g)", r"l'Hôpital", ["M1", "A1", "A1"], r"Both $S_n(x)\to0$ and $x\to0$, so $\displaystyle\lim_{x\to0}\frac{S_n(x)}{x}=\lim_{x\to0}\frac{\cos\left(S_{n-1}(x)\right)\cdots\cos\left(S_1(x)\right)\cos x}{1}=\cos0\cdots\cos0=1$, since every $S_j(0)=0$."),
 ],
 final=r"(b) $1$, $0.841$, $0.746$; (c) $n=6$", ms_notes=r"In (a), graphs on separate axes earn at most A1A1A1A0.")

Q2 = problem(**B, qnum=2, marks=29, subtopic="AHL 5.19", difficulty="Hard", pdf_page=5, secondary=["SL 1.8", "AHL 5.15", "SL 5.5"],
 statement=r"**The following question uses Maclaurin series to investigate approximations of mathematical constants and the accuracies of such approximations.**" "\n\n"
 r"The Maclaurin series of $\arctan x$ is an example of an alternating series, ie a series where consecutive terms are positive and negative. Consider the following theorem." "\n\n"
 r"> **Theorem:** For alternating series with terms of decreasing magnitude, the error obtained in using a finite number of terms is less than or equal to the absolute value of the next term in the sequence." "\n\n"
 r"Using the theorem, the maximum error in using the first three (non-zero) terms as an approximation to $\arctan x$ is given by $\left|-\dfrac{x^7}7\right|$. In other words, $\left|\arctan x-\left(x-\dfrac{x^3}3+\dfrac{x^5}5\right)\right|\le\left|-\dfrac{x^7}7\right|$." "\n\n"
 r"$\displaystyle\int_0^{1/\sqrt3}\left(x-\frac{x^3}3+\frac{x^5}5-\frac{x^7}7+\ldots\right)\mathrm dx$ may be considered as the sum of alternating terms:" "\n\n"
 r"$$\int_0^{1/\sqrt3}\left(x-\frac{x^3}3+\frac{x^5}5-\ldots\right)\mathrm dx=\int_0^{1/\sqrt3}x\,\mathrm dx-\int_0^{1/\sqrt3}\frac{x^3}3\,\mathrm dx+\int_0^{1/\sqrt3}\frac{x^5}5\,\mathrm dx-\ldots$$" "\n\n"
 r"$\displaystyle\int_0^{1/\sqrt3}\arctan x\,\mathrm dx$ is approximated using the sum of the first four definite integrals.",
 parts=[P("(a)", 2, r"Given $|x|<1$, find the sum to infinity of the geometric series $1-x^2+x^4-x^6+\ldots$."),
        P("(b)", 3, r"Hence, use integration to show that the Maclaurin series of $\arctan x$ may be expressed as $\arctan x=x-\dfrac{x^3}3+\dfrac{x^5}5-\dfrac{x^7}7+\ldots$"),
        P("(c)", 3, r"Using $x=\dfrac1{\sqrt3}$ and the first three (non-zero) terms of the Maclaurin series of $\arctan x$, find an approximation for $\pi$ to three decimal places."),
        P("(d)", 3, r"Determine how many (non-zero) terms of the series would need to be used, such that the error in approximating $\arctan\left(\dfrac1{\sqrt3}\right)$ is less than $0.0001$."),
        P("(e)", 4, r"By using integration by parts, show that $\displaystyle\int_0^{1/\sqrt3}\arctan x\,\mathrm dx=\frac{\pi}{6\sqrt3}-\frac12\ln\frac43$."),
        P("(f)", 2, r"Determine the value of $\displaystyle\int_0^{1/\sqrt3}\left(x-\frac{x^3}3+\frac{x^5}5-\frac{x^7}7\right)\mathrm dx$, giving your answer to six decimal places."),
        P("(g)", 2, r"Use the results in parts (e) and (f) to find an approximation for $\pi$. Give your answer to four decimal places."),
        P("(h)", 5, r"Verify that the theorem used in part (d) holds in this case."),
        P("(i)", 5, r"Suppose that the maximum error in approximating $\displaystyle\int_0^{1/\sqrt3}\arctan x\,\mathrm dx$ is required to be at most $1\times10^{-6}$. Determine the smallest number of (non-zero) terms of the Maclaurin series for $\arctan x$ that should be used.")],
 steps=[
  step("(a)", r"Geometric series", ["(M1)", "A1"], r"First term $1$, ratio $-x^2$: $S_\infty=\dfrac1{1+x^2}$"),
  step("(b)", r"Integrate both sides", ["A1", "A1", "R1"], r"$\displaystyle\int\frac1{1+x^2}\,\mathrm dx=\arctan x$ and $\displaystyle\int\left(1-x^2+x^4-\ldots\right)\mathrm dx=c+x-\frac{x^3}3+\frac{x^5}5-\ldots$" "\n\n" r"At $x=0$: $\arctan0=0=c$, so $\arctan x=x-\dfrac{x^3}3+\dfrac{x^5}5-\dfrac{x^7}7+\ldots$"),
  step("(c)", r"Approximate $\frac\pi6$", ["M1", "M1", "A1"], r"$\arctan\dfrac1{\sqrt3}=\dfrac\pi6\approx\dfrac1{\sqrt3}-\dfrac13\left(\dfrac1{\sqrt3}\right)^3+\dfrac15\left(\dfrac1{\sqrt3}\right)^5$, so $\pi\approx6\times0.526030\ldots=3.156$"),
  step("(d)", r"Error terms", ["(M1)", "M1", "A1"], r"The next term after $m$ terms has size $\dfrac{(1/\sqrt3)^{2m+1}}{2m+1}$: $\dfrac{(1/\sqrt3)^{11}}{11}=0.000216$, $\dfrac{(1/\sqrt3)^{13}}{13}=0.0000610<0.0001$. So $6$ (non-zero) terms are needed."),
  step("(e)", r"Parts with $u=\arctan x$, $v'=1$", ["(A1)", "A1", "A1"], r"$\displaystyle\int_0^{1/\sqrt3}\arctan x\,\mathrm dx=\left[x\arctan x\right]_0^{1/\sqrt3}-\int_0^{1/\sqrt3}\frac{x}{1+x^2}\,\mathrm dx=\left[x\arctan x\right]_0^{1/\sqrt3}-\left[\tfrac12\ln\left(1+x^2\right)\right]_0^{1/\sqrt3}$"),
  step("(e)", r"Evaluate", ["A1"], r"$=\dfrac1{\sqrt3}\cdot\dfrac\pi6-\dfrac12\ln\dfrac43=\dfrac{\pi}{6\sqrt3}-\dfrac12\ln\dfrac43$"),
  step("(f)", r"Integrate", ["A2"], r"$\left[\dfrac{x^2}2-\dfrac{x^4}{12}+\dfrac{x^6}{30}-\dfrac{x^8}{56}\right]_0^{1/\sqrt3}=0.158422$", gdc=r"Use numerical integration."),
  step("(g)", r"Solve for $\pi$", ["M1", "A1"], r"$\dfrac{\pi}{6\sqrt3}-\dfrac12\ln\dfrac43\approx0.158422\Rightarrow\pi\approx3.1412$"),
  step("(h)", r"Theorem bound", ["(M1)", "A1"], r"The next term is $\displaystyle\int_0^{1/\sqrt3}\frac{x^9}9\,\mathrm dx=\left[\frac{x^{10}}{90}\right]_0^{1/\sqrt3}=4.57\times10^{-5}$"),
  step("(h)", r"Actual error", ["(M1)", "A1", "R1"], r"Actual error $=\left(\dfrac\pi{6\sqrt3}-\dfrac12\ln\dfrac43\right)-0.158422=0.158458\ldots-0.158422=3.69\times10^{-5}$." "\n\n" r"$3.69\times10^{-5}<4.57\times10^{-5}$, so the theorem holds."),
  step("(i)", r"Error term", ["(M1)", "A1"], r"The error term has the form $\displaystyle\int_0^{1/\sqrt3}\frac{x^n}n\,\mathrm dx=\frac{(1/\sqrt3)^{n+1}}{n(n+1)}<1\times10^{-6}$ ($n$ odd)."),
  step("(i)", r"Solve", ["(M1)", "A1", "A1"], r"$n=14.33\ldots$, so the first odd $n$ satisfying this is $15$: $\displaystyle\int_0^{1/\sqrt3}\frac{x^{15}}{15}\,\mathrm dx=6.35\times10^{-7}$ (while $n=13$ gives $2.51\times10^{-6}$). The $x^{15}$ term is the 8th term, so $7$ (non-zero) terms are required."),
 ],
 final=r"(a) $\frac1{1+x^2}$; (c) $3.156$; (d) $6$ terms; (f) $0.158422$; (g) $3.1412$; (i) $7$ terms", ms_notes=r"")

PROBLEMS = [Q1, Q2]
