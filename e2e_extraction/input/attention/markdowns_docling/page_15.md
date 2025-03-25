## Building Transformers

## Multi-head self-attention

We can further introduce multiple attention heads that each use different pro- jection matrices. Similar to different convolutional kernels in CNNs, different attention heads indexed by r = 1...R allow to extract different data features:

query: q$\_{i}$

= W$\_{q}$ x$\_{i}$

key:

= k$\_{i}$ = W$\_{k}$ x$\_{i}$

|

|

value:

v$\_{i}$

v$\_{i}$

=

W$\_{v}$ x$\_{i}$

The outputs y i of different heads are then concatenated and projected to lower dimensionality using matrix W$\_{y}$ :

$$y _ { i } = W _ { y } c o n c a t \left [ y _ { i } ^ { 1 }, \dots, y _ { i } ^ { R } \right ]$$

<!-- image -->

14/28