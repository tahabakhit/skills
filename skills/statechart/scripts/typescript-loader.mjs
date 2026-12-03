import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";

// Older distribution Node builds can load the same modules using system esbuild.
export function load(url, context, nextLoad) {
  if (!url.startsWith("file:") || !url.endsWith(".ts")) {
    return nextLoad(url, context);
  }
  const source = execFileSync("esbuild", ["--loader=ts", "--format=esm"], {
    encoding: "utf8",
    input: readFileSync(new URL(url)),
  });
  return { format: "module", shortCircuit: true, source };
}
