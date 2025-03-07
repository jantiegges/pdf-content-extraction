# Entry 55

The slide is titled "Lineare Gleichungssysteme" (Linear Equation Systems) and discusses the solvability of linear equation systems. It summarizes that there can be exactly three cases:

1. \( A\vec{x} = \vec{b} \) has no solution, i.e., \( \vec{b} \notin \mathcal{R}(A) \) (this can only happen with inhomogeneous LGS).
2. \( A\vec{x} = \vec{b} \) has exactly one solution, i.e., \( \vec{b} \in \mathcal{R}(A) \) and \( \text{rang}(A) = n \). This case can only occur for \( m \geq n \) (at least as many equations as unknowns).
3. \( A\vec{x} = \vec{b} \) has infinitely many solutions, i.e., \( \vec{b} \in \mathcal{R}(A) \) and \( \text{rang}(A) < n \). With a particular solution \( \vec{x}_0 \), the solution set is \( \vec{x}_0 + \mathcal{N}(A) = \vec{x}_0 + \{\text{all solutions of } A\vec{x} = \vec{0}\} \).

Linear equation systems with more than one but only finitely many solutions do not exist.

The slide is from a course on Numerical Mathematics by Oliver Ernst, part of the Mathematics I course, Winter semester 2015/16, slide 155 out of 303.