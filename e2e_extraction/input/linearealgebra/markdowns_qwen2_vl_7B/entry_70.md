# Entry 70

```markdown
# Lineare Gleichungssysteme

Bestimmung der Lösung im Gauß-Jordan-Algorithmus

Fehlt in (3.4) der Block \( R \), so ist das Gleichungssystem \( A \vec{x} = \vec{b} \) äquivalent zu \( I_n \vec{x} = \vec{b} \). Es gibt eine eindeutige Lösung, die man direkt ablesen kann:
\[
\vec{x} = \vec{\tilde{b}}.
\]

Ist das Gleichungssystem äquivalent zu \([ I_r \quad R ] \vec{x} = \vec{\tilde{b}}\) mit \( r < n \), so teilt man \(\vec{x}\) in zwei Teile \(\vec{x}^1 = [x_1, \ldots, x_r]^T\) und \(\vec{x}^2 = [x_{r+1}, \ldots, x_n]^T\).

Die Variablen \( x_{r+1}, \ldots, x_n \) können als Parameter frei gewählt werden. Wegen
\[
\vec{\tilde{b}} = \left[ \begin{array}{cc} I_r & R \end{array} \right] \left[ \begin{array}{c} \vec{x}^1 \\ \vec{x}^2 \end{array} \right] = \vec{x}^1 + R \vec{x}^2
\]
ist die Lösung von \( A \vec{x} = \vec{b} \) gegeben durch
\[
\mathcal{L} = \left\{ \vec{x} = \left[ \begin{array}{c} \vec{x}^1 \\ \vec{x}^2 \end{array} \right] : \vec{x}^2 \in \mathbb{R}^{n-r} \text{ beliebig und } \vec{x}^1 = \vec{\tilde{b}} - R \vec{x}^2 \right\}.
\]
```