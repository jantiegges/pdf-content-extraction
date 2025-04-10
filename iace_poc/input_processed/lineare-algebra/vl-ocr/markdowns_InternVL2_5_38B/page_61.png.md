```markdown
# Lineare Gleichungssysteme
## Berechnung der Lösung

Zunächst erzeugen wir aus der Koeffizientenmatrix \( A \in \mathbb{K}^{m \times n} \) und der rechten Seite \( b \in \mathbb{K}^m \) die **erweiterte Koeffizientenmatrix** \([A \mid \vec{b}]\). Diese enthält die vollständige Information über das betrachtete LGS.

---

### Satz 3.20

Die folgenden **elementaren Umformungen** der erweiterten Koeffizientenmatrix verändern die Lösungsmenge eines linearen Gleichungssystems nicht:

- Multiplikation einer Gleichung (Zeile) mit \( \lambda \in \mathbb{K}, \lambda \neq 0 \),
- Addition des Vielfachen einer Gleichung (Zeile) zu einer anderen Gleichung (Zeile),
- Vertauschung von zwei Gleichungen (Zeilen),
- Umnummierung von zwei Unbekannten (Vertauschung von zwei Spalten). Hier muss man sich allerding merken, welche Unbekannten man umnummierierte hat.
```

[image-1:Slide on linear equation systems and elementary transformations of the augmented coefficient matrix]