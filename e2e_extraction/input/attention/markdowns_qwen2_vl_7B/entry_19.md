# Entry 19

```latex
\section{Discussion on Transformers}

In general: Trade-off between the number of sequential operations and decoding complexity: In Transformers, the number of sequential computations are independent of sequence length during encoding, but decoding complexity grows with the sequence length!

\textbf{Computational limitations} Performant modern language models are typically trained for several weeks by big corporations or institutions. ($\rightarrow$ carbon footprint [6])

\begin{itemize}
    \item Reproducibility and transparency are often not granted, while application have seen vastly growing distribution.
    \item This may have effects on innovation and progress in the field, which has previously been driven by open source and open data.
\end{itemize}

\textbf{Parallelization} Can positions of the sequence be processed in parallel?

\begin{itemize}
    \item RNNs can memorize but operations can not be parallelized.
    \item CNNs can be parallelized but are not designed to store information.
    \item Transformers can be parallelized in parts (the encoder and self-attention, the decoder only during training) and are able to memorize.
\end{itemize}
```