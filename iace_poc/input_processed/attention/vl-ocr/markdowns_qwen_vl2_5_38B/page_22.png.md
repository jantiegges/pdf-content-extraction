```markdown
# Vision Transformers [2]

![image-0: Diagram of a Vision Transformer architecture, showing the process from image patches to classification.](image-0.png)

## Key Features of Vision Transformers

- **Convolution-free**: Instead of using convolutional layers, Vision Transformers represent an image as a sequence of image patches (tokens).

## Architecture Overview

1. **Input**: The image is divided into patches, and each patch is linearly projected into a vector.
2. **Positional Encoding**: Positional information is added to the patch embeddings.
3. **Transformer Encoder**: The sequence of patch embeddings is processed through multiple layers of self-attention and feed-forward networks.
4. **MLP Head**: The output of the Transformer Encoder is passed through a Multi-Layer Perceptron (MLP) to produce the final classification.

## Insights into Performance

Vision Transformers achieve comparable or higher classification performance than best-performing CNNs. Some insights into the differences include:

- **Early Global Information Aggregation**: ViT can aggregate global information early due to self-attention, unlike CNNs, which build global information in later layers.
- **Shape vs. Texture Information**: ViT uses shape information much more than texture information, whereas CNNs heavily rely on texture information.
- **Skip Connections**: Skip connections propagate representations from lower to higher layers and play an important role in ViT.
```