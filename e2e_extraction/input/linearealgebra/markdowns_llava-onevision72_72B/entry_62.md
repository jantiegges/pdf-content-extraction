# Entry 62

# Lineare Gleichungssysteme
## Exakte Beschreibung des Verfahrens

### Schritt 1:
- Ist \(a_{1,1} = 0\), so sucht man in der ersten Spalte nach einem Eintrag \(a_{j,1} \neq 0\).
  - Existiert ein solcher, tausche Zeilen 1 und j.
  - Ist \(a_{1,1} \neq 0\) und der erste Punkt war nicht erfüllt, so existiert in der ersten Spalte ein Eintrag \(a_{1,k} \neq 0\).
    - Tausche Zeilen 1 und k; merke wie die Unbekannten umnummeriert werden.
- Ist \(a_{1,1} \neq 0\), so erzeuge unterhalb von \(a_{1,1}\) lauter Nullen durch Addition des jeweils \(-\frac{a_{i,1}}{a_{1,1}}\) mal der ersten Zeile zur Zeile i.
  - Die erste Zeile und Spalte von \(\hat{A}\) ist damit ermittelt und wird nicht mehr angerast.

### Schritt 2 etc.:
Nach Aufklärung der Voraussetzungen (S. 160) wird nun mit der ersten Zeile und Spalte reduzierte Matrix analog verfahren usw.

Oliver Ernst (Numerische Mathematik)
Mathematik I
Wintersemester 2015/16
161 / 303