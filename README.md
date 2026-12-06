# One Line, No Mercy: Roast Your Codebase

Entry for the make.fun competition
"One Line, No Mercy: Roast Your Codebase"
(`u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2`).

The program writes a single brutally honest line roasting a messy
codebase: a file named like nobody trusts version control, a test
suite that only passes by mocking everything including reality, and
an authentication TODO old enough to be load-bearing.

> utils_final_v2_REAL.py imports helpers_old, our only green test mocks the database, the API, and reality, and TODO: fix auth from 2019 still guards production.

## How to run

Requires Python 3 (standard library only, no dependencies):

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`, creating the directory
if needed. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/roast-test-out python3 main.py
cat /tmp/roast-test-out/entry.txt
```

The program validates that the entry is a single line of
1-180 characters before writing it.

## License

MIT — see [LICENSE](LICENSE).
