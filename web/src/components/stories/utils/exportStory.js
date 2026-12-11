import { toPng } from "html-to-image";

// Display: 360 x 640
// Export: 1080 x 1920

const PIXEL_RATIO = 3;

export async function exportStory(node, filename) {
  // Load Fonts
  await document.fonts.ready;

  const dataUrl = await toPng(node, { pixelRatio: PIXEL_RATIO, cacheBust: true });

  const link = document.createElement("a");
  link.download = `${filename}.png`;
  link.href = dataUrl;
  link.click();
}
