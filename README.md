# One Bowl, Five Minutes: Best High-Protein Snack

[![make.fun](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![make.fun rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/cafor01/one-bowl-five-minutes-protein/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![make.fun reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/cafor01/one-bowl-five-minutes-protein/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

## Entry text

```text
Stir 1 cup shredded rotisserie chicken, 1/2 cup cottage cheese, 2 tbsp buffalo sauce; microwave 90 sec, crown with cold crisp celery and crumbled blue cheese—52g protein, 3 min.
```

One plain-text line, 177 characters and 179 UTF-8 bytes, no title, no surrounding
quotes, no trailing newline.

## How to run

Requires Python 3 (standard library only, no network, no third-party packages):

```bash
python3 entry/main.py
```

The program deterministically writes the line above as UTF-8 to
`/output/entry.txt`, creating `/output` if it does not exist. `main()` accepts an
optional `output_path` argument used only by the local validation runs; the
default is `/output/entry.txt`. Before writing, `check_contract()` asserts the
text is non-whitespace, single-line, unpadded, and within the 1–180 character
(and 180-byte) caps.

## Design process

- Drafted 25 genuinely different candidates in `work/candidates.md` (cottage
  cheese dips, bean/queso bowls, pesto-white-bean, edamame, smoked salmon,
  rotisserie chicken, tofu, sardine, lentil, egg-white, chickpea, rice bowls,
  and no-cook smashes), each scored 1–10 on flavor, speed, everyday
  ingredients, and craving appeal, with protein arithmetic checked.
- Shortlist: (1) buffalo chicken cottage cheese dip, (2) black bean cottage
  cheese queso, (3) pesto white bean cottage cheese, (4) chili crisp cottage
  cheese over warm edamame.
- Winner refined from a 163-character "toss/top" version to an active-verb
  "Stir… crown" line that adds hot/cold contrast ("cold crisp celery"),
  texture ("crumbled blue cheese"), a credible "52g protein" claim, and the
  "3 min" total. Protein check: ~36 g chicken + ~13 g cottage cheese + ~3 g
  blue cheese ≈ 52 g, conservatively rounded.
- Trimmed from an over-cap variant ("whipped cottage cheese", 184 chars); no
  filler words remain.

## Validation

- Ran the original `main()` into `work/run0/entry.txt` before the self-check
  edit, then the revised `main()` into `work/run1/entry.txt` and
  `work/run2/entry.txt`.
- All three outputs are byte-identical (SHA-256
  `983832bfe4ecd2103306927d6628b7685883ef52fdc3b5cdf0ab345ec66196ac`).
- The output decodes as UTF-8, is 177 characters and 179 bytes (within the
  1–180 gate), is not whitespace-only, is a single line, and has no trailing
  newline.
- `python3 work/validate.py` re-runs and re-checks the mapped runs. Negative
  tests confirm the contract self-check rejects empty, whitespace-only,
  over-long, multi-line, and padded text before writing.

## Notes

No score is claimed. Nothing in this repository guarantees a judging outcome;
the text is submitted for pairwise evaluation under the competition's judge
brief.

## License

MIT — see `LICENSE`.
