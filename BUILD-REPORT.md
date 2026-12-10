# Build report

## Approach

O(N log N) LIS: keep the smallest possible last value of an increasing
subsequence of each length; place each number with `bisect_left` (strictly
increasing, so equal values replace, never extend). All ints are read from
the stream (`map(int, ...split())`), so a case's numbers may span lines.
Reads `/input/<id>.in`, writes `/output/<id>.out`; `INPUT_PATH` /
`OUTPUT_PATH` env vars override both for local testing. `main.py` is
319 bytes (golfed: `while` loop, `%d` formatting, slice-assign `s[j:j+1]=x,`).

## Tests (all on this machine, Python 3.12.3; grader runs Python 3.13)

- Public examples ex1-brief, p01-edges, p02-big: all PASS (exact diff vs
  `examples/reference/`), also via the default `/input`/`/output` paths.
- 69-case stress suite (random, decreasing blocks, sawtooth, sorted with
  repeats, 32-bit extremes, 50,000 constant values) vs a slow O(N^2)
  reference: all PASS.
- 50,000-element cases, each run twice, byte-identical outputs (sha256
  recorded below), all well inside the 4 s cap:
  - full 32-bit range random: 0.08 s / 0.07 s, LIS 430
    (sha256 `103e16e1b968c189…`, independently re-checked as 430)
  - 25,000 increasing then noise: 0.07 s / 0.12 s, LIS 25001
    (sha256 `e7067cbff04feda8…`)
  - increasing / decreasing / constant / sawtooth / 0–999 (T=5):
    0.20 s / 0.18 s, answers 50000/1/1/997/385
    (sha256 `27394093925af954…`)
  - LIS-40,000 shape: 0.07 s / 0.07 s, LIS 40001
    (sha256 `09da5748b3c50dc4…`)
