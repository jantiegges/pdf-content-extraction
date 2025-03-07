# Entry 68

# Lineare Gleichungssysteme

Symbolischer Fortgang des Gauß-Jordan-Algorithmus

(A quadratisch mit vollem Rang)

$\left[\begin{array}{ccccc|c} 1 & * & * & \ldots & * & * \\ 0 & * & * & \ldots & * & * \\ 0 & * & * & \ldots & * & * \\ \vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\ 0 & * & * & \ldots & * & * \\ 0 & * & * & \ldots & * & * \end{array}\right] \rightarrow\left[\begin{array}{ccccc|c} 1 & 0 & * & \ldots & * & * \\ 0 & 1 & * & \ldots & * & * \\ 0 & 0 & * & \ldots & * & * \\ \vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\ 0 & 0 & * & \ldots & * & * \\ 0 & 0 & * & \ldots & * & * \end{array}\right]$

$\rightarrow \ldots \rightarrow\left[\begin{array}{cccccc|c} 1 & 0 & 0 & \ldots & 0 & 0 & * \\ 0 & 1 & 0 & \ldots & 0 & 0 & * \\ 0 & 0 & 1 & \ldots & 0 & 0 & * \\ \vdots & \vdots & \vdots & \ddots & \vdots & \vdots & \vdots \\ 0 & 0 & 0 & \ldots & 1 & 0 & * \\ 0 & 0 & 0 & \ldots & 0 & 1 & * \end{array}\right]$

Bei Bedarf können auch mehrere rechte Seiten parallel mitgeführt werden.
