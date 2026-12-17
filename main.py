import os

LINE = """import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'fs';
const file = readdirSync('/input').find((name) => name.endsWith('.in'));
const id = file.slice(0, -3);
const lines = readFileSync('/input/' + file, 'utf8').split('\\n');
if (lines.at(-1) === '') lines.pop(); // ignore single trailing empty line
const seen = new Set();
const out = [];
lines.forEach((line, i) => {
  if (i === 0) out.push(line); // header, unchanged
  else if (!seen.has(line)) { seen.add(line); out.push(line); }
});
mkdirSync('/output', { recursive: true });
writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');"""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
