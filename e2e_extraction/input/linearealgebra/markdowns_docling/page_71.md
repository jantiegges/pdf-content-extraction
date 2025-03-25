```
Lineare Gleichungssysteme
Vorgehen im k-ten Schritt des Gauß-Jordan-Algorithmus

• Ist a_k,k = 0, dann tausche die Zeilen (oder Spalten) wie beim Gauß-Algorithmus, so dass ˆ a_k,k ̸ = 0.
• Teile nun die k-te Zeile durch ˆ a_k,k , d. h. erzeuge eine 1 an Position ( k,k ).
• Erzeuge unter- und oberhalb der Position ( k,k ) in allen Zeilen Nullen durch Addition des jeweils ( - ˆ a_i,k )-fachen der k-ten Zeile zur Zeile i.

Wie beim Gauß-Algorithmus muss dabei über unterwegs vorgenommene Umnum- merierungen von Variablen (Spaltenvertauschungen) sorgfältig buchgeführt werden.



Oliver Ernst (Numerische Mathematik)                 Mathematik I                          Wintersemester 2015/16 167 / 303
```