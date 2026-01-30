<|ref|>sub_title<|/ref|><|det|>[[21, 31, 450, 85]]<|/det|>
# Lineare Gleichungssysteme 

<|ref|>text<|/ref|><|det|>[[21, 93, 357, 127]]<|/det|>
Gauß- vs. Gauß-Jordan-Verfahren 

<|ref|>text<|/ref|><|det|>[[25, 180, 978, 261]]<|/det|>
Ob man ein LGS mittels Gauß- oder Gauß-Jordan-Verfahren löst, ist letztlich Ge-
schmackssache. 

<|ref|>text<|/ref|><|det|>[[25, 287, 978, 370]]<|/det|>
Beim Gauß-Jordan-Verfahren spart man das Rückwärtseinsetzen, muss aber eine
höhere Anzahl elementarer Umformungen in Kauf nehmen. 

<|ref|>text<|/ref|><|det|>[[25, 394, 978, 519]]<|/det|>
Besonders vorteilhaft ist Gauß-Jordan jedoch dann, wenn es um die Lösung mehrerer
LGS mit gleicher Koeffizientenmatrix \(A \in \mathbb{R}^{n \times n}\), \(\operatorname{rang}(A) = n\), und verschiedenen
rechten Seiten geht: 

<|ref|>equation<|/ref|><|det|>[[277, 551, 731, 600]]<|/det|>
\[
A\vec{x} = \vec{b}_1, \quad A\vec{x} = \vec{b}_2, \quad \ldots, \quad A\vec{x} = \vec{b}_\ell
\]

<|ref|>text<|/ref|><|det|>[[25, 639, 848, 680]]<|/det|>
Diese Aufgabe ist gleichbedeutend mit der Lösung der Matrixgleichung 

<|ref|>equation<|/ref|><|det|>[[443, 719, 561, 758]]<|/det|>
\[
AX = B,
\]

<|ref|>text<|/ref|><|det|>[[25, 796, 978, 884]]<|/det|>
wobei \(X \in \mathbb{R}^{n \times \ell}\) gesucht ist, und \(B \in \mathbb{R}^{n \times \ell}\) als Spalten gerade die rechten Seiten \(\vec{b}_i\) enthält.