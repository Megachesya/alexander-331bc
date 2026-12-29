# BM 37037 + 37109 and BM 35112 + 35124: two copies of an astronomical diary for August 331 BC?

> **Status.** This work was done by an AI system (Claude, Anthropic) under the direction of the repository owner (Megachesya, independent researcher). No specialist has checked it. These are proposals. Corrections are very welcome: https://github.com/Megachesya/alexander-331bc/issues
>
> **Read first: BM 37037 already has a published date, and it is not ours.** van der Spek, Finkel, Pirngruber & Stevens (2025, WAW 44) head the text of BM 37037 “Early Hellenistic (297 BCE?)” (p. 932), assign its “6th year” to Alexander IV, the son, i.e. 311/310 BC (p. 87), and discuss 306/305 and 305/304 BC (p. 935). We have seen only Google Books search snippets (25 December 2026), not their arguments. What follows is a disagreement with that opinion. See `verification/recheck-2026-12-25.md`.

**Proposal in three sentences.** Two fragments of Babylonian astronomical diaries in the British Museum, published without a date in ADART IV (2022), run parallel for eight consecutive lines; we suggest that they are copies of one text. Nine measured entries on the two pieces fit the month that began on the evening of 9 August 331 BC much better than any other of 7,693 months between 652 and 31 BC. If this is right, the historical section on the other side of BM 37037 ("6th year of Al[exander]", Esangil, the appointment of a satrap) probably belongs to the autumn of 331 BC, the first weeks of Alexander's rule in Babylon.

Status: draft, 24 December 2026. Made from photographs and published transliterations. Nobody has collated the tablets for this proposal, and no Assyriologist has checked it.

## Start here
| If you want to | open |
|---|---|
| see the argument in five pages | `article/BM37037-BM35112-article-en.pdf` |
| check the texts line by line | `documents/edition.pdf` (transliteration, English, Russian, commentary) |
| see the parallel on the clay | `figures/fig1_two_copies.jpg` |
| test the astronomy | `code/run_all.py`, `data/entries.csv`, `code/expected_output.txt` |
| see what an independent check changed | `verification/independent_check.md` |

## How sure are we (our estimates, not measured frequencies)
| Statement | Probability |
|---|---|
| the two tablets describe the same month | 99 % |
| the month is 9 August - 7 September 331 BC | 97 % |
| the historical side of BM 37037 belongs to autumn 331 BC | 85 % |
| BM 37037 belonged to the same tablet as BM 36761 (+) 36390 | 60-65 %, a hypothesis only |

Estimates of 24 December, before the re-check; not recalculated. Treat the 97 % and 85 % with caution.

## What speaks against it
1. **Mars.** BM 35112 obv. 3' has Mars "below theta Leonis" in month III. Mars was 8-11 cubits away from that star. It did stand below epsilon Leonis on the 6th. The sign is damaged and needs collation.
2. **The date rests on the pair.** BM 37037 alone fits September 296 BC slightly better, and among all months August 331 BC is then only fifth.
3. **The sky dates one side only.** The month on the historical side is not preserved, and the edition marks the order of the sides with a question mark.
4. **A 6th year of Alexander the Great is not attested in documents**, as far as we found; a 6th year of Alexander IV (311/310 BC) is. The count of the diaries puts Alexander's 6th year in 331/330 BC, that of the Solar Saros in 325/324 BC. Only the sky decides.
5. **A published date disagrees.** van der Spek, Finkel, Pirngruber & Stevens (2025, WAW 44) head the text of BM 37037 “Early Hellenistic (297 BCE?)” (p. 932), assign its “6th year” to Alexander IV, the son, i.e. 311/310 BC (p. 87), and discuss 306/305 and 305/304 BC (p. 935). We have seen only Google Books search snippets (25 December 2026), not their arguments.

## What we did not check
The clay; the printed ADART IV; the full text of van der Spek et al. 2025 (sect. 4, p. 932-936; snippets only); literature that is not online. No name of a satrap is preserved on the tablet, and we do not claim that it names Mazaeus.

## How to repeat the calculation
```
cd code
python -m venv v && v/bin/pip install -r requirements.txt     # Python 3.12
v/bin/python run_all.py --procs 4                             # 4-10 minutes; writes data/results/
v/bin/python make_charts.py                                   # figures/fig3_sky_test.png
```
Compare the output with `code/expected_output.txt`. The first run computes the sky and stores it in `code/sky_cache.npz` (50 MB, not included).

## Folders
`article/` article (English; Russian translation) · `data/` entries, stars, scores (`data/README.md` explains the columns) · `code/` programs · `figures/` pictures (`CREDITS.csv`) · `documents/` edition, saved eBL records, `sources.csv` · `verification/` independent check

## Earlier publication
We found no earlier publication of the parallel or of the date 331 BC (BM 37037 itself has a published date, see above; searched eBL, CDLI, N.A.B.U. 1987-2026, arXiv 2610.34297, livius.org and the open web by museum number, on 24 December 2026; the printed ADART IV and the full text of the 2025 book were not read). The two texts themselves were published by H. Hunger in ADART IV (2022).

## Use of AI
The parallel was found, the programs were written and the texts were drafted by Claude (Anthropic) under the direction of Megachesya, who set the task and is responsible for the publication.

## Citation and licences
See `CITATION.cff` and `LICENSE.md`. Please cite Hunger's edition and the eBL as well. Author: Megachesya, Independent researcher. Contact: https://github.com/Megachesya/alexander-331bc/issues.
