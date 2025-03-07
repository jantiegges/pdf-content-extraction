# Entry 66

```markdown
# Lineare Gleichungssysteme
## Gauß-Jordan-Algorithmus

Beim **Gauß-Jordan-Algorithmus** wird das LGS \( A\vec{x} = \vec{b}, A \in \mathbb{K}^{m \times n} \), ebenso in ein äquivalentes System mit Trapezform überführt.

Allerdings führt man die Umformungen noch weiter und erzeugt schließlich eine Matrix \([ \tilde{A} | \vec{b} ]\), in der \(\tilde{A}\) folgende Blockstruktur besitzt:

\[
\tilde{A} = [I_r \ R] = \begin{bmatrix}
1 & 0 & \cdots & 0 & * & \cdots & * \\
0 & 1 & \cdots & 0 & * & \cdots & * \\
\vdots & \vdots & \ddots & \vdots & \vdots & \ddots & \vdots \\
0 & 0 & \cdots & 1 & * & \cdots & *
\end{bmatrix}.
\]

Dabei ist \(I_r\) die \(r\)-dimensionale Einheitsmatrix und \(R \in \mathbb{K}^{r \times (n-r)}\) eine beliebige Restmatrix, die auch entfallen kann.

Wir wollen hier nur den Fall betrachten, dass \(A\vec{x} = \vec{b}\) eindeutig lösbar ist (\(r = n\)). Das Gleichungssystem wird dann in ein äquivalentes System \(I_n\vec{x} = \tilde{\vec{b}}\) überführt, dessen Lösung \(\vec{x} = \tilde{\vec{b}}\) direkt abgelesen werden kann.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
165 / 303
```