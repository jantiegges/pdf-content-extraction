## Lineare Gleichungssysteme

## Gauß-Jordan-Algorithmus

Beim Gauß-Jordan-Algorithmus wird das LGS A x = ¯ b , A ∈$\_{K}$ m × n , ebenfalls in ein ¯ aquivalentes System mit Trapezform überführt.

Allerdings führt man die Umformungen noch weiter und erzeugt schließlich eine Matrix [ ¯ A | ¯ b ] , in der ¯ A folgende Blockstruktur besitzt:

$$\widetilde { A } = [ I _ { r } \, R ] = \begin{bmatrix} 1 & 0 & \dots & 0 & * & \dots & * \\ 0 & 1 & \dots & 0 & * & \dots & * \\ \vdots & \vdots & \ddots & \vdots & \vdots & \vdots \\ 0 & 0 & \dots & 1 & * & \dots & * \end{bmatrix}$$

Dabei ist I$\_{r}$ die r -dimensionale Einheitsmatrix und R ∈$\_{K}$ r × ( n - r ) eine beliebige Restmatrix, die auch entfallen kann

Wir wollen hier nur den Fall betrachten, dass A ¯ x = ¯ b eindeutig lösbar ist ( r = n ) .

Das Gleichungssystem wird dann in ein äquivalentes System I$\_{n}$ ¯ x = ¯ b überführt, dessen Lösung ¯ x = ¯ b direkt abgelesen werden kann.

Oliver Ernst (Numerische Mathematik)

Mathematik I

Wintererersemester 2015/16

165 / 303