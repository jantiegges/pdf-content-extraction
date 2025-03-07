# Entry 62

```markdown
# Lineare Gleichungssysteme
## Exakte Beschreibung des Verfahrens

### Schritt 1:
- Ist \( a_{1,1} = 0 \), so suche in der ersten Spalte nach einem Eintrag \( a_{j,1} \neq 0 \).
- Ist \( a_{1,1} = 0 \) und der erste Punkt war nicht erfolgreich, so existiert in der ersten Zeile ein anderes \( a_{1,k} \neq 0 \).
- Merke wie die Unbekannten umnummeriert werden.
- Ist jetzt \( \tilde{a}_{1,1} \neq 0 \), so berechne unterhalb von \( \tilde{a}_{i,1} \)-lauter Nullen durch Addition des jeweils \( \left( -\frac{\tilde{a}_{i,1}}{\tilde{a}_{1,1}} \right) \)-Fachens der ersten Zeile zur Zeile \( i \).

Die erste Zeile und Spalte von \([A | \tilde{b}] \) ist damit ermittelt und wird nicht mehr angefangen.

### Schritt 2 etc.:
- Nach Ausführung der Voraussetzung (S. 160) wird nun mit der um die erste Zeile und reduzierten Matrix analog verfahren.

Oliver Ernst (Numerische Mathematik)  
Wintersemester 2015/16  
161 / 303
```