from common import *
B = dict(year=2025, session="Nov", paper="P3", tz="TZ1", section="B", calculator=True)
D = "assets/pages/math-aa/2025-Nov-P3-TZ1_p"

Q1 = problem(**B, qnum=1, marks=26, subtopic="SL 5.4", difficulty="Hard", pdf_page=4, secondary=["SL 2.8", "AHL 2.12", "SL 2.1"], diagrams=[D + "5.png", D + "6.png"],
 statement=r"**This question asks you to investigate lines normal to curves of the form $y=\dfrac{k^2}x$.**" "\n\n"
 r"The curve $H$ has equation $y=\dfrac1x$ where $x\in\mathbb R$, $x\ne0$." "\n\n"
 r"The curve $F$ has equation $y=\dfrac{k^2}x$ where $x\in\mathbb R$, $x\ne0$ and $k\in\mathbb R$, $k\ne0$. The point $\mathrm A\left(kt,\dfrac kt\right)$, where $t\in\mathbb R$, $t\ne\pm1$, lies on $F$. The line normal to $F$ at A intersects $F$ again at point B (first diagram)." "\n\n"
 r"From A, the line passing through the origin O intersects $F$ again at point C. Points A, B and C form triangle ABC (second diagram).",
 parts=[P("(a)(i)", 2, r"A line $N$ is normal to $H$ at $x=t$. Show that the gradient of $N$ is $t^2$."),
        P("(a)(ii)", 1, r"Hence, show that the equation of $N$ is $y=t^2x+\dfrac1t-t^3$."),
        P("(b)(i)", 4, r"The equation for $N$ is of the form $y=mx+c$. Show that either $c=\dfrac1{\sqrt m}\left(1-m^2\right)$ or $c=\dfrac1{\sqrt m}\left(m^2-1\right)$."),
        P("(b)(ii)", 1, r"Determine the set of values of $m$ for which there exists at least one line normal to $H$."),
        P("(c)(i)", 1, r"Hence, or otherwise, determine the set of values of $m$ for which there exists exactly one line normal to $H$."),
        P("(c)(ii)", 2, r"Determine the set of values of $m$ for which there exist exactly two lines normal to $H$."),
        P("(d)(i)", 1, r"On the same set of axes, sketch the curve $H$."),
        P("(d)(ii)", 2, r"On the same axes, sketch, for an appropriate value of $m$, two lines that satisfy the result found in part (c)(ii). Clearly indicate the point at which each line is normal to $H$. You are not required to state the equations of these lines nor determine where they intersect $H$ or the coordinate axes."),
        P("(e)(i)", 3, r"The equation of the line normal to $F$ at A is given by $y=t^2x-kt^3+\dfrac kt$. Show that the $x$-coordinates of A and B satisfy the quadratic equation $x^2-k\left(t-\dfrac1{t^3}\right)x-\dfrac{k^2}{t^2}=0$."),
        P("(e)(ii)", 3, r"Hence, by considering either the sum or product of the roots of this quadratic equation, or otherwise, determine the coordinates of B."),
        P("(f)", 6, r"Prove that $\mathrm{B\hat CA}$ is a right angle.")],
 steps=[
  step("(a)(i)", r"Gradient of the normal", ["(M1)", "A1"], r"$\dfrac{\mathrm dy}{\mathrm dx}=-\dfrac1{x^2}=-\dfrac1{t^2}$ at $x=t$, so the normal gradient is $-\dfrac{1}{-1/t^2}=t^2$."),
  step("(a)(ii)", r"Equation", ["A1"], r"$y-\dfrac1t=t^2(x-t)\Rightarrow y=t^2x+\dfrac1t-t^3$"),
  step("(b)(i)", r"Express $c$ in terms of $m$", ["A1", "A1", "M1", "A1"], r"$m=t^2$ and $c=\dfrac1t-t^3=\dfrac1t\left(1-t^4\right)=\dfrac1t\left(1-m^2\right)$. Since $t=\pm\sqrt m$:" "\n\n" r"$c=\dfrac1{\sqrt m}\left(1-m^2\right)$ or $c=-\dfrac1{\sqrt m}\left(1-m^2\right)=\dfrac1{\sqrt m}\left(m^2-1\right)$"),
  step("(b)(ii)", r"Positive gradients", ["A1"], r"$m=t^2$ with $t\ne0$, so $m\in\mathbb R^+$ ($m>0$)."),
  step("(c)(i)", r"One normal", ["A1"], r"The two values of $c$ coincide when $m^2-1=0$, so $m=1$ (both give $c=0$, the line $y=x$)."),
  step("(c)(ii)", r"Two normals", ["A1", "A1"], r"$m>0$, $m\ne1$"),
  step("(d)(i)", r"Sketch $H$", ["A1"], r"The rectangular hyperbola $y=\dfrac1x$ in the first and third quadrants, with the axes as asymptotes."),
  step("(d)(ii)", r"Two parallel normals", ["A1", "A1"], r"For example $m=4$: one line is normal to $H$ at $x=2$ (first quadrant) and a parallel line is normal at $x=-2$ (third quadrant), the two lines being roughly equidistant from O and neither passing through O."),
  step("(e)(i)", r"Intersect with $F$", ["M1", "A1", "A1"], r"$\dfrac{k^2}x=t^2x-kt^3+\dfrac kt\Rightarrow k^2=t^2x^2-kt^3x+\dfrac ktx$. Divide by $t^2$:" "\n\n" r"$x^2-k\left(t-\dfrac1{t^3}\right)x-\dfrac{k^2}{t^2}=0$"),
  step("(e)(ii)", r"Product of roots", ["(M1)", "A1", "A1"], r"One root is $x_A=kt$, and the product of roots is $-\dfrac{k^2}{t^2}$, so $x_B=-\dfrac{k}{t^3}$, and $y_B=\dfrac{k^2}{x_B}=-kt^3$." "\n\n" r"$\mathrm B\left(-\dfrac k{t^3},-kt^3\right)$"),
  step("(f)", r"Point C", ["A1"], r"By symmetry of $F$ about O, $\mathrm C\left(-kt,-\dfrac kt\right)$."),
  step("(f)", r"Gradients", ["M1", "A1", "A1"], r"$m_{AC}=\dfrac{\frac kt-\left(-\frac kt\right)}{kt-(-kt)}=\dfrac1{t^2}$" "\n\n" r"$m_{BC}=\dfrac{-\frac kt-\left(-kt^3\right)}{-kt-\left(-\frac k{t^3}\right)}=\dfrac{k\left(t^4-1\right)/t}{-k\left(t^4-1\right)/t^3}=-t^2$ (as $t\ne\pm1$)"),
  step("(f)", r"Perpendicular", ["M1", "A1"], r"$m_{AC}\times m_{BC}=\dfrac1{t^2}\times\left(-t^2\right)=-1$, so $[\mathrm{BC}]\perp[\mathrm{CA}]$ and $\mathrm{B\hat CA}$ is a right angle."),
 ],
 final=r"(b) $m>0$; (c) $m=1$; $m>0$, $m\ne1$; (e) $\mathrm B\left(-\frac k{t^3},-kt^3\right)$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=29, subtopic="AHL 5.17", difficulty="Hard", pdf_page=7, secondary=["SL 2.9", "AHL 5.18", "SL 1.7"],
 statement=r"**In this question researchers are trying to find the most accurate model to use when modelling a population of wolves.**" "\n\n"
 r"Historically, a population of wolves in an area had a stable size of $200$. After some years of disruption, the population was reduced to $40$ wolves. At this point, the area became a protected space and the population began to grow again. Researchers wish to model the size of the wolf population, $x$, as a function of $t$, the time in years since the area became protected." "\n\n"
 r"Initially, the researchers consider using the logistic model $x=\dfrac{L}{1+C\mathrm e^{-kt}}$, where $L,C,k\in\mathbb R^+$. The researchers decide to let $L=200$. At $t=0$ the population is $40$; at $t=5$ it has increased to $70$." "\n\n"
 r"An alternative model is the Gompertz model. When applied by the researchers to the wolf population, this model satisfies the differential equation $\dfrac{\mathrm dx}{\mathrm dt}=ax\ln\left(\dfrac{200}{x}\right)$, $a\in\mathbb R^+$." "\n\n"
 r"Consider the function $f(x)=\ln(\ln200-\ln x)$, where $0<x<200$." "\n\n"
 r"After 10 years, the wolf population is measured and is found to be $85$." "\n\n"
 r"By tracking individual wolves, the researchers find that about $3\%$ of the wolf population emigrate from the protected area each year. The adapted Gompertz model satisfies $\dfrac{\mathrm dx}{\mathrm dt}=0.0855x\ln\left(\dfrac{200}{x}\right)-0.03x$.",
 parts=[P("(a)(i)", 1, r"State the assumption being made in assuming $L=200$."),
        P("(a)(ii)", 2, r"Find the value of $C$."),
        P("(a)(iii)", 2, r"Find the value of $k$."),
        P("(a)(iv)", 2, r"Use your model to predict the size of the wolf population $10$ years after the area became protected. Give your answer correct to the nearest whole number."),
        P("(b)(i)", 1, r"Write down the value of $\dfrac{\mathrm dx}{\mathrm dt}$ when $x=200$."),
        P("(b)(ii)", 1, r"Interpret your answer to part (b)(i) in context."),
        P("(b)(iii)", 2, r"Show that $f'(x)=-\dfrac1{x\ln\left(\frac{200}x\right)}$."),
        P("(b)(iv)", 5, r"Hence, use separation of variables to show that the general solution of $\dfrac{\mathrm dx}{\mathrm dt}=ax\ln\left(\dfrac{200}x\right)$, where $0<x<200$, can be written as $\ln x=\ln200-A\mathrm e^{-at}$, where $A$ is an arbitrary positive constant."),
        P("(b)(v)", 2, r"Use the size of the wolf population at $t=0$ to find the value of $A$. Give your answer in the form $A=\ln p$, where $p\in\mathbb Z^+$."),
        P("(b)(vi)", 2, r"Use the size of the wolf population at $t=5$ to show that $a=0.0855$, correct to three significant figures."),
        P("(b)(vii)", 3, r"Use the Gompertz model to predict the size of the wolf population at $t=10$. Give your answer correct to the nearest whole number."),
        P("(c)", 1, r"Comment on the predictions made by the two models."),
        P("(d)(i)", 4, r"Use Euler's method, with a step size of $0.5$ years and an initial value of $x_0=70$ when $t=5$, to find an estimate for the size of the wolf population when $t=10$. Give your answer correct to the nearest whole number."),
        P("(d)(ii)", 1, r"Comment on your answer.")],
 steps=[
  step("(a)(i)", r"Assumption", ["R1"], r"The long-term (stable) population will be the same as it was before the reduction."),
  step("(a)(ii)", r"Use $t=0$", ["M1", "A1"], r"$40=\dfrac{200}{1+C}\Rightarrow C=4$"),
  step("(a)(iii)", r"Use $t=5$", ["M1", "A1"], r"$70=\dfrac{200}{1+4\mathrm e^{-5k}}\Rightarrow\mathrm e^{-5k}=\dfrac{130}{280}\Rightarrow k=-\dfrac15\ln\dfrac{13}{28}=0.153451\ldots\approx0.153$"),
  step("(a)(iv)", r"Predict", ["M1", "A1"], r"$x=\dfrac{200}{1+4\mathrm e^{-10(0.153451\ldots)}}=107.397\ldots\approx107$ wolves"),
  step("(b)(i)", r"Substitute", ["A1"], r"$\ln1=0$, so $\dfrac{\mathrm dx}{\mathrm dt}=0$."),
  step("(b)(ii)", r"Interpret", ["R1"], r"At $200$ wolves the population is stable: $200$ is the equilibrium population."),
  step("(b)(iii)", r"Chain rule", ["M1", "A1"], r"$f'(x)=\dfrac1{\ln200-\ln x}\times\left(-\dfrac1x\right)=-\dfrac1{x\ln\left(\frac{200}x\right)}$"),
  step("(b)(iv)", r"Separate", ["M1", "A1"], r"$\displaystyle\int\frac{-1}{x\ln\left(\frac{200}x\right)}\,\mathrm dx=\int-a\,\mathrm dt$"),
  step("(b)(iv)", r"Integrate using (iii)", ["A1", "A1", "A1"], r"$\ln(\ln200-\ln x)=-at+c\Rightarrow\ln200-\ln x=\mathrm e^c\mathrm e^{-at}=A\mathrm e^{-at}$ with $A=\mathrm e^c>0$, so $\ln x=\ln200-A\mathrm e^{-at}$."),
  step("(b)(v)", r"Initial value", ["(A1)", "A1"], r"$\ln40=\ln200-A\Rightarrow A=\ln5$ ($p=5$)"),
  step("(b)(vi)", r"Use $t=5$", ["M1", "A1"], r"$\ln70=\ln200-\ln5\,\mathrm e^{-5a}\Rightarrow a=\dfrac15\ln\left(\dfrac{\ln5}{\ln(200/70)}\right)=0.0854528\ldots\approx0.0855$"),
  step("(b)(vii)", r"Predict", ["M1", "A1", "A1"], r"$\ln x=\ln200-\ln5\,\mathrm e^{-10(0.0854528\ldots)}\Rightarrow x=100.839\ldots\approx101$ wolves"),
  step("(c)", r"Compare with $85$", ["R1"], r"Both models overestimate the actual population of $85$, but the Gompertz model ($101$) is closer than the logistic model ($107$)."),
  step("(d)(i)", r"Euler's method", ["M1", "A1", "M1", "A1"], r"$x_{n+1}=x_n+0.5\left(0.0855x_n\ln\left(\dfrac{200}{x_n}\right)-0.03x_n\right)$ with $x_0=70$, for $10$ steps from $t=5$ to $t=10$: $x\approx89.428\ldots\approx89$ wolves.", gdc=r"Use a recursive sequence or spreadsheet with $10$ steps."),
  step("(d)(ii)", r"Comment", ["R1"], r"$89$ is much closer to the observed $85$ than either earlier model, so including emigration gives a more accurate model."),
 ],
 final=r"(a) $C=4$, $k=0.153$, $107$; (b) $0$; $A=\ln5$; $101$; (d) $89$", ms_notes=r"")

PROBLEMS = [Q1, Q2]
