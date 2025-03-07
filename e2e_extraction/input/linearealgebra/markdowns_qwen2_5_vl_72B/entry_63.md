# Entry 63

# Lineare Gleichungssysteme

## Ermittlung der Lösung

Im Falle der Existenz einer Lösung steht am Ende des Gauß-Algorithmus ein äquivalentes System der Form

$\left[\begin{array}{ccccccccc}\tilde{a}_{1,1} & \tilde{a}_{1,2} & \tilde{a}_{1,3} & \ldots & \tilde{a}_{1, r} & \tilde{a}_{1, r+1} & \ldots & \tilde{a}_{1, n} \\0 & \tilde{a}_{2,2} & \tilde{a}_{2,3} & \ldots & \tilde{a}_{2, r} & \tilde{a}_{2, r+1} & \ldots & \tilde{a}_{2, n} \\0 & 0 & \tilde{a}_{3,3} & \ldots & \tilde{a}_{3, r} & \tilde{a}_{3, r+1} & \ldots & \tilde{a}_{3, n} \\\vdots & \vdots & \vdots & \ddots & \vdots & \vdots & & \vdots \\0 & 0 & 0 & \ldots & \tilde{a}_{r, r} & \tilde{a}_{r, r+1} & \ldots & \tilde{a}_{r, n}\end{array}\right]\left[\begin{array}{c}x_{1} \\x_{2} \\\vdots \\x_{n}\end{array}\right]=\left[\begin{array}{c}b_{1} \\b_{2} \\b_{3} \\\vdots \\b_{r}\end{array}\right] .$

Die Variablen $x_{r+1}, \ldots, x_{n}$ können als Parameter frei gewählt werden $\left(x_{r+1}=\lambda_{r+1}, \ldots, x_{n}=\lambda_{n}\right)$.

Die anderen Variablen $x_{r}, x_{r-1}, \ldots, x_{1}$ lassen sich dann bestimmen, indem man die Gleichungen von unten her sukzessive auflöst.

**Achtung:** Umnummerierungen muss man natürlich berücksichtigen!
