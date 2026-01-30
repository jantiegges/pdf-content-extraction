<|ref|>text<|/ref|><|det|>[[25, 199, 978, 282]]<|/det|>
Wir werden den axiomatischen Aufbau hier umgehen und für die Fälle mit \(n \le 3\) explizite Formeln angeben. Für \(n > 3\) definieren wir die Determinante induktiv. 

<|ref|>equation<|/ref|><|det|>[[113, 366, 888, 707]]<|/det|>
\[
\begin{align*}
n = 1 : \quad A &= \begin{bmatrix} a_{1,1} \end{bmatrix}, \quad \det(A) := a_{1,1}. \\
n = 2 : \quad A &= \begin{bmatrix} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{bmatrix}, \quad \det(A) := a_{1,1}a_{2,2} - a_{1,2}a_{2,1}. \\
n = 3 : \quad A &= \begin{bmatrix} a_{1,1} & a_{1,2} & a_{1,3} \\ a_{2,1} & a_{2,2} & a_{2,3} \\ a_{3,1} & a_{3,2} & a_{3,3} \end{bmatrix},
\end{align*}
\]

<|ref|>equation<|/ref|><|det|>[[209, 732, 833, 825]]<|/det|>
\[
\begin{align*}
\det(A) := +a_{1,1}a_{2,2}a_{3,3} + a_{1,2}a_{2,3}a_{3,1} + a_{1,3}a_{2,1}a_{3,2} \\
\qquad -a_{1,3}a_{2,2}a_{3,1} - a_{1,1}a_{2,3}a_{3,2} - a_{1,2}a_{2,1}a_{3,3}.
\end{align*}
\]