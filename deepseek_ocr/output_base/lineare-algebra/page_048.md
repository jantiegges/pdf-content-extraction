<|ref|>sub_title<|/ref|><|det|>[[21, 31, 565, 85]]<|/det|>
# Matrizen und lineare Abbildungen 

<|ref|>text<|/ref|><|det|>[[21, 95, 298, 127]]<|/det|>
Kern und Bild einer Matrix 

<|ref|>text<|/ref|><|det|>[[21, 177, 978, 261]]<|/det|>
Zu einer gegebenen Matrix \(A \in \mathbb{K}^{m \times n}\) (bzw. der zugeordneten linearen Abbildung) heißt 

<|ref|>text<|/ref|><|det|>[[52, 284, 833, 329]]<|/det|>
- \(\mathcal{N}(A) := \{\vec{x} \in \mathbb{K}^n : A\vec{x} = \vec{0}\} \subseteq \mathbb{K}^n\) Nullraum oder Kern von \(A\). 

<|ref|>text<|/ref|><|det|>[[52, 348, 952, 433]]<|/det|>
- \(\mathcal{R}(A) := \{\vec{y} = A\vec{x} \in \mathbb{K}^m : \vec{x} \in \mathbb{K}^n\} \subseteq \mathbb{K}^m\) das Bild von \(A\) (entspricht dem Wertebereich im bei uns gebrauchten Sinne). 

<|ref|>text<|/ref|><|det|>[[21, 469, 978, 550]]<|/det|>
Aufgrund der Linearität besitzen sowohl \(\mathcal{N}(A)\) als auch \(\mathcal{R}(A)\) eine spezielle Struktur: 

<|ref|>sub_title<|/ref|><|det|>[[21, 597, 170, 639]]<|/det|>
## Satz 3.16 

<|ref|>text<|/ref|><|det|>[[21, 670, 950, 757]]<|/det|>
Sei \(A \in \mathbb{K}^{m \times n}\). \(\mathcal{N}(A)\) ist ein Unterraum von \(\mathbb{K}^n\). \(\mathcal{R}(A)\) ist ein Unterraum von \(\mathbb{K}^m\). Es gilt 

<|ref|>equation<|/ref|><|det|>[[329, 760, 675, 802]]<|/det|>
\[ \dim \mathcal{N}(A) + \dim \mathcal{R}(A) = n. \]

<|ref|>text<|/ref|><|det|>[[21, 824, 860, 869]]<|/det|>
\(\dim \mathcal{N}(A)\) heißt **Defekt von \(A\) und** \(\operatorname{rang}(A) := \dim \mathcal{R}(A)\) **Rang von \(A\)**.