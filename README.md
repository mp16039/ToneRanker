# Tone Ranker - NZPBC 2027 prediction model

This folder predicts the finishing order of every grade at the 2027 New Zealand Pipe Band Championships. Each band is given a chance of winning, a chance of finishing in the top three and a likely range of places. The predictions come from contest results between 2023 and 2026. The ToneRanker audio model (in `..\Model\Model`) is built to score MSR and medley recordings against the judging criteria, and it can be added in once recordings of the New Zealand bands are available.

## Contents

| File | Purpose |
|---|---|
| `README.md` | This document |
| `predictions_2027.csv` | Full predictions, including the probability of every place for every band |
| `summary_2027.json` | Model settings, grade averages and the Grade 3 second band analysis |
| `history.py` | Every contest result used, with sources and the band identity assumptions |
| `ratings.py` | The rating model and the season simulation |
| `predict2027.py` | Fits the ratings and writes the predictions |
| `backtest.py` | Predicts the 2026 Championships from earlier results to test the model |

To run it, install Python with numpy, scipy and pandas, then run `python predict2027.py`. New results can be added to `history.py` as the season goes on, and the predictions can then be run again.

## The model

### Data

The model uses 74 judged events from 10 contests.

- The New Zealand Championships from 2023 to 2026, with the MSR and medley placings used separately where they were published
- Square Day in Palmerston North in 2024 and 2025
- The 2026 Australian Championships, Victorian Championships, Maclean Gathering and the Pipe Bands NSW contest at Knox

Australian contests are included because several of the Australian bands entered for 2027 have not played in New Zealand recently. They are linked to the New Zealand bands through the bands that have played in both countries, such as St Andrew's Brisbane, Pipeband Club Sydney, Canberra Burns Club and Emmanuel College.

### Ratings

Each band has one rating. The model is a Plackett-Luce model, which is a standard model for finishing orders. It treats each result as a series of choices, where the band finishing first beat everyone, the band finishing second beat everyone left, and so on. Bands that were entered but not placed count as having finished below all the placed bands.

Four choices shape the ratings.

1. Older results count for less. A result loses half its weight every 1.5 years.
2. The Championships carry full weight. Square Day and the Australian Championships carry 0.7, and smaller contests carry 0.5 to 0.6.
3. A band keeps its rating when it changes grade. This is what lets the model compare grades. For example, Hamilton Caledonian and Metro Scottish both won Grade 4A and then placed in the top three of Grade 3, so the model learns how a Grade 4A winner compares with Grade 3.
4. A band with few results is pulled toward the average of its grade until there is more evidence about it.

### Simulating 2027

The 2027 contest is simulated 40,000 times. In each simulation every band's rating is allowed to move by a random amount, which allows for a year of change in players and preparation. The band then plays an MSR and a medley, and each performance has its own random variation on the day. The overall place is the sum of the two event places, with the MSR used to break ties. The share of simulations in which a band finishes in each place gives its probability for that place.

### Testing

The model was tested by fitting it to results from before the 2026 Championships and then predicting 2026. The table shows the rank correlation between the predicted and actual orders, where 1 means the order was predicted exactly and 0 means no relationship.

| Grade | Rank correlation |
|---|---|
| Grade 1 | -0.50 |
| Grade 2 | 0.60 |
| Grade 3 | 0.86 |
| Grade 4A | 0.67 |
| Grade 4B | 0.54 |
| Juvenile | 0.72 |

The actual place fell inside the predicted 80% range for 85% of bands. The model did well in the larger grades. It got Grade 1 wrong because Manawatu Scottish won Square Day in 2024 and 2025, so the model favoured them, but Canterbury Caledonian Society won both events in 2026. With only three bands, one upset reverses the whole order. The Grade 4B result is weak because only 6 of the 16 bands were placed.

### The audio model

