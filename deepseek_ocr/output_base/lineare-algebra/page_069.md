<|ref|>text<|/ref|><|det|>[[25, 177, 978, 268]]<|/det|>
Beim Gauß-Jordan-Algorithmus wird das LGS \(\vec{A} \vec{x} = \vec{b}\), \(A \in \mathbb{K}^{m \times n}\), ebenfalls in ein äquivalentes System mit Trapezform überführt. 

<|ref|>text<|/ref|><|det|>[[25, 288, 978, 385]]<|/det|>
Allerdings führt man die Umformungen noch weiter und erzeugt schließlich eine Matrix \([\tilde{A} | \tilde{b}]\), in der \(\tilde{A}\) folgende Blockstruktur besitzt: 

<|ref|>equation<|/ref|><|det|>[[228, 416, 978, 623]]<|/det|>
\[ \tilde{A} = [I_r R] = \begin{bmatrix} 1 & 0 & \dots & 0 & * & \dots & * \\ 0 & 1 & \dots & 0 & * & \dots & * \\ \vdots & \vdots & \ddots & \vdots & \vdots & \vdots & \vdots \\ 0 & 0 & \dots & 1 & * & \dots & * \end{bmatrix}. \qquad (3.4) \]

<|ref|>text<|/ref|><|det|>[[25, 644, 978, 728]]<|/det|>
Dabei ist \(I_r\) die \(r\)-dimensionale Einheitsmatrix und \(R \in \mathbb{K}^{r \times (n-r)}\) eine beliebige Restmatrix, die auch entfallen kann 

<|ref|>text<|/ref|><|det|>[[25, 760, 978, 923]]<|/det|>
Wir wollen hier nur den Fall betrachten, dass \(\vec{A} \vec{x} = \vec{b}\) eindeutig lösbar ist (\(r = n\)). Das Gleichungssystem wird dann in ein äquivalentes System \(I_n \vec{x} = \vec{b}\) überführt, dessen Lösung \(\vec{x} = \vec{b}\) direkt abgelesen werden kann.