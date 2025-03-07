# Entry 69

```markdown
# Lineare Gleichungssysteme

Vorgehen im \( k \)-ten Schritt des Gauß-Jordan-Algorithmus (oder Spalten)

- Ist \( a_{k,k} = 0 \), dann tausche die Zeilen (oder Spalten) wie beim Gauß-Algorithmus, so dass \( \tilde{a}_{k,k} \neq 0 \).
- Teile nun die \( k \)-te Zeile durch \( \tilde{a}_{k,k} \), d.h. erzeuge eine 1 an Position \((k, k)\).
- Erzeuge unter- und oberhalb der Position \((k, k)\) in allen Zeilen Nullen durch Addition des jeweils \((-\tilde{a}_{i,k})\)-fachen der \( k \)-ten Zeile zur Zeile \( i \).

Wie beim Gauß-Algorithmus muss dabei über unterwegsenene Umnummerungen von Variablen (Spaltenvertauschung) sorgfältig bucheführt werden.

Oliver Ernst (Numerische Mathematik)  
Mathematik I  
Wintersemester 2015/16  
167 / 303
```