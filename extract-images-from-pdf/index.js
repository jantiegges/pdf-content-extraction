import { getResolvedPDFJS } from 'unpdf';
import { readFile, writeFile, mkdir } from 'fs/promises';
import sharp from 'sharp';
import path from 'path';

const pdfBuffer = await readFile('../test-documents/emotion.pdf');

// get the PDF document from the buffer
const { getDocument, OPS } = await getResolvedPDFJS();
const doc = await getDocument(new Uint8Array(pdfBuffer)).promise;

let chunks = [];
let images = [];
let graphicsCount = 0;
let graphicsProcessed = 0;

// iterate through each page of the PDF
for (let i = 1; i <= doc.numPages; i++) {
  const page = await doc.getPage(i);
  const pageImages = [];

  // Extract images first
  const ops = await page.getOperatorList();
  const opList = ops.fnArray;
  const argsArray = ops.argsArray;

  for (let j = 0; j < opList.length; j++) {
    if (
      opList[j] === OPS.paintImageXObject ||
      opList[j] === OPS.paintInlineImageXObject
    ) {
      const name = argsArray[j][0];
      try {
        let img;
        let fileName;
        if (name.startsWith('g_')) {
          graphicsCount++;
          const graphicsObj = await page.commonObjs.get(name);

          if (
            graphicsObj &&
            graphicsObj.data &&
            graphicsObj.dataLen
          ) {
            // Convert the object data to a Uint8Array
            const dataArray = new Uint8Array(graphicsObj.dataLen);
            for (let k = 0; k < graphicsObj.dataLen; k++) {
              dataArray[k] = graphicsObj.data[k] || 0;
            }

            // Determine image dimensions
            let width, height, channels;
            if (graphicsObj.width && graphicsObj.height) {
              width = graphicsObj.width;
              height = graphicsObj.height;
            } else if (graphicsObj.w && graphicsObj.h) {
              width = graphicsObj.w;
              height = graphicsObj.h;
            } else {
              const totalPixels = graphicsObj.dataLen / 4;
              width = Math.sqrt(totalPixels);
              height = width;
            }

            // Determine number of color channels
            if (graphicsObj.bpc) {
              channels = graphicsObj.bpc / 8;
            } else {
              channels = graphicsObj.dataLen / (width * height);
            }

            // Ensure width, height, and channels are integers
            width = Math.floor(width);
            height = Math.floor(height);
            channels = Math.floor(channels);

            fileName = `image_${i}_${j}_${name}.png`;
            const file = path.join('output', fileName);
            await sharp(dataArray, {
              raw: { width, height, channels },
            }).toFile(file);

            images.push({
              name,
              kind: 'graphics',
              width,
              height,
              channels,
              bytes: graphicsObj.dataLen,
              file,
              page_number: i,
            });
            graphicsProcessed++;
            pageImages.push({
              name: fileName,
              y: page.view[3] - (graphicsObj.y || 0), // Invert Y coordinate
            });
          }
        } else {
          img = await page.objs.get(name);
        }

        if (img && img.data) {
          const { width, height, kind } = img;
          const bytes = img.data.length;
          const channels = bytes / width / height;

          if (
            channels === 1 ||
            channels === 2 ||
            channels === 3 ||
            channels === 4
          ) {
            fileName = `image_${i}_${j}.png`;
            const file = path.join('output', fileName);
            await sharp(img.data, {
              raw: { width, height, channels },
            }).toFile(file);

            images.push({
              name,
              kind,
              width,
              height,
              channels,
              bytes,
              file,
              page_number: i,
            });
            pageImages.push({
              name: fileName,
              y: page.view[3] - (img.y || 0), // Invert Y coordinate
            });
          }
        }
      } catch (error) {
        console.error(
          `Error processing image/graphics ${name} on page ${i}:`,
          error.message
        );
      }
    }
  }

  // Extract text content
  const textContent = await page.getTextContent();
  let contents = '';
  let lastY = null;

  // Process text content
  for (const item of textContent.items) {
    if (lastY !== item.transform[5]) {
      contents += '\n';
      lastY = item.transform[5];
    }
    contents += item.str + ' ';
  }

  // Add image references at the end of the page content
  if (pageImages.length > 0) {
    contents += '\n\n';
    for (const img of pageImages) {
      contents += `[IMAGE: ${img.name}]\n`;
    }
  }

  chunks.push({
    page_number: i,
    content: contents,
  });
}

// Prepare the final result object
const result = {
  pages: chunks,
  images: images,
  summary: {
    totalImages: images.length - graphicsProcessed,
    totalGraphicsObjects: graphicsCount,
    graphicsObjectsProcessed: graphicsProcessed,
    graphicsObjectsNotProcessed: graphicsCount - graphicsProcessed,
  },
};

// Ensure output directory exists
await mkdir('output', { recursive: true });

// Save the result to a JSON file
await writeFile(
  'output/result.json',
  JSON.stringify(result, null, 2)
);

// Log summary
console.log(`Total images found: ${result.summary.totalImages}`);
console.log(
  `Total graphics objects found: ${result.summary.totalGraphicsObjects}`
);
console.log(
  `Graphics objects processed into images: ${result.summary.graphicsObjectsProcessed}`
);
console.log(
  `Graphics objects not processed: ${result.summary.graphicsObjectsNotProcessed}`
);
console.log('Results saved to output/result.json');
