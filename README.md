# mf23-phone3

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GitHub](https://img.shields.io/badge/GitHub-wisnugeraha%2Fmf23--phone3-black)](https://github.com/wisnugeraha/mf23-phone3)

Entry for the make.fun competition "Your Phone at 3%: A One-Line Comedy Contest".

`main.py` writes one original funny English sentence (at most 140 characters),
spoken by a phone at 3% battery about to die, to `/output/entry.txt`.
For local testing, set `OUTPUT_DIR` or pass an output directory as the first
argument.

## Run

```bash
python3 -P -s main.py
# local test:
OUTPUT_DIR=/tmp/phone3-out python3 -P -s main.py
cat /tmp/phone3-out/entry.txt
```
