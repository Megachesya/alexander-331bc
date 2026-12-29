# Independent check of the proposal on BM 37037 and BM 35112

The parallel and the date were found in a first pass. A second, separate pass then tried to refute them, with its own program and its own reading of the eBL records. Both passes were done by the same AI system (Claude) with separate working notes on 24 December 2026, so this is a check of the calculation and the logic. **It is not a review by a specialist.** For this package the calculation was rewritten once more and run from an empty folder (`code/expected_output.txt`).

Note of 29 December 2026: a later re-check is in `recheck-2026-12-25.md`; the estimates below were not recalculated.

## Verdict of the check
The date could not be refuted. The weak point lies elsewhere: the sky dates the astronomical side (August 331 BC), while the satrap and the "6th year of Al[exander]" stand on the other side, where the month is not preserved.

| Statement | Probability (our estimate) | What carries it |
|---|---|---|
| two copies of one month | 99 % | eight consecutive lines with the same content and almost the same line division |
| the month is 9 August - 7 September 331 BC | 97 % | nine entries, plus two held-out entries |
| the historical section is from autumn 331 BC (month VII or VIII) | 85 % | end of the same tablet, after August; no direct date |
| one tablet with BM 36761 (+) 36390 | 60-65 % | everything is compatible, but the pieces do not touch |
| the date and the parallel are unpublished | 92 % | not found in the sources searched; two printed books not seen |
| the satrap is Mazaeus | 65-70 % | **no name is preserved**; only the agreement with Arrian |

## What the check changed
1. It added an eighth common line (beta Capricorni), overlooked at first.
2. It pointed out that a 6th year of Alexander the Great is not attested in documents, while a 6th year of his son is (Boiy 2000). Only the sky excludes the son. The Solar Saros counts the years of Alexander differently (6th year = 325/324 BC); the best month of 325 BC scores 71.3.
3. It showed that BM 37037 alone also allows September 296 BC. The date comes from the pair.
4. It lowered the probability of a connection with BM 36761 (+) 36390 from 75-80 % to 60-65 %.
5. "Written in the year of Gaugamela" is acceptable; "a record of the satrap from the month before the battle" is not: in August 331 BC Darius III was king.

## Corrections made while preparing this package
* "In the morning ... a section of a rainbow" is **not** unique to the two tablets. It occurs on six more in other wording. Only the full sequence "(day) n, in the morning, clouds crossed the sky, a section of a rainbow" is limited to these two (`data/wording_counts.csv`).
* The copyist's note *he-pi2* occurs on seven records, among them a diary of the 37th year of Nebuchadnezzar II (VAT 4956) and one of 164/163 BC (BM 41628). It is no special mark of diaries of Alexander's time and only a weak argument for the connection with BM 36390.
* The entry "sunset to moonrise: 1 degree" stands in rev. 3, not rev. 2: the figure 3 printed inside line 2 of the eBL text looks like the line number, and the photograph shows five lines before the break.
* All star positions were compared with Hipparcos (HYG 4.1).

## Controls (all repeated by code/run_all.py)
| Test | Result |
|---|---|
| rank of August 331 BC among 7,693 months, nine entries | 1st, 3.5; next 16.3 (165 BC) and 24.0 (128 BC) |
| BM 35112 alone, month V (5 entries) / months IV-V (8 entries) | 1st, 1.5 (next 3.4) / 1st, 3.4 (next 6.1) |
| BM 37037 alone | 1.8: 2nd within 336-271 BC (September 296 BC 0.9), 5th among all months |
| any two entries left out / any three | 1st in 36 of 36 / 79 of 84 |
| month begin one day early or late for all months | best rival 16.1 |
| random skies, 600 trials | as good a month in 0.5 % (both tablets), 7.3 % (BM 35112 alone) |
| held-out entries of month III | both agree (0.9 cubit for 1 cubit, best of Mercury, Venus and Mars; 9.7 for 9 degrees); taken singly, 3 % and 17 % of all months agree as well |
| Mars at theta Leonis imposed | misfit 16 (the cap); 331 BC still 1st, 19.6 against 56.1 |
| best months of 297, 325, 311, 330, 296 BC | 77.6, 71.3, 55.3, 54.4, 39.5 |

In the first check the entry on beta Capricorni was used without its direction, and the number for three omitted entries was 72 of 84 and for the shifted calendar 10.2. With the direction known from BM 37037 the values are those in the table.

## Not checked by anybody so far
The clay; the reading of the signs beyond a comparison with the photographs; the arguments for 297 BC in van der Spek et al. 2025; the printed ADART IV; Bernard 1990 and Rollinger & Ruffing 2012 on Alexander in Babylon.
