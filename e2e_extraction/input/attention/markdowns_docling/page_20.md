```
Linear Transformers

Linear Attention The softmax results in quadratic complexity ( → Q $^{T}$K). We
can rewrite the self-attention using an arbitrary similarity score computed using
kernel functions φ:

y$_{i}$ = softmax( \frac { q ^ { T } k _ { j } } { \sqrt { D } } ) v _ { i }

= \frac { \phi ( q _ { i } ) ^ { T } \sum _ { j } \phi ( k _ { j } ) v _ { j } ^ { T } } { \phi ( q _ { i } ) ^ { T } \sum _ { j } \phi ( k _ { j } ) }

This allows autoregressive Transformer inference with linear complexity and
constant memory [3].

Transformers as RNNs For autoregressive Transformers it can be shown that
they are in fact RNN models. Autoregressive refers to the assumption that
only past values are used to predict future values, i.e. if the sum only goes
until N = i in above summations) [3]. Still,

Random Feature Attention We can further build on this idea to replace the
softmax and use random feature methods to approximate the softmax function.
[7]
```