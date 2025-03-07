# Entry 55

# Lineare Gleichungssysteme
## Lösbarkeit linearer Gleichungssysteme

### Zusammenfassung: Es können somit genau drei Fälle einreten:
- \( A\vec{x} = \vec{b} \) besitzt keine Lösung, d.h. \(\vec{b} \notin \mathbb{R}(A)\) (kann nur bei inhomogenen LGS passieren).
- \( A\vec{x} = \vec{b} \) besitzt genau eine Lösung, d.h. \(\vec{b} \in \mathbb{R}(A)\) und \(\text{rang}(A) = n\). Dieser Fall kann nur für \( m \geq n \) einreten (mindenstens so viele Gleichungen wie Unbekannte).
- \( A\vec{x} = \vec{b} \) besitzt unendlich viele Lösungen, d.h. \(\vec{b} \in \mathbb{R}(A)\) und \(\text{rang}(A) < n\). Mit einer beliebigen Lösung \(\vec{x}_0\) erreicht man als Lösungsmenge \(\vec{x}_0 + \mathbb{N}(A)\) = \(\vec{x}_0 + \{\text{ alle Lösungen von } A\vec{x} = \vec{0}\} \).

Lineare Gleichungssysteme mit mehr als einer, aber nur endlich viele Lösungen existieren nicht.