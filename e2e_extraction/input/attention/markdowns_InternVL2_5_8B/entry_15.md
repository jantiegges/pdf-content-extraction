# Entry 15

```markdown
# Vision Transformers [2]

## Convolution-free
Instead of using convolutional layers to represent an image as a sequence of image patches (tokens).

![Vision Transformer Architecture](image:Vision_Transformer_Architecture.png)

- **MLP Head**
  - Class: Bird, Ball, Car,...

- **Transformer Encoder**
  - 0, 1, 2, 3, 4, 5, 6, 7, 8, 9
  - Linear Projection of Flattened Patches

- **Patch + Position Embedding**
  - *Extra learnable [class] embedding*

## Key Insights
Vision Transformers achieve comparable or higher classification performance than best-performing CNNs, some insights include [8, 5]:
- **ViT can aggregate global information early due to self-attention (instead of only building them in later layers as CNNs)**
- **Using shapes propagate representations that heavily rely on texture information.**
- **Skip connections in early due to self-attention (unlike CNNs have been found to play an important role in ViT).**

21/28
```