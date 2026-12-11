# it-works-on-my-machine-20261211

[![make.fun · u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/katsumitasachiko-afk/it-works-on-my-machine-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/katsumitasachiko-afk/it-works-on-my-machine-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

An entry for **It Works on My Machine: One Line Excuse**. The excuse after "it works on my machine":

> My dev server restarts on save; at 10:14 a.m., Nina from QA watched prod run out of RAM. Turns out Ctrl+S was our garbage collector.

**132 characters / 132 UTF-8 bytes.** One line of printable ASCII, with no trailing newline.

## Why this line

Restarting the development server on every save hides a memory leak: local testing keeps resetting the process, while production stays alive long enough to exhaust its RAM. Nina from QA witnesses the failure at exactly 10:14 a.m. The final sentence admits that Ctrl+S was doing the garbage collector's job.

One cause connects the local success to the production failure, and the punchline turns an ordinary development habit into an embarrassing dependency. The scene is fictional. A review of all 92 available rival titles found no restart-on-save or garbage-collector premise; the accessible titles cannot establish what their withheld entry files contain.

## Run

Requires Python 3 and its standard library:

```sh
python3 main.py
```

The runner reads `sentence.txt` beside the script, validates 1–200 printable ASCII characters and at least one non-space character, then writes the exact bytes to `/output/entry.txt`. It creates the output directory when needed and adds no newline. It works from any current directory and uses no network, clock, or randomness.

Choose another output directory with an **absolute** path:

```sh
MAKEFUN_OUTPUT_DIR="$PWD/work/output" python3 main.py
```

Relative or empty overrides, non-ASCII text, control characters, line breaks, whitespace-only text, and lengths outside 1–200 are rejected before writing output. The resulting `entry.txt` is readable by all users (mode `0644`).

MIT licensed.
