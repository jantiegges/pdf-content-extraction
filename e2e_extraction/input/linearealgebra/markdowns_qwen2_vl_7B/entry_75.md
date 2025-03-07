# Entry 75

Determinanten

Determinanten für \( n \leq 3 \)

Wir werden den axiomatischen Aufbau hier umgehen und für die Fälle mit \( n \leq 3 \) explizite Formeln angeben. Für \( n > 3 \) definieren wir die Determinante induktiv.

\[
\begin{aligned}
& n = 1: \quad A = \left[ \begin{array}{c} a_{1,1} \end{array} \right], \quad \operatorname{det}(A) := a_{1,1}. \\
& n = 2: \quad A = \left[ \begin{array}{cc} a_{1,1} & a_{1,2} \\ a_{2,1} & a_{2,2} \end{array} \right], \quad \operatorname{det}(A) := a_{1,1}a_{2,2} - a_{1,2}a_{2,1}. \\
& n = 3: \quad A = \left[ \begin{array}{ccc} a_{1,1} & a_{1,2} & a_{1,3} \\ a_{2,1} & a_{2,2} & a_{2,3} \\ a_{3,1} & a_{3,2} & a_{3,3} \end{array} \right], \\
& \operatorname{det}(A) := +a_{1,1}a_{2,2}a_{3,3} + a_{1,2}a_{2,3}a_{3,1} + a_{1,3}a_{2,1}a_{3,2} \\
& \qquad \qquad \qquad - a_{1,3}a_{2,2}a_{3,1} - a_{1,1}a_{2,3}a_{3,2} - a_{1,2}a_{2,1}a_{3,3}.
\end{aligned}
\]

Oliver Ernst (Numerische Mathematik) Mathematik I Wintersemester 2015/16 173 / 303