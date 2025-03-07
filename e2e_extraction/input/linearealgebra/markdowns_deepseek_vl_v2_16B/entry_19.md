# Entry 19



```latex
\documentclass{beamer}
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\usetikzlibrary{shapes.geometric}
\usetikzlibrary{calc}

\begin{document}

\begin{frame}
\frametitle{Vektorräume}
\begin{columns}
\column{.6\textwidth}
\begin{block}{Beispiele für Dimension eines Vektorraums}
\begin{itemize}
\item $X_1 = \left\{ \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \end{bmatrix} \right\}$
\item $X_2 = \left\{ \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \end{bmatrix} \right\}$
\item $X_3 = \left\{ \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 1 \\ 1 \end{bmatrix} \right\}$
\item $X_4 = \left\{ \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \begin{bmatrix} 0 \\ 1 \end{bmatrix} \right\}$
\end{itemize}
\end{block}

\column{.4\textwidth}
\begin{block}{Eigenschaften von Basen}
\begin{itemize}
\item Basen sind linear unabhängig.
\item Basen sind basisweise gleich.
\item Basen sind basisweise gleich.
\end{itemize}
\end{block}
\end{columns}
\end{frame}

\end{document}
```

This script generates a Beamer presentation slide that explains the concept of vector spaces and their bases. The slide is divided into two columns:

1. **Left Column**: Contains a list of examples of vector spaces, each defined by two vectors.
2. **Right Column**: Contains a list of properties of bases, such as being linearly independent and basis-wise equal.

**Key Features**:
- Uses the `beamer` document class for creating presentation slides.
- Utilizes the `tikz` package for drawing and positioning elements.
- Includes the `arrows.meta` and `shapes.geometric` libraries for advanced arrow styles and geometric shapes.
- The `calc` library is used for coordinate calculations.

**Adjustments**:
- **Vector Spaces**: Modify the vectors in the `\item` commands to change the examples of vector spaces.
- **Basis Properties**: Adjust the properties listed in the `\item` commands to change the characteristics of the bases.
- **Layout**: Adjust the column widths (`\column{.6\textwidth}` and `\column{.4\textwidth}`) to change the layout of the slide.
- **Styling**: Customize the appearance of the slide by modifying the `beamer` class options or adding additional TikZ styles.