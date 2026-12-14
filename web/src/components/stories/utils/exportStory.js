import { toBlob } from "html-to-image";

// Display: 360 x 640
// Export: 1080 x 1920

const PIXEL_RATIO = 3;

// Capture DOM Node -> PNG Blob
async function renderStory(node) {
  // Load Fonts
  await document.fonts.ready;

  const blob = await toBlob(node, { pixelRatio: PIXEL_RATIO, cacheBust: true });

  if (!blob) throw new Error("Story rendering failed");

  return blob;
}

function saveBlob(blob, filename) {
  const url = URL.createObjectURL(blob);

  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  link.click();

  // Free Memory
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export async function exportStory(node, name) {
  saveBlob(await renderStory(node), `${name}.png`);
}

export async function exportAllStories(items, zipName) {
  // Load JSZip
  const { default: JSZip } = await import("jszip");
  const zip = new JSZip();

  for (const { node, name } of items) {
    zip.file(`${name}.png`, await renderStory(node));
  }

  const archive = await zip.generateAsync({ type: "blob", compression: "STORE" });

  saveBlob(archive, `${zipName}.zip`);
}
