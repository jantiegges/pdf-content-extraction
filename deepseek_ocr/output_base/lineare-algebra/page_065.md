<|ref|>sub_title<|/ref|><|det|>[[25, 179, 156, 218]]<|/det|>
Schritt 1: 

<|ref|>text<|/ref|><|det|>[[53, 251, 902, 335]]<|/det|>
- Ist \(a_{1,1} = 0\), so suche in der ersten Spalte nach einem Eintrag \(a_{j,1} \neq 0\).
Existiert ein solcher, tausche Zeilen 1 und \(j\). 

<|ref|>text<|/ref|><|det|>[[53, 351, 916, 437]]<|/det|>
- Ist \(a_{1,1} = 0\) und der erste Punkt war nicht erfolgreich, so existiert in der ersten Zeile ein Eintrag \(a_{1,k} \neq 0\) 

<|ref|>text<|/ref|><|det|>[[80, 447, 878, 529]]<|/det|>
Tausche in diesem Fall Spalten 1 und \(k\); merke wie die Unbekannten umnummeriert wurden, 

<|ref|>text<|/ref|><|det|>[[53, 543, 969, 637]]<|/det|>
- Ist jetzt \(\tilde{a}_{1,1} \neq 0\), so erzeuge unterhalb von \(\tilde{a}_{1,1}\) lauter Nullen durch Addition des jeweils \((-\frac{\tilde{a}_{i,1}}{\tilde{a}_{1,1}})\)-fachen der ersten Zeile zur Zeile \(i\). 

<|ref|>text<|/ref|><|det|>[[25, 668, 975, 761]]<|/det|>
Die erste Zeile und Spalte von \([\tilde{A} | \tilde{b}]\) ist damit ermittelt und wird nicht mehr angefasst. 

<|ref|>sub_title<|/ref|><|det|>[[25, 801, 216, 840]]<|/det|>
Schritt 2 etc.: 

<|ref|>text<|/ref|><|det|>[[25, 864, 975, 950]]<|/det|>
Nach Ausführung der Vorarbeiten (S. 160) wird nun mit der um die erste Zeile und Spalte reduzierten Matrix analog verfahren usw.