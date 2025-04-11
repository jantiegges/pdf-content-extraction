```markdown
# Lineare Gleichungssysteme
## Exakte Beschreibung des Verfahrens

Vor jedem Einzelschritt werden zunächst alle Zeilen der Form

$$
0 \ 0 \ \ldots \ 0 \mid 0
$$

ersatzlos gestrichen.

Gibt es Zeilen der Form

$$
0 \ 0 \ \ldots \ 0 \mid \tilde{b}_j,
$$

(mit $\tilde{b}_j \neq 0$) so wird der Algorithmus abgebrochen; das LGS hat dann keine Lösung.

### Warum sind diese Schritte sinnvoll?
```