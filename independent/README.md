# Independent corpus

Not the testbench. Twenty files, labeled by hand, so a score can be reproduced by someone else.

## What it is
Fourteen files with one cryptographic use each. Six files with none: a comment, a string, a log line.

## How to score
Run the scanner on `corpus/`. A finding is correct when its family matches the file in `expected/ground_truth.json`. A finding in a file with no entry is a false positive. A file with an entry and no matching finding is a miss.

## Why it exists
The published numbers are from the project's own testbench. This is a second corpus. It is small on purpose. It is the number someone else can rerun.

## First score

QCI 2.3.6, scored 2026-12-05.

| | |
|--|--|
| Recall | 17 of 17 |
| Precision | 100%. Zero false positives. |

It is small. It is not the testbench. It is the number someone else can rerun.