The ToneRanker audio model scores a recording on six criteria from the RSPBA adjudicator checklist. These are introduction, tone and intonation, unison, errors, rhythm and tempo, and expression. Tested on 47 Grade 1 performances from the 2025 and 2026 World Championships, its score ranked the bands with correlations of 0.71 to 0.81. Tone and intonation was the strongest criterion in both events.

The audio model has not been used for the 2027 predictions because there are no recordings of the New Zealand bands in this project yet. Once the 2026 Championships livestream audio is added, every band's MSR and medley can be scored and the scores combined with the ratings.

## The New Zealand pipe band scene

### A small top grade

Grade 1 has had between three and six bands at each Championships since 2023, with three in 2026 and four entered for 2027. Canterbury Caledonian Society, Manawatu Scottish and Auckland & District have shared the results. Canterbury won both events in 2023 and 2026, while Manawatu won Square Day in 2024 and 2025. City of Invercargill and New Zealand Police have moved down to Grade 2. Hawthorn from Melbourne returns after placing third in the medley in 2024 and 2025. With so few bands, the grade depends heavily on how each band plays on the day.

### Organisations with several bands

The larger organisations run bands in several grades, and these bands act as a pathway for players.

| Organisation | Bands entered for 2027 |
|---|---|
| Canterbury Caledonian Society | Grade 1, Grade 3, Grade 4A, Juvenile |
| Wellington Red Hackle | Grade 3, Grade 4A, Grade 4B, Juvenile |
| City of Invercargill | Grade 2, Grade 4A, Grade 4B, Juvenile A and B |
| St Andrew's College | Grade 2, Grade 4A, Juvenile A and B |
| Auckland & District | Grade 1, Grade 3 |
| Manawatu Scottish | Grade 1, Grade 4A, Juvenile |
| Papakura | Grade 4A, Grade 4B, Juvenile |
| Hamilton Caledonian | Grade 3, Grade 4B |
| Celtic (Nelson) | Grade 2, Grade 4B |

This depth helps these organisations. Their lower grade bands are usually well taught and well tuned, which is why they place highly. The other side is that independent community bands have to compete against them.

### Grade 3 and the second bands

Grade 3 is the most competitive grade for 2027, with twelve bands. Two of them are the second bands of Grade 1 organisations, namely Canterbury Caledonian Society and Auckland & District.

These two bands filled two of the top three places at every Championships from 2023 to 2025, and Canterbury's Grade 3 band won in 2026. Even so, independent bands won the grade in three of the four years. City of Tauranga won in 2023 and moved up to Grade 2, City of Melbourne Highland won in 2024 and Hamilton Caledonian won in 2025.

The way bands move up through the grades also looks healthy. The last three Grade 4A winners were Hamilton Caledonian in 2024, Metro Scottish in 2025 and City of Rotorua in 2026. Hamilton won Grade 3 the following year and Metro placed third in its first year. Rotorua moves up for 2027.

For 2027 the simulation gives these chances.

| Outcome | Probability |
|---|---|
| An independent New Zealand band wins | 53% |
| A second band wins | 29% |
| An Australian band wins | 18% |
| Both second bands finish in the top three | 12% |
| No second band finishes in the top three | 29% |

The second bands make Grade 3 harder to win, but the results do not show them blocking progress. Auckland & District's Grade 3 band has slipped from third in 2023 to 2025 to fourth in 2026.

### Australian bands

Nine of the 2027 entries are from Australia. In Grade 2, Pipeband Club Sydney and St Andrew's Brisbane have played in New Zealand before and placed near the top. Brisbane Boys College, Brisbane Boys Old Collegians and Scotch College Melbourne enter Grade 3 and Juvenile. These school bands are strong in Australia, but the most recent New Zealand results in the data for Scotch College and Brisbane Boys Old Collegians are from 2023, so their ratings are the least certain in those grades. New South Wales Police enters Grade 4A after placing fourth of four in Grade 4A in New South Wales.

### Grade 4B and Juvenile

