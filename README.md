# The One-Sentence Debugging Rule

A deterministic Python 3.13 (standard library only) program that writes
the entry line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default
`/output`): when a fix changes nothing, a deliberate syntax error proves
whether the file being edited is the code that actually executes.

    MAKEFUN_OUTPUT_DIR=out python3 main.py

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
