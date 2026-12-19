from common import *
B = dict(year=2025, session="May", paper="P3", tz="TZ2", section="B", calculator=True)
D = "assets/pages/math-aa/2025-May-P3-TZ2_p"

Q1 = problem(**B, qnum=1, marks=28, subtopic="AHL 2.13", difficulty="Hard", pdf_page=3, secondary=["AHL 5.18", "AHL 1.11", "AHL 2.14"],
 statement=r"**The following question explores features of a family of curves. The family is then linked to a homogeneous differential equation.**" "\n\n"
 r"Consider the curve given by $y=\dfrac{x\left(x^2-16\right)}{x^2+16}$." "\n\n"
 r"Now consider the general curve given by $y=\dfrac{x\left(x^2-A\right)}{x^2+A}$, where $A$ is a positive constant and $x\in\mathbb R$." "\n\n"
 r"Now consider the differential equation $x^2\dfrac{\mathrm dy}{\mathrm dx}=x(x+y)-y^2$, where $x\ne0$, $y\ne\pm x$. Using the substitution $y=vx$, the differential equation can be written as $x\dfrac{\mathrm dv}{\mathrm dx}=1-v^2$.",
 parts=[P("(a)(i)", 1, r"Sketch the curve $y=\dfrac{x\left(x^2-16\right)}{x^2+16}$ for $-10\le x\le10$."),
        P("(a)(ii)", 1, r"State the coordinates of the points where the curve crosses the $x$-axis."),
        P("(a)(iii)", 2, r"State the coordinates of the local maximum point and the coordinates of the local minimum point."),
        P("(b)", 2, r"State whether the function $f(x)=\dfrac{x\left(x^2-16\right)}{x^2+16}$ is odd, even or neither. Justify your answer."),
        P("(c)", 4, r"Given $f(x)=\dfrac{x\left(x^2-A\right)}{x^2+A}$, prove that $f'\left(\sqrt A\right)$ is independent of $A$."),
        P("(d)(i)", 2, r"Show that $x-\dfrac{2Ax}{x^2+A}\equiv\dfrac{x\left(x^2-A\right)}{x^2+A}$."),
        P("(d)(ii)", 1, r"Hence, determine the equation of the oblique asymptote to the curve."),
        P("(d)(iii)", 1, r"Write down the coordinates of a point on the curve where the oblique asymptote is parallel to the tangent to the curve at that point."),
        P("(e)", 5, r"Using partial fractions, show that $\displaystyle\int\frac1{1-v^2}\,\mathrm dv=\frac12\ln\left|\frac{A(1+v)}{1-v}\right|$, where $A$ is a positive constant."),
        P("(f)", 5, r"Hence, show that a solution to the original differential equation may be expressed in the form $x^2=\left|\dfrac{A(x+y)}{x-y}\right|$, where $A$ is a positive constant."),
        P("(g)", 4, r"Now consider only the case where $\dfrac{A(x+y)}{x-y}>0$. Show that a solution to the original differential equation is $y=\dfrac{x\left(x^2-A\right)}{x^2+A}$.")],
 steps=[
  step("(a)(i)", r"Sketch", ["A1"], r"A curve through the origin with rotational symmetry about $(0,0)$, a local maximum for $x<0$ and a local minimum for $x>0$, approaching the line $y=x$ for large $|x|$.", gdc=r"Graph $y=x(x^2-16)/(x^2+16)$ on $-10\le x\le10$."),
  step("(a)(ii)", r"$x$-intercepts", ["A1"], r"$(-4,0)$, $(0,0)$, $(4,0)$"),
  step("(a)(iii)", r"Turning points", ["A1", "A1"], r"Maximum $(-1.94,1.20)$; minimum $(1.94,-1.20)$"),
  step("(b)", r"Odd function", ["A1", "R1"], r"Odd, since $f(-x)=\dfrac{(-x)\left(x^2-16\right)}{x^2+16}=-f(x)$."),
  step("(c)", r"Quotient rule", ["M1", "A1"], r"$f(x)=\dfrac{x^3-Ax}{x^2+A}\Rightarrow f'(x)=\dfrac{\left(3x^2-A\right)\left(x^2+A\right)-2x\left(x^3-Ax\right)}{\left(x^2+A\right)^2}$"),
  step("(c)", r"Evaluate at $\sqrt A$", ["A1", "A1"], r"$f'\left(\sqrt A\right)=\dfrac{(2A)(2A)-0}{(2A)^2}=1$, which does not depend on $A$."),
  step("(d)(i)", r"Common denominator", ["M1", "A1"], r"$x-\dfrac{2Ax}{x^2+A}=\dfrac{x^3+Ax-2Ax}{x^2+A}=\dfrac{x\left(x^2-A\right)}{x^2+A}$"),
  step("(d)(ii)", r"Oblique asymptote", ["A1"], r"$\dfrac{2Ax}{x^2+A}\to0$ as $x\to\pm\infty$, so the oblique asymptote is $y=x$."),
  step("(d)(iii)", r"Gradient $1$", ["A1"], r"From (c), the gradient is $1$ at $x=\sqrt A$, where $y=0$: the point $\left(\sqrt A,0\right)$ (or $\left(-\sqrt A,0\right)$ by symmetry)."),
  step("(e)", r"Partial fractions", ["(M1)", "A1"], r"$\dfrac1{1-v^2}=\dfrac{1/2}{1+v}+\dfrac{1/2}{1-v}$"),
  step("(e)", r"Integrate", ["(M1)", "A1", "A1"], r"$\displaystyle\int\frac{1}{1-v^2}\,\mathrm dv=\frac12\ln|1+v|-\frac12\ln|1-v|+\frac12\ln A=\frac12\ln\left|\frac{A(1+v)}{1-v}\right|$, writing the constant as $\tfrac12\ln A$ with $A>0$."),
  step("(f)", r"Separate variables", ["(M1)", "A1"], r"$\displaystyle\int\frac{\mathrm dx}{x}=\int\frac{\mathrm dv}{1-v^2}\Rightarrow\ln|x|=\frac12\ln\left|\frac{A(1+v)}{1-v}\right|$"),
  step("(f)", r"Remove logs", ["(M1)", "A1"], r"$2\ln|x|=\ln\left|\dfrac{A(1+v)}{1-v}\right|\Rightarrow x^2=\left|\dfrac{A(1+v)}{1-v}\right|$"),
  step("(f)", r"Back-substitute $v=\frac yx$", ["A1"], r"$x^2=\left|\dfrac{A\left(1+\frac yx\right)}{1-\frac yx}\right|=\left|\dfrac{A(x+y)}{x-y}\right|$"),
  step("(g)", r"Remove the modulus", ["(A1)", "M1"], r"$x^2=\dfrac{A(x+y)}{x-y}\Rightarrow x^2(x-y)=A(x+y)\Rightarrow x^3-x^2y=Ax+Ay$"),
  step("(g)", r"Make $y$ the subject", ["M1", "A1"], r"$x^3-Ax=y\left(x^2+A\right)\Rightarrow y=\dfrac{x\left(x^2-A\right)}{x^2+A}$"),
 ],
 final=r"(a) intercepts $(-4,0),(0,0),(4,0)$; max $(-1.94,1.20)$, min $(1.94,-1.20)$; (b) odd; (c) $f'(\sqrt A)=1$; (d) $y=x$; $(\sqrt A,0)$", ms_notes=r"")

