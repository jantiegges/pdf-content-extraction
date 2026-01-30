<|ref|>sub_title<|/ref|><|det|>[[22, 26, 448, 71]]<|/det|>
## Discussion on Transformers  

<|ref|>text<|/ref|><|det|>[[73, 210, 923, 401]]<|/det|>
Inductive Biases In comparison, Transformers have less strong inductive biases as compared to CNNs or RNNs. Thus, their solution space is less constrained but as a result large amounts of training data are typically required. The design of Transformers still implements assumptions about the structure of the problem via:  

<|ref|>text<|/ref|><|det|>[[110, 412, 874, 525]]<|/det|>
Structure of Self- Attention: Assign specific roles to different representations (e.g. \(k\) controls what information is selected from \(v\) , while \(v\) is responsible for the value of this information).  

<|ref|>text<|/ref|><|det|>[[110, 538, 869, 575]]<|/det|>
Bi- directional training: Allows to attend to future and past tokens.  

<|ref|>text<|/ref|><|det|>[[110, 587, 866, 660]]<|/det|>
Positional Encoding: Allows Transformers to encode absolute and relative information about token position.  

<|ref|>text<|/ref|><|det|>[[73, 673, 923, 787]]<|/det|>
These underline again that instead of making strong assumptions, the typical approach in Transformers is to give the model the flexibility to learn from the data.