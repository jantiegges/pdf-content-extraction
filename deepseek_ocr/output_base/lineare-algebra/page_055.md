<|ref|>sub_title<|/ref|><|det|>[[23, 31, 451, 85]]<|/det|>
# Lineare Gleichungssysteme 

<|ref|>text<|/ref|><|det|>[[23, 92, 400, 127]]<|/det|>
Lösbarkeit linearer Gleichungssysteme 

<|ref|>text<|/ref|><|det|>[[28, 175, 978, 264]]<|/det|>
Ein homogenes System besitzt immer (mindestens) eine Lösung, nämlich \(\vec{x} = \vec{0}\).
Die Lösungsmenge von \(A\vec{x} = \vec{0}\) ist gerade der Kern \(\mathcal{N}(A)\) von \(A\). 

<|ref|>text<|/ref|><|det|>[[28, 285, 978, 370]]<|/det|>
Bei inhomogenen Systemen ist die Sache komplizierter. Wir beginnen mit folgendem Ergebnis: 

<|ref|>sub_title<|/ref|><|det|>[[23, 424, 164, 466]]<|/det|>
## Satz 3.18 

<|ref|>text<|/ref|><|det|>[[28, 491, 912, 590]]<|/det|>
Ist \(A \in \mathbb{K}^{m \times n}\) und ist \(\vec{b} \in \mathcal{R}(A)\), d. h. es gibt (mindestens) ein \(\vec{x}_0 \in \mathbb{K}^n\) mit \(A\vec{x}_0 = \vec{b}\), dann gilt 

<|ref|>equation<|/ref|><|det|>[[214, 618, 976, 727]]<|/det|>
\[ \begin{aligned} \{\vec{x} \in \mathbb{K}^n : A\vec{x} = \vec{b}\} &= \{\vec{x}_0\} + \mathcal{N}(A) \\ &= \{\vec{x}_0 + \vec{y} : y \in \mathcal{N}(A)\}. \end{aligned} \quad (3.3) \]