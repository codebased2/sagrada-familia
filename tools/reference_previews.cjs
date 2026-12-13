#!/usr/bin/env node
// Create publication-size derivatives of the 132 open records on plate 04.
// Requires sharp. Originals are external to the repository. Supply the location
// of the research tree containing History and Modern as the first argument.
const fs = require("node:fs");
const path = require("node:path");
const {createHash} = require("node:crypto");
const sharp = require("sharp");

const root = path.join(__dirname, "..");
const dest = path.join(root, "docs/assets/records");
const read = name => JSON.parse(fs.readFileSync(path.join(root, "work/qa/mirada", name)));
const data = read("research.json");
const items = read("open.json").rect;

async function main() {
  if (!process.argv[2]) throw Error("Supply the path to the Research directory.");
  const source = fs.realpathSync(process.argv[2]);
  fs.mkdirSync(dest, {recursive: true});
  if (items.length !== 132) throw Error("Unexpected selection");
  for (const item of items) {
    const row = data[item.i];
    if (!row.open || row.id !== item.id || !/^(?:Public domain|CC0)/i.test(row.license)
        || !/^[\w-]+$/.test(row.id)) throw Error("Unexpected record " + item.i);
    const leaf = row.file.replace(/^\.\.\/outputs\/Research\//, "");
    const image = fs.realpathSync(path.join(source, leaf));
    if (!image.startsWith(source + path.sep)) throw Error(row.id);
    const bytes = fs.readFileSync(image);
    if (row.sha256 && createHash("sha256").update(bytes).digest("hex") !== row.sha256)
      throw Error("Source has changed for " + row.id);
    // Rotate before stripping EXIF, preserve the whole mount and the edges of maps.
    const target = path.join(dest, row.id);
    const view = sharp(bytes).rotate();
    for (const [size, quality, suffix] of [[1180, 84, ""], [360, 77, "-small"]]) {
      await view.clone().resize(size, size, {fit:"inside", withoutEnlargement:true})
        .webp({quality, effort:4}).toFile(target + suffix + ".webp");
    }
  }
  console.log("Prepared", items.length, "reference pairs");
}

main().catch(error => { console.error(error.message); process.exitCode = 1; });
