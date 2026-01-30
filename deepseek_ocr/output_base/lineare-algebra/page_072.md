<|ref|>text<|/ref|><|det|>[[26, 177, 981, 280]]<|/det|>
Fehlt in (3.4) der Block \(R\), so ist das Gleichungssystem \(\tilde{A}\vec{x} = \vec{b}\) äquivalent zu \(I_n\vec{x} = \tilde{b}\). Es gibt eine eindeutige Lösung, die man direkt ablesen kann: 

<|ref|>equation<|/ref|><|det|>[[461, 313, 544, 369]]<|/det|>
\[ \vec{x} = \tilde{\vec{b}}. \]

<|ref|>text<|/ref|><|det|>[[26, 404, 981, 500]]<|/det|>
Ist das Gleichungssystem äquivalent zu \([I_r R] \vec{x} = \tilde{\vec{b}}\) mit \(r < n\), so teilt man \(\vec{x}\) in zwei Teile \(\vec{x}^1 = [x_1, \ldots, x_r]^T\) und \(\vec{x}^2 = [x_{r+1}, \ldots, x_n]^T\). 

<|ref|>text<|/ref|><|det|>[[26, 519, 925, 562]]<|/det|>
Die Variablen \(x_{r+1}, \ldots, x_n\) können als Parameter frei gewählt werden. Wegen 

<|ref|>equation<|/ref|><|det|>[[293, 595, 714, 686]]<|/det|>
\[ \tilde{\vec{b}} = \begin{bmatrix} I_r & R \end{bmatrix} \begin{bmatrix} \vec{x}^1 \\ \vec{x}^2 \end{bmatrix} = \vec{x}^1 + R\vec{x}^2 \]

<|ref|>text<|/ref|><|det|>[[26, 721, 515, 772]]<|/det|>
ist die Lösung von \(\tilde{A}\vec{x} = \tilde{\vec{b}}\) gegeben durch 

<|ref|>equation<|/ref|><|det|>[[135, 801, 870, 899]]<|/det|>
\[ \mathcal{L} = \left\{ \vec{x} = \begin{bmatrix} \vec{x}^1 \\ \vec{x}^2 \end{bmatrix} : \vec{x}^2 \in \mathbb{R}^{n-r} \text{ beliebig und } \vec{x}^1 = \tilde{\vec{b}} - R\vec{x}^2 \right\}. \]