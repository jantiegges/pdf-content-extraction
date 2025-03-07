# Entry 62

```markdown
# Lineare Gleichungssysteme
## Exakte Beschreibung des Verfahrens

### Schritt 1:
- Ist \( a_{1,1} = 0 \), so suche in der ersten Spalte nach einem Eintrag \( a_{j,1} \neq 0 \).
  Existiert ein solcher, tausche Zeilen 1 und \( j \).
- Ist \( a_{1,1} = 0 \) und der erste Punkt war nicht erfolgreich, so existiert in der ersten Zeile ein Eintrag \( a_{1,k} \neq 0 \).
  Tausche in diesem Fall Spalten 1 und \( k \); merke wie die Unbekannten umnummeriert wurden,
- Ist jetzt \( \tilde{a}_{1,1} \neq 0 \), so erzeuge unterhalb von \( \tilde{a}_{1,1} \) lauter Nullen durch Addition des jeweils \( \left(-\frac{\tilde{a}_{i,1}}{\tilde{a}_{1,1}}\right) \)-fachen der ersten Zeile zur Zeile \( i \).
  Die erste Zeile und Spalte von \( [\tilde{A} | \tilde{b}] \) ist damit ermittelt und wird nicht mehr angefasst.

### Schritt 2 etc.:
Nach Ausführung der Vorarbeit (S. 160) wird nun mit der um die erste Zeile und Spalte reduzierten Matrix analog verfahren usw.

---

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
161 / 303
```