Grade 4B is the largest grade, with eighteen bands. Many of these are small community bands that enter only some years, and only the top six were placed in 2026. Four of the entered bands have no results in the data.

Juvenile depends on school and youth programmes. St Andrew's College A has won every Championships from 2023 to 2026, and City of Invercargill A has been second or third every year.

## 2027 predictions

The expected place is the average place across the simulations. The 80% range is the range of places the band finished in for 80% of the simulations. The last result is the band's most recent result in the data.

### Grade 1

| Rank | Band | Expected place | Win | Top 3 | 80% range | Last result |
|---|---|---|---|---|---|---|
| 1 | Canterbury Caledonian Society | 1.9 | 46% | 90% | 1 to 3 | 1st of 3, NZ 2026 |
| 2 | Manawatu Scottish | 2.4 | 26% | 81% | 1 to 4 | 3rd of 3, NZ 2026 |
| 3 | Auckland & District | 2.8 | 15% | 70% | 1 to 4 | 2nd of 3, NZ 2026 |
| 4 | Hawthorn (Melbourne) | 3.0 | 13% | 59% | 1 to 4 | 5th of 6, NZ 2025 |

Canterbury is the clear favourite after winning both events in 2026, but the testing showed this grade is hard to call. Manawatu has beaten Canterbury at Square Day twice.

### Grade 2

| Rank | Band | Expected place | Win | Top 3 | 80% range | Last result |
|---|---|---|---|---|---|---|
| 1 | St Andrew's College | 2.5 | 36% | 75% | 1 to 5 | 1st of 7, NZ 2026 |
| 2 | Pipeband Club (Sydney) | 3.2 | 23% | 60% | 1 to 6 | 1st of 4, Maclean 2026 |
| 3 | City of Invercargill | 3.6 | 15% | 50% | 1 to 6 | 4th of 7, NZ 2026 |
| 4 | Celtic (Nelson) | 3.7 | 13% | 48% | 1 to 6 | 3rd of 7, NZ 2026 |
| 5 | St Andrew's Brisbane | 4.6 | 6% | 29% | 2 to 7 | 3rd of 4, Maclean 2026 |
| 6 | New Zealand Police | 4.9 | 5% | 23% | 2 to 7 | 5th of 7, NZ 2026 |
| 7 | City of Tauranga | 5.4 | 2% | 15% | 3 to 7 | 7th of 7, NZ 2026 |

St Andrew's College won the MSR in 2025 and 2026 and is the favourite. Emmanuel College won the medley in 2026 but has not entered for 2027, which opens the grade for Pipeband Club Sydney.

### Grade 3

| Rank | Band | Expected place | Win | Top 3 | 80% range | Last result |
|---|---|---|---|---|---|---|
| 1 | Hamilton Caledonian | 3.1 | 31% | 67% | 1 to 6 | 2nd of 8, NZ 2026 |
| 2 | Canterbury Caledonian Society | 3.6 | 24% | 58% | 1 to 7 | 1st of 8, NZ 2026 |
| 3 | Metro Scottish | 4.8 | 11% | 38% | 1 to 9 | 3rd of 8, NZ 2026 |
| 4 | City of Rotorua | 5.5 | 8% | 29% | 2 to 10 | 1st of 11 in Grade 4A, NZ 2026 |
| 5 | Auckland & District | 5.7 | 6% | 25% | 2 to 10 | 4th of 8, NZ 2026 |
| 6 | Scotch College (Melbourne) | 6.2 | 6% | 23% | 2 to 11 | 3rd of 6, Australian Championships 2026 |
| 7 | Brisbane Boys College | 6.3 | 6% | 23% | 2 to 11 | 4th of 6, Australian Championships 2026 |
| 8 | Brisbane Boys Old Collegians | 7.0 | 5% | 18% | 2 to 11 | 2nd of 2, Maclean 2026 |
| 9 | Wellington Red Hackle | 8.0 | 1% | 8% | 4 to 11 | 5th of 8, NZ 2026 |
| 10 | Hawkes Bay Caledonian | 8.7 | 1% | 5% | 5 to 12 | 7th of 8, NZ 2026 |
| 11 | Auckland Police | 9.2 | 1% | 4% | 5 to 12 | 7th of 9, NZ 2025 |
| 12 | Scottish Society | 9.8 | 0% | 2% | 6 to 12 | 8th of 8, NZ 2026 |

