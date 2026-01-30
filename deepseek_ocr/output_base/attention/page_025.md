<|ref|>sub_title<|/ref|><|det|>[[22, 26, 448, 70]]<|/det|>
# Discussion on Transformers  

<|ref|>title<|/ref|><|det|>[[77, 193, 209, 227]]<|/det|>
# Complexity  

<|ref|>table<|/ref|><|det|>[[237, 191, 806, 335]]<|/det|>

<table><tr><td>Layer</td><td>(a) Complexity per Layer</td><td>(b) Sequential Op-erations</td><td>(c) Max. Length</td><td>Path</td></tr><tr><td>Self-Attention Recurrent Convolutional</td><td>O(N²·D) <br>O(N·D²) <br>O(K·N·D²)</td><td>O(1) <br>O(N) <br>O(1)</td><td>O(1) <br>O(N) <br>O(logₖN)</td><td></td></tr></table>

<|ref|>table_footnote<|/ref|><|det|>[[245, 353, 796, 402]]<|/det|>
\(N\) : sequence length, \(D\) : hidden dimension, \(K\) : kernel size Max. Path Length: shortest path between first encoder input and last decoder output  

<|ref|>text<|/ref|><|det|>[[81, 431, 899, 544]]<|/det|>
(a) Self-Attention layers are more computationally efficient than recurrent and convolutional layers when the sequence length is smaller than the size of the hidden dimension (when is this realistic?).  

<|ref|>text<|/ref|><|det|>[[81, 556, 900, 670]]<|/det|>
(b) Self-attention and convolutional are feed-forward using a fixed number of serial computations, in RNNs the number of recurrent layers grow with sequence length.  

<|ref|>text<|/ref|><|det|>[[81, 680, 897, 795]]<|/det|>
(c) Self-attention reduces maximal path length between long range dependencies of input and output (attending all elements at the same time).