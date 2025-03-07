# Entry 15

```markdown
# Vision Transformers (2)

## Convolution-free
Instead of using convolutive layers, Vision Transformers represent an image as a sequence of image patches (tokens).

![Patch + Position Embedding](image:patch_position_embedding.png)

## Transformer Encoder
- **MLP Head**: Multi-Layer Perceptron for classification.
- **Linear Projection of Flattened Patches**: Flattened patches are projected linearly.

![Linear Projection of Flattened Patches](image:linear_projection.png)

## Vision Transformers achieve comparable or higher classification performance than best-performing CNNs, some insights into the differences include:
- **VIT can aggregate global information early due to self-attention (instead of only building them in later layers as CNNs).**
- **Using shape information much more than texture information (unlike CNNs that heavily rely on texture information).**
- **Skip connections propagate representations from lower to higher layers and have been found to play an important role in VIT.**

![Skip Connections](image:skip_connections.png)

## References
[8, 5]

![TU Berlin Logo](image:tub_germany.png)

## Date
21/28
```