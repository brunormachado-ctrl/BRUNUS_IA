// uso: COMP=<Composicao> node scripts/fotos.mjs <prefixo> <quadro,quadro,...> [escala]
// Renderiza fotos (jpg) de quadros escolhidos. CHROME=<caminho do Chrome> e GL=<angle|swangle|egl> mudam o navegador e o modo de GPU.
// ENTRY=src/sandboxes/<nome>/index.tsx renderiza uma copia isolada em vez da entrada principal.
import fs from "node:fs";
// cada bundle copia public/ para a pasta temporaria: REMOTION_TMP aponta para uma pasta num disco com espaco
if (process.env.REMOTION_TMP) { fs.mkdirSync(process.env.REMOTION_TMP, { recursive: true }); process.env.TEMP = process.env.TMP = process.env.REMOTION_TMP; }
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
const [prefix, frames, scale = "0.5"] = process.argv.slice(2);
const MAC_CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const browserExecutable = process.env.CHROME || (process.platform === "darwin" && fs.existsSync(MAC_CHROME) ? MAC_CHROME : null);
const chromiumOptions = { gl: process.env.GL || (process.platform === "darwin" ? "angle" : "swangle") };
const serveUrl = await bundle({ entryPoint: path.resolve(process.env.ENTRY || "src/index.ts"), publicDir: path.resolve("public") });
const inputProps = JSON.parse(process.env.PROPS || "{}");
const composition = await selectComposition({ serveUrl, id: process.env.COMP || "PisaShort", browserExecutable, chromiumOptions, inputProps });
const onBrowserLog = (l) => { if (l.type === "error" || l.type === "warning") console.log(`[${l.type}]`, l.text.slice(0, 300)); };
for (const f of frames.split(",").map(Number)) {
  const t0 = Date.now();
  await renderStill({ composition, serveUrl, frame: f, output: `${prefix}${f}.jpg`, imageFormat: "jpeg", jpegQuality: 88, scale: Number(scale), inputProps,
    browserExecutable, chromiumOptions, timeoutInMilliseconds: 180000, onBrowserLog });
  console.log("still", f, ((Date.now() - t0) / 1000).toFixed(1) + "s");
}
