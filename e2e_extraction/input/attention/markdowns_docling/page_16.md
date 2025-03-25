```
Building Transformers

Multi-head self-attention
We can further introduce multiple attention heads that each use different pro-
jection matrices. Similar to different convolutional kernels in CNNs, different
attention heads indexed by r = 1...R allow to extract different data features:
        query: q$_{i}$ = W$_{q}$x$_{i}$ | key: k$_{i}$ = W$_{k}$x$_{i}$ | value: v$_{i}$ = W$_{v}$x$_{i}$
The outputs y$_{i}$ of different heads are then concatenated and projected to lower
dimensionality using matrix W$_{y}$:
                y$_{i}$ = W$_{y}$concat [ y$_{i}$ , ..., y$_{i}$ ]

Positional encoding
So far, we have looked at sets of sequences, thus changing the order of x$_{i}$
in x does not change the extracted features after the self-attention layers
(→ permutation-equivariance). To overcome this, positional embeddings p$_{t}$
are added to the initial token embeddings. A common choice are sinusoidal
encodings. The index of the token t = 1...T is positionally embedded using
sine functions of different frequencies:
                p$_{t}$ = [ sin ω$_{1}$t, sin ω$_{2}$t, ..., sin ω$_{D}$t ] with ω = 2 πf,
                where one frequency corresponds to one embedding dimension D.
```