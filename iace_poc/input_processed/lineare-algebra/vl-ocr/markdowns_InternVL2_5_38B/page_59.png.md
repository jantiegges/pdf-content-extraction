```markdown
# Lineare Gleichungssysteme
## Lösbarkeit linearer Gleichungssysteme

**Zusammenfassung:** Es können somit genau drei Fälle eintreten:

- \( A\vec{x} = \vec{b} \) besitzt **keine** Lösung, d. h. \( \vec{b} \notin \mathcal{R}(A) \) (kann nur bei inhomogenen LGS passieren).

- \( A\vec{x} = \vec{b} \) besitzt **genau eine** Lösung, d. h. \( \vec{b} \in \mathcal{R}(A) \) und \(\text{rang}(A) = n\).  
  Dieser Fall kann nur für \( m \geq n \) eintreten (mindestens so viele Gleichungen wie Unbekannte).

- \( A\vec{x} = \vec{b} \) besitzt **unendlich viele** Lösungen, d. h. \( \vec{b} \in \mathcal{R}(A) \) und \(\text{rang}(A) < n\).  
  Mit einer beliebigen Lösung \( \vec{x}_0 \) erhält man als Lösungsmenge  
  \( \vec{x}_0 + \mathcal{N}(A) = \vec{x}_0 + \{\text{alle Lösungen von } A\vec{x} = 0\} \).

Lineare Gleichungssysteme mit mehr als einer, aber nur endlich vielen Lösungen existieren nicht.
```

[image-1:Slide on linear equation systems summarizing the solvability of linear systems]
```markdown
image-1
```