Q2 = problem(**B, qnum=2, marks=27, subtopic="AHL 3.16", difficulty="Hard", pdf_page=5, secondary=["AHL 3.13", "SL 3.4", "SL 3.2"], diagrams=[D + "5.png", D + "6.png", D + "7.png", D + "8.png"],
 statement=r"**The following question compares the distance and direction between cities on a flat surface to the distance and direction between cities on a sphere.**" "\n\n"
 r"Consider a model where the cities of Bogotá, Moscow, and Nairobi lie on a flat surface. In this model, Nairobi is $6000$ km due south of Moscow and Bogotá is $12\,500$ km due west of Nairobi (first diagram)." "\n\n"
 r"In reality, these three cities lie on the curved surface of the Earth. Now consider a curved model using a coordinate system $(x,y,z)$ with its origin, O, at the centre of the Earth. The units of this system are thousands of kilometres and the Earth is modelled as a sphere with radius $6000$ km. The North Pole, P, lies on the $z$-axis, and Nairobi, N, is modelled as being on the equator and lying on the $y$-axis. P has position vector $\vec{\mathrm{OP}}=\boldsymbol p=\begin{pmatrix}0\\0\\6\end{pmatrix}$ and N has position vector $\vec{\mathrm{ON}}=\boldsymbol n=\begin{pmatrix}0\\6\\0\end{pmatrix}$." "\n\n"
 r"Point A, which is also on the equator, has position vector $\boldsymbol a=\begin{pmatrix}6\\0\\0\end{pmatrix}$. P, N and A, and the arcs connecting them, form a spherical triangle. The angle at vertex A is defined as the angle between the vectors $\boldsymbol a\times\boldsymbol p$ and $\boldsymbol a\times\boldsymbol n$." "\n\n"
 r"Moscow, M, has position vector $\vec{\mathrm{OM}}=\boldsymbol m=\begin{pmatrix}0\\6\cos\theta\\6\sin\theta\end{pmatrix}$. The shortest distance between two points on the sphere lies along an arc of a circle on the sphere with centre O. In this model the shortest distance from Moscow to Nairobi is $6000$ km." "\n\n"
 r"Bogotá, B, is west of Nairobi and has position vector $\vec{\mathrm{OB}}=\boldsymbol b=\begin{pmatrix}6\sin120^\circ\\6\cos120^\circ\\0\end{pmatrix}$." "\n\n"
 r"The bearing from B to M is defined as the angle at vertex B in the spherical triangle containing B, M and P. It is given that $\boldsymbol b\times\boldsymbol p=\begin{pmatrix}36\cos120^\circ\\-36\sin120^\circ\\0\end{pmatrix}$.",
 parts=[P("(a)(i)", 2, r"In the flat model, find the distance from Bogotá to Moscow."),
        P("(a)(ii)", 3, r"Find the bearing of Moscow from Bogotá. Give your answer in degrees."),
        P("(b)(i)", 2, r"Use the scalar product to find the angle between $\boldsymbol p$ and $\boldsymbol n$."),
        P("(b)(ii)", 2, r"Show that the distance between P and N along the arc from P to N is $3000\pi$ km."),
        P("(c)(i)", 2, r"Find the vector $\boldsymbol a\times\boldsymbol p$."),
        P("(c)(ii)", 3, r"Show that the angle at vertex A in the spherical triangle is $90^\circ$."),
        P("(d)", 2, r"Show that $\theta=57.3^\circ$, correct to three significant figures."),
        P("(e)", 5, r"Find the shortest distance from Bogotá to Moscow on the sphere."),
        P("(f)", 6, r"Using the method from part (c), find the bearing from Bogotá to Moscow.")],
 steps=[
  step("(a)(i)", r"Pythagoras", ["(M1)", "A1"], r"$\sqrt{12500^2+6000^2}=13865.4\ldots\approx13\,900$ km"),
  step("(a)(ii)", r"Bearing", ["(M1)", "(M1)", "A1"], r"The bearing is measured clockwise from north: $\arctan\dfrac{12500}{6000}=64.3589\ldots^\circ$, so the bearing is $064.4^\circ$."),
  step("(b)(i)", r"Scalar product", ["M1", "A1"], r"$\boldsymbol p\cdot\boldsymbol n=0$, so the angle is $90^\circ$ $\left(\frac\pi2\right)$."),
  step("(b)(ii)", r"Arc length", ["(M1)", "A1"], r"$s=r\theta=6000\times\dfrac\pi2=3000\pi$ km"),
  step("(c)(i)", r"Cross product", ["(M1)", "A1"], r"$\boldsymbol a\times\boldsymbol p=\begin{pmatrix}0\\-36\\0\end{pmatrix}$"),
  step("(c)(ii)", r"Angle between normals", ["A1", "M1", "A1"], r"$\boldsymbol a\times\boldsymbol n=\begin{pmatrix}0\\0\\36\end{pmatrix}$ and $(\boldsymbol a\times\boldsymbol p)\cdot(\boldsymbol a\times\boldsymbol n)=0$, so the angle at A is $90^\circ$."),
  step("(d)", r"Arc of length 6", ["(M1)", "A1"], r"$6=6\theta\Rightarrow\theta=1$ radian $=57.2957\ldots^\circ\approx57.3^\circ$"),
  step("(e)", r"Angle BOM", ["(M1)", "(A1)", "(A1)"], r"$\cos\mathrm{B\hat OM}=\dfrac{\boldsymbol b\cdot\boldsymbol m}{36}=\dfrac{(6\cos120^\circ)(6\cos57.3^\circ)}{36}\Rightarrow\mathrm{B\hat OM}=105.673\ldots^\circ$ $(1.84434\ldots$ rad$)$"),
  step("(e)", r"Arc length", ["(M1)", "A1"], r"$s=6\times1.84434\ldots=11.0660\ldots\approx11.1$ thousand km ($11\,100$ km)"),
  step("(f)", r"Normal to plane BOM", ["(M1)", "A1"], r"$\boldsymbol b\times\boldsymbol m=\begin{pmatrix}36\cos120^\circ\sin57.3^\circ\\-36\sin120^\circ\sin57.3^\circ\\36\sin120^\circ\cos57.3^\circ\end{pmatrix}=\begin{pmatrix}-15.1464\\-26.2344\\16.8449\end{pmatrix}$"),
  step("(f)", r"Angle between normals", ["(M1)", "(A1)", "(A1)", "A1"], r"$\cos\theta=\dfrac{(\boldsymbol b\times\boldsymbol m)\cdot(\boldsymbol b\times\boldsymbol p)}{|\boldsymbol b\times\boldsymbol m||\boldsymbol b\times\boldsymbol p|}=\dfrac{1090.54\ldots}{34.6614\ldots\times36}$, so the bearing is $029.1^\circ$ $(29.0770\ldots^\circ)$."),
 ],
 final=r"(a) $13\,900$ km, $064.4^\circ$; (b) $90^\circ$; (c) $\begin{pmatrix}0\\-36\\0\end{pmatrix}$; (e) $11\,100$ km; (f) $029.1^\circ$", ms_notes=r"In (f), using $\boldsymbol m\times\boldsymbol b$ instead of $\boldsymbol b\times\boldsymbol m$ earns at most 4 of the 6 marks.")

PROBLEMS = [Q1, Q2]
