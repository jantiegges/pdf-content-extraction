## Lineare Gleichungssysteme

Bestimmung der Lösung im Gauß-Jordan-Algorithmus

Fehlt in (3.4) der Block R , so ist das Gleichungssystem A x = ¯ b ¯ aquivalent zu I$\_{n}$ ¯ x = ¯ b . Es gibt eine eindeutige Lösung, die man direkt ablesen kann:

$$\widetilde { x } ^ { \prime } = b.$$

Ist das Gleichungssystem ¯ aquivalent zu [ I$\_{r}$ R ] x = ¯ b mit r

Die Variablen x$\_{r}$$\_{+1}$ , . . . , x$\_{n}$ können als Parameter frei gewählt werden. Wegen

$$\widetilde { b } = \left [ \begin{array} { c c } I _ { r } & R \\ & \end{array} \right ] \left [ \begin{array} { c } \vec { x } ^ { 1 } \\ \vec { x } ^ { 2 } \\ \end{array} \right ] = \vec { x } ^ { 1 } + R \vec { x } ^ { 2 }$$

ist die Lösung von A x = ¯ b gegeben durch

$$\mathcal { L } = \left \{ \vec { x } = \left [ \begin{array} { c } \vec { x } ^ { 1 } \\ \vec { x } ^ { 2 } \end{array} \right ] \colon \vec { x } ^ { 2 } \in \mathbb { R } ^ { n - r } \, b e l i e b i g \, u n d \, \vec { x } ^ { 1 } = \vec { b } - R \vec { x } ^ { 2 } \right \}.$$

Oliver Ernst (Numerische Mathematik)

Mathematik I

Winterseermester 2015/16

168 / 303