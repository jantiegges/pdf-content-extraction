# Entry 31



```latex
\documentclass{beamer}
\usepackage{tikz}
\usetikzlibrary{matrix,backgrounds}

\begin{document}
\begin{frame}
\frametitle{Matrizen und lineare Abbildungen}
\begin{tikzpicture}[
    every node/.style={anchor=base,text depth=0.5ex,text height=1ex},
    baseline=(current bounding box.center)
]
\matrix (m) [matrix of math nodes,
             nodes={draw,
                    minimum width=2cm,
                    minimum height=1cm,
                    inner sep=0pt,
                    outer sep=0pt,
                    anchor=center},
             column sep=0pt,
             row sep=0pt,
             ]
{
    A & B \\
    C & D \\
};
\node[draw,red,fill=white,minimum width=1cm,minimum height=1cm,anchor=center] at (m-1-1.north west) {};
\node[draw,green,fill=white,minimum width=1cm,minimum height=1cm,anchor=center] at (m-2-2.south east) {};
\end{tikzpicture}
\end{frame}
\end{document}
```

This script generates a Beamer presentation slide that includes a matrix visualization with highlighted elements. The matrix is defined using the `tikz` package, which allows for precise control over the appearance of the matrix elements. The script highlights specific elements of the matrix with colored boxes, making it easier to focus on particular parts of the matrix.

### Key Features:
1. **Matrix Definition**: The matrix is defined using the `matrix of math nodes` option, which allows for mathematical notation within the matrix cells.
2. **Element Highlighting**: Specific elements of the matrix are highlighted with colored boxes using the `node` command.
3. **Customization**: The appearance of the matrix elements, such as their size, color, and position, can be easily customized.

### Adjusting the Script:
- **Matrix Content**: You can modify the matrix content by changing the entries in the `matrix` environment.
- **Highlighting**: To highlight different elements, adjust the coordinates in the `node` commands. For example, `at (m-1-1.north west)` highlights the top-left element of the first row.
- **Appearance**: Customize the appearance of the matrix elements by changing the `minimum width`, `minimum height`, `fill`, and `draw` options in the `node` commands.
- **Layout**: Adjust the `column sep` and `row sep` options to change the spacing between matrix elements.

This script provides a flexible way to visualize and highlight specific parts of a matrix, making it useful for presentations or educational materials.