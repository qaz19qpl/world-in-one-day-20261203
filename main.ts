// Entry for make.fun news-image-20261203: sum up 3 December 2026's world news.
// The poster is drawn by tools/make_poster.py (Pillow) and committed here as
// entry.png. This program just copies it to the grader's output directory,
// deterministically: same bytes on every run, no network, no clock.
import { copyFileSync, mkdirSync, chmodSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
chmodSync(outDir, 0o755);
const dest = join(outDir, "entry.png");
copyFileSync(join(here, "entry.png"), dest);
chmodSync(dest, 0o644);
console.log("wrote", dest);
