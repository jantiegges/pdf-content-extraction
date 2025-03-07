# Entry 69

The content of the slide is as follows:

---

### Lineare Gleichungssysteme
Vorgehen im \( k \)-ten Schritt des Gauß-Jordan-Algorithmus

- Ist \( a_{k,k} = 0 \), dann tausche die Zeilen (oder Spalten) wie beim Gauß-Algorithmus, so dass \( \tilde{a}_{k,k} \neq 0 \).
- Teile nun die \( k \)-te Zeile durch \( \tilde{a}_{k,k} \), d.h. erzeuge eine 1 an Position \( (k,k) \).
- Erzeuge unter- und oberhalb der Position \( (k,k) \) in allen Zeilen Nullen durch Addition des jeweils \( (-\tilde{a}_{i,k}) \)-fachen der \( k \)-ten Zeile zur Zeile \( i \).

Wie beim Gauß-Algorithmus muss dabei über unterwegs vorgenommene Umnummerierungen von Variablen (Spaltenvertauschungen) sorgfältig buchgeführt werden.

---

This slide describes the \( k \)-th step of the Gauß-Jordan elimination method for solving linear systems of equations. It outlines the steps to handle the case where the pivot element \( a_{k,k} \) is zero, which is similar to the Gauß elimination method.