Hamilton is ranked first because it has finished first or second at every major contest since 2025, including Square Day 2025. The top two are close, and Metro won the MSR in 2026.

### Grade 4A

| Rank | Band | Expected place | Win | Top 3 | 80% range | Last result |
|---|---|---|---|---|---|---|
| 1 | St Andrew's College | 3.1 | 27% | 64% | 1 to 6 | 2nd of 11, NZ 2026 |
| 2 | Papakura | 3.8 | 16% | 49% | 1 to 7 | 3rd of 11, NZ 2026 |
| 3 | Manawatu Scottish | 4.2 | 14% | 43% | 1 to 8 | 1st of 16 in Grade 4B, NZ 2026 |
| 4 | City of Invercargill | 4.2 | 12% | 41% | 1 to 7 | 7th of 11, NZ 2026 |
| 5 | Canterbury Caledonian Society | 4.3 | 12% | 41% | 1 to 7 | 6th of 11, NZ 2026 |
| 6 | City of Auckland | 5.1 | 12% | 32% | 1 to 9 | No results in the data |
| 7 | Wellington Red Hackle | 5.7 | 4% | 18% | 3 to 8 | 8th of 11, NZ 2026 |
| 8 | City of Wellington | 6.9 | 1% | 7% | 4 to 9 | 10th of 11, NZ 2026 |
| 9 | New South Wales Police | 7.6 | 1% | 5% | 5 to 9 | 1st of 3 in Grade 4B, Knox 2026 |

With Rotorua promoted, St Andrew's College is the strongest returning band. City of Auckland has no results in the data, so its rating sits at the grade average with a wide range.

### Grade 4B

| Rank | Band | Expected place | Win | Top 3 | 80% range | Last result |
|---|---|---|---|---|---|---|
| 1 | South Canterbury | 5.3 | 15% | 41% | 1 to 11 | 4th of 16, NZ 2026 |
| 2 | Malborough | 5.9 | 14% | 38% | 1 to 12 | 3rd of 16, NZ 2026 |
| 3 | City of Invercargill | 6.4 | 9% | 30% | 2 to 12 | 5th of 16, NZ 2026 |
| 4 | Celtic (Nelson) | 6.5 | 10% | 30% | 2 to 13 | 2nd of 16, NZ 2026 |
| 5 | City of Dunedin | 7.5 | 8% | 25% | 2 to 14 | 4th of 17, NZ 2025 |
| 6 | Hamilton Caledonian | 8.0 | 10% | 25% | 2 to 16 | 2nd of 17, NZ 2025 |
| 7 | Feilding | 8.9 | 3% | 13% | 3 to 15 | 6th of 16, NZ 2026 |
| 8 | Bay of Plenty | 10.0 | 5% | 15% | 3 to 17 | No results in the data |
| 9 | Hawera | 10.0 | 5% | 15% | 2 to 17 | No results in the data |
| 10 | Papakura | 10.0 | 5% | 15% | 3 to 17 | No results in the data |
| 11 | Ashburton Scottish Society | 10.1 | 3% | 10% | 4 to 16 | 8th of 17, NZ 2025 |
| 12 | City of New Plymouth | 10.1 | 5% | 15% | 3 to 17 | No results in the data |
| 13 | City of Sails | 11.0 | 1% | 6% | 5 to 17 | Not placed of 16, NZ 2026 |
| 14 | Vale of Kawerau | 11.7 | 2% | 7% | 5 to 18 | Not placed of 16, NZ 2026 |
| 15 | RSA Franklin | 12.3 | 1% | 5% | 5 to 18 | 12th of 12, NZ 2024 |
| 16 | Kapiti Coast | 12.3 | 1% | 4% | 6 to 18 | 16th of 17, NZ 2025 |
| 17 | Wellington Red Hackle | 12.4 | 1% | 3% | 6 to 17 | Not placed of 16, NZ 2026 |
| 18 | Wairarapa Fern and Thistle | 12.5 | 1% | 4% | 6 to 18 | Not placed of 16, NZ 2026 |

