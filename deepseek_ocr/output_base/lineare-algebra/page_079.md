<|ref|>text<|/ref|><|det|>[[25, 177, 978, 265]]<|/det|>
Für Determinanten mit \(n \ge 4\) gehen wir induktiv vor, greifen also auf Determinanten geringerer Größe zurück. 

<|ref|>text<|/ref|><|det|>[[25, 300, 978, 392]]<|/det|>
Für \(i, j \in \{1, 2, \dots, n\}\) bezeichne \(A_{i,j} \in \mathbb{K}^{(n-1) \times (n-1)}\) diejenige Matrix, die durch Streichen der Zeile \(i\) und der Spalte \(j\) aus \(A\) entsteht. 

<|ref|>text<|/ref|><|det|>[[25, 430, 700, 471]]<|/det|>
Sei \(j\) nun ein beliebiger Spaltenindex. Dann definieren wir 

<|ref|>equation<|/ref|><|det|>[[293, 505, 978, 615]]<|/det|>
\[ \det(A) := \sum_{i=1}^{n} a_{i,j}(-1)^{i+j} \det(A_{i,j}) \quad (3.5) \]

<|ref|>text<|/ref|><|det|>[[25, 650, 898, 692]]<|/det|>
Diese Darstellung wird Laplace-Entwicklung nach der \(j\)-ten Spalte genannt.