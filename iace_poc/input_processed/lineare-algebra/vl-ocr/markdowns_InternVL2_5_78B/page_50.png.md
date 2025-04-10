```markdown
# Matrizen und lineare Abbildungen

## Rang einer Matrix

### Satz 3.17

Für \( A \in \mathbb{K}^{m \times n} \) gilt

\[
\text{rang}(A) = \dim \mathcal{R}(A) = \dim \mathcal{R}\left(A^T\right).
\]

Die maximale Anzahl linear unabhängiger Spalten von \( A \) ist also gleich der maximalen Anzahl linear unabhängiger Zeilen, und beide stimmen mit dem Rang von \( A \) überein.

Insbesondere gilt

\[
\text{rang}(A) \leq \min\{m, n\}.
\]

Bestimmen Sie den Rang der Matrizen \( A = [1, 1] \) und \( B = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix} \).

### Anmerkung:

Effiziente Verfahren zur Rangbestimmung werden wir im nächsten Abschnitt kennenlernen.
```