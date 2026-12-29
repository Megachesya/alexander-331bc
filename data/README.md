# Data dictionary

All files are UTF-8, comma-separated. Dates are Julian; years in file names and labels are astronomical (-330 = 331 BC) unless a column says `year_bc`. 1 cubit = 2.2 degrees = 24 fingers.

## entries.csv
The measured entries on the two tablets. Source: transliteration of H. Hunger in the eBL (CC BY-NC-SA 4.0); the coding is ours.

| Column | Meaning |
|---|---|
| entry_id | E1-E9 used in the search; H1, H2 held out; M1 conflicting entry |
| used_in_fit | yes / no with reason |
| copy, line | tablet and line (eBL numbering) |
| month_offset | 0 = month V, -1 = month IV, -2 = month III |
| night_from, night_to | nights allowed; night 1 begins on the first evening of the month. Where the day is lost, the limits come from the neighbouring lines |
| part_of_night | evening (1.2 h after sunset), morning (1.3 h before sunrise), either; sunset / sunrise for time intervals |
| moving_body, reference | body and star, planet or horizon it is compared with |
| quantity | position, GE6 (sunset to moonrise) or na (sunrise to moonset) |
| recorded_value, recorded_unit, recorded_as_written | the record |
| dlon_cubits | expected difference in ecliptic longitude, moving body minus reference (minus = in front, west); empty if the text gives a height |
| dlat_cubits | expected difference in latitude (minus = below); empty if the text gives a distance in front or behind |
| sign_known | no = the preposition is lost and both signs are allowed |
| free_window_cubits | longitude difference allowed without penalty when only the height is recorded |
| sigma | unit of the misfit, in cubits or degrees of time |
| note | remarks |

## stars.csv
Reference stars: Hipparcos number, Babylonian name in the diaries, position (J2000, degrees), proper motion (mas per year; right ascension includes cos dec). Values from Hipparcos as given in the HYG 4.1 catalogue. Alpha Leonis and gamma Geminorum are given for orientation only.

## wording_counts.csv
How often certain wordings occur in the 1,554 eBL records of the genre "Astronomical Diaries" (downloaded 24 December 2026; 1,411 have a transliteration). Editorial signs were removed before counting; translations were not searched. Columns: `wording`; `sign_sequence_searched`; `records_with_it` (number of records); `records` (their museum numbers).

## results/ (written by code/run_all.py)
* `all_months.csv`: total misfit and the nine single misfits for each of the 7,693 months. Columns: `month_begin_julian_astronomical_year` (evening on which the month begins), `total_misfit`, `E1`-`E9`.
* `best_month_per_year.csv`: the best month of each year 336-271 BC, and of 182, 165 and 128 BC. Columns as above, with `year_bc` in front.
* `computed_values.csv`: for August 331 BC and the best months of 296, 297 and 311 BC: `month`, `entry_id`, `best_night`, `part_of_night`, `dlon_cubits_or_time_degrees` (computed offset in longitude, or the interval for E7), `dlat_cubits`, `squared_misfit`.
* `background_best_scores.csv`: best score of all months in each of 600 random skies, `both_tablets` (nine entries) and `bm35112_alone` (eight entries).