This is the most open grade. No band has more than a 15% chance of winning, and every band's range covers most of the field. South Canterbury won the grade in 2023 and 2024 and has stayed in the top four since.

### Juvenile

| Rank | Band | Expected place | Win | Top 3 | 80% range | Last result |
|---|---|---|---|---|---|---|
| 1 | St Andrew's College A | 3.6 | 30% | 62% | 1 to 8 | 1st of 12, NZ 2026 |
| 2 | City of Invercargill A | 4.6 | 17% | 46% | 1 to 10 | 2nd of 12, NZ 2026 |
| 3 | Manawatu Scottish | 5.7 | 12% | 34% | 1 to 11 | 3rd of 12, NZ 2026 |
| 4 | St Andrew's College B | 6.3 | 7% | 25% | 2 to 11 | 4th of 12, NZ 2026 |
| 5 | Lewis Turrell Memorial | 6.3 | 7% | 25% | 2 to 11 | 5th of 12, NZ 2026 |
| 6 | Scotch College (Melbourne) | 7.0 | 6% | 21% | 2 to 12 | 2nd of 4, Australian Championships 2026 |
| 7 | Brisbane Boys College | 7.2 | 6% | 21% | 2 to 12 | 3rd of 4, Australian Championships 2026 |
| 8 | Vale of Kawerau | 7.7 | 6% | 20% | 2 to 13 | No results in the data |
| 9 | South Canterbury Celtic Combined | 7.8 | 3% | 14% | 3 to 12 | 8th of 12, NZ 2026 |
| 10 | Papakura | 8.3 | 2% | 11% | 3 to 13 | 7th of 12, NZ 2026 |
| 11 | Wellington Red Hackle | 8.7 | 2% | 8% | 4 to 13 | 6th of 12, NZ 2026 |
| 12 | City of Invercargill B | 8.9 | 1% | 7% | 4 to 13 | 9th of 12, NZ 2026 |
| 13 | Canterbury Caledonian Society | 9.0 | 2% | 8% | 4 to 13 | 11th of 12, NZ 2026 |

St Andrew's College A is the favourite after four straight wins. Its chance is only 30% because juvenile bands change a lot from year to year as players leave school.

## Limitations

- The predictions use results only. They cannot see changes in players, pipe majors or leading drummers since the last contest.
- Six bands have no results in the data. These are City of Auckland, Bay of Plenty, Hawera, City of New Plymouth, Papakura (Grade 4B) and Vale of Kawerau (Juvenile). They start at the grade average with a wide range.
- The Australian bands are linked to the New Zealand bands through a small number of shared contests, so their ratings are less certain.
- Some bands had to be matched across grades and names. For example, the City of Invercargill band that played Grade 3 from 2023 to 2025 is assumed to be the Grade 4A band of 2026 and 2027. All of these assumptions are listed in `history.py`.
- The 2027 Square Day results, and any other contests before the Championships, should be added to `history.py` when they are published, as they will improve the predictions.

## Sources

- pipes|drums results for the New Zealand Championships 2023, 2024, 2025 and 2026, Square Day 2024 and 2025, and the 2026 Australian Championships, Victorian Championships and Maclean Gathering
- Pipe Bands NSW master sheet for Knox 2026
- bagpipe.news entry list for the 2026 New Zealand Championships
- Piping Press series on what pipe band adjudicators are looking for, for the judging criteria used in the audio model
