# Extract Images from PDF

This proof-of-concept shall test different approaches to extract images from a PDF. It extracts images from pdf pages and inserts them as placeholders into the text content.

Because some images are extracted as graphics, some more complex processing is necessary to extract them.

You can run the code with `node index.js` after installing the dependencies with `npm install`.

In order to save these images in a cloudflare worker environment, instead of sharp, the `@cf-wasm/png` library can be used in the following way:

### Sharp

```typescript
    await sharp(img.data, {
        raw: { width, height, channels },
    }).toFile(file);
```

### @cf-wasm/png

```typescript
    import { encode } from '@cf-wasm/png';

    // ...

    // Convert raw image data to PNG using @cf-wasm/png
    const pngData = encode(new Uint8Array(img.data), width, height);

    // Save PNG to R2 bucket for example
    const imageKey = `image_${i}_${j}.png`;
    await bucket.put(imageKey, pngData);
```
