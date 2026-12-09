# Replay scoreboard

Written by `python3 -m emu.replay --score`; do not edit. Method and limits: the
docstring of `emu/replay.py`. "same" = every lamp, audio and alert event of the
capture is reproduced within 6 polls (alerts 8) and the emulator sends nothing
else; "same*" = some of them only within one scan pass; "differs" = the rest.

| Captures | same | same* | differs | skipped |
|---|---|---|---|---|
| 137 | 61 | 16 | 49 | 11 |

Events in the replayed captures: 3388; reproduced within tolerance: 2789; within one
scan pass: 292.

| Capture | Verdict | Events | Matched | Late/early | Missing | Extra | World events inferred | Emulator notes |
|---|---|---|---|---|---|---|---|---|
| `2026-12-04_234938` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
| `2026-12-04_235254` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
| `2026-12-04_235323` | same | 14 | 14 | 0 | 0 | 0 | 0 |  |
| `2026-12-04_235829` | same | 14 | 14 | 0 | 0 | 0 | 0 |  |
| `2026-12-05_002323` | differs | 36 | 17 | 9 | 10 | 12 | 0 |  |
| `2026-12-05_002832` | skip | | | | | | | link events (0 unanswered polls, 2 gaps): covered by emu/test_emu.py |
| `2026-12-05_003355` | same | 32 | 32 | 0 | 0 | 0 | 0 | Outside Auto Dial button with no number stored: nothing sent; key 60: no feature on that button; no word sent; key 70: no feature on that button; no word sent; key 71: no feature on that button; no word sent |
| `2026-12-05_004032` | differs | 12 | 11 | 0 | 1 | 0 | 0 |  |
| `2026-12-05_004954` | same | 39 | 39 | 0 | 0 | 0 | 9 |  |
| `2026-12-05_010130` | same* | 24 | 19 | 5 | 0 | 0 | 0 |  |
| `2026-12-05_133529` | skip | | | | | | | link events (365 unanswered polls, 1 gaps): covered by emu/test_emu.py |
| `2026-12-05_134154` | skip | | | | | | | link events (1495 unanswered polls, 1 gaps): covered by emu/test_emu.py |
| `2026-12-05_222201` | skip | | | | | | | link events (599 unanswered polls, 1 gaps): covered by emu/test_emu.py |
| `2026-12-05_222909` | same | 45 | 45 | 0 | 0 | 0 | 10 | Outside Auto Dial button with no number stored: nothing sent; key 54: no feature on that button; no word sent; key 55: no feature on that button; no word sent; key 56: no feature on that button; no word sent; key 57: no feature on that button; no word sent; key 5D: no feature on that button; no word sent; key 5E: no feature on that button; no word sent; key 5F: no feature on that button; no word sent; key 65: no feature on that button; no word sent; key 66: no feature on that button; no word sent; key 67: no feature on that button; no word sent; key 6C: no feature on that button; no word sent; key 6D: no feature on that button; no word sent; key 6E: no feature on that button; no word sent; key 6F: no feature on that button; no word sent; key 74: no feature on that button; no word sent; key 75: no feature on that button; no word sent; key 76: no feature on that button; no word sent; key 77: no feature on that button; no word sent; key 7C: no feature on that button; no word sent; key 7D: no feature on that button; no word sent; key 7E: no feature on that button; no word sent; key 7F: no feature on that button; no word sent |
| `2026-12-05_223640` | skip | | | | | | | link events (272 unanswered polls, 0 gaps): covered by emu/test_emu.py |
| `2026-12-05_232746` | same | 18 | 18 | 0 | 0 | 0 | 1 |  |
| `2026-12-05_233244` | same | 20 | 20 | 0 | 0 | 0 | 6 |  |
| `2026-12-05_233718` | same | 33 | 33 | 0 | 0 | 0 | 7 |  |
| `2026-12-05_233922` | same* | 40 | 36 | 4 | 0 | 0 | 8 |  |
| `2026-12-05_234746` | differs | 15 | 5 | 0 | 10 | 3 | 1 |  |
| `2026-12-05_234909` | differs | 8 | 5 | 0 | 3 | 7 | 2 |  |
| `2026-12-05_235336` | same* | 30 | 25 | 5 | 0 | 0 | 0 |  |
| `2026-12-05_235934` | same | 13 | 13 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_000351` | differs | 19 | 16 | 0 | 3 | 1 | 7 | Line Request on Line A: cancelling it is not captured [?]; joining a call: the joining set's words are not captured [?]; lamp 3 chosen |
| `2026-12-06_000744` | same | 25 | 25 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_001108` | same* | 22 | 17 | 5 | 0 | 0 | 2 |  |
| `2026-12-06_001556` | differs | 33 | 29 | 0 | 4 | 0 | 2 | key 67: no feature on that button; no word sent |
| `2026-12-06_001956` | same* | 37 | 35 | 2 | 0 | 0 | 13 |  |
| `2026-12-06_002434` | differs | 16 | 13 | 2 | 1 | 1 | 8 |  |
| `2026-12-06_002638` | differs | 40 | 34 | 0 | 6 | 0 | 10 |  |
| `2026-12-06_003027` | same | 16 | 16 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_005158` | same | 26 | 26 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_005634` | same | 28 | 28 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_010019` | differs | 42 | 20 | 0 | 22 | 0 | 11 |  |
| `2026-12-06_010530` | same | 18 | 18 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_011212` | differs | 40 | 31 | 3 | 6 | 0 | 0 | lift in program mode: not modelled |
| `2026-12-06_011535` | differs | 35 | 26 | 2 | 7 | 3 | 0 |  |
| `2026-12-06_012437` | differs | 119 | 84 | 17 | 18 | 10 | 3 | joining a call: the joining set's words are not captured [?]; lamp 3 chosen |
| `2026-12-06_022000` | same | 6 | 6 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_022302` | same | 44 | 44 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_022613` | same* | 39 | 33 | 6 | 0 | 0 | 0 |  |
| `2026-12-06_022902` | same | 17 | 17 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_023042` | same | 15 | 15 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_023311` | differs | 9 | 7 | 0 | 2 | 1 | 0 |  |
| `2026-12-06_023529` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_023736` | skip | | | | | | | link events (2 unanswered polls, 2 gaps): covered by emu/test_emu.py |
| `2026-12-06_024237` | same* | 35 | 28 | 7 | 0 | 0 | 0 |  |
| `2026-12-06_140241` | differs | 48 | 30 | 10 | 8 | 2 | 0 |  |
| `2026-12-06_140832` | same | 12 | 12 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_143850` | same | 11 | 11 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_152611` | differs | 37 | 26 | 7 | 4 | 0 | 0 |  |
| `2026-12-06_153158` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_153237` | differs | 9 | 4 | 2 | 3 | 4 | 3 |  |
| `2026-12-06_153709` | same* | 90 | 86 | 4 | 0 | 0 | 28 |  |
| `2026-12-06_153912` | same | 17 | 17 | 0 | 0 | 0 | 6 |  |
| `2026-12-06_154242` | same | 9 | 9 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_154814` | differs | 18 | 10 | 6 | 2 | 0 | 0 | lift in program mode: not modelled |
| `2026-12-06_155053` | same | 26 | 26 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_160151` | same* | 26 | 25 | 1 | 0 | 0 | 7 |  |
| `2026-12-06_161045` | same* | 50 | 48 | 2 | 0 | 0 | 16 |  |
| `2026-12-06_162519` | same* | 56 | 53 | 3 | 0 | 0 | 10 |  |
| `2026-12-06_162823` | differs | 28 | 26 | 0 | 2 | 0 | 1 | Outside Auto Dial button with no number stored: nothing sent |
| `2026-12-06_163143` | differs | 38 | 20 | 11 | 7 | 0 | 0 |  |
| `2026-12-06_170827` | differs | 31 | 29 | 0 | 2 | 0 | 3 |  |
| `2026-12-06_171555` | same | 17 | 17 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_172359` | differs | 49 | 47 | 0 | 2 | 0 | 7 |  |
| `2026-12-06_173551` | same | 16 | 16 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_173829` | differs | 15 | 12 | 3 | 0 | 1 | 2 | transfer arriving at a busy station: not captured [?]; lamp 4 and one quiet ring chosen |
| `2026-12-06_173954` | same | 32 | 32 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_174738` | differs | 18 | 10 | 1 | 7 | 14 | 1 |  |
| `2026-12-06_180552` | same | 13 | 13 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_180912` | differs | 13 | 11 | 0 | 2 | 0 | 5 |  |
| `2026-12-06_181526` | differs | 18 | 16 | 0 | 2 | 0 | 4 |  |
| `2026-12-06_181731` | same | 13 | 13 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_181937` | same | 10 | 10 | 0 | 0 | 0 | 2 |  |
| `2026-12-06_182211` | same | 44 | 44 | 0 | 0 | 0 | 10 |  |
| `2026-12-06_182348` | same | 12 | 12 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_182657` | same* | 34 | 30 | 4 | 0 | 0 | 1 |  |
| `2026-12-06_182924` | same* | 28 | 26 | 2 | 0 | 0 | 2 |  |
| `2026-12-06_183326` | same | 13 | 13 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_185139` | differs | 42 | 23 | 15 | 4 | 6 | 1 |  |
| `2026-12-06_185503` | same | 17 | 17 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_185757` | same | 6 | 6 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_185941` | same | 14 | 14 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_190225` | skip | | | | | | | link events (409 unanswered polls, 0 gaps): covered by emu/test_emu.py |
| `2026-12-06_190557` | differs | 29 | 11 | 5 | 13 | 34 | 2 |  |
| `2026-12-06_191715` | same* | 44 | 43 | 1 | 0 | 0 | 14 |  |
| `2026-12-06_192057` | differs | 34 | 30 | 0 | 4 | 4 | 12 |  |
| `2026-12-06_192356` | differs | 51 | 33 | 12 | 6 | 9 | 4 |  |
| `2026-12-06_192704` | same | 17 | 17 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_194818` | differs | 35 | 30 | 3 | 2 | 2 | 9 |  |
| `2026-12-06_195129` | differs | 49 | 14 | 3 | 32 | 10 | 12 |  |
| `2026-12-06_195524` | same | 18 | 18 | 0 | 0 | 0 | 9 |  |
| `2026-12-06_195855` | differs | 29 | 7 | 3 | 19 | 4 | 4 |  |
| `2026-12-06_200005` | same | 36 | 36 | 0 | 0 | 0 | 18 |  |
| `2026-12-06_200325` | same | 6 | 6 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_200627` | same | 11 | 11 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_201757` | same | 11 | 11 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_202901` | differs | 36 | 16 | 16 | 4 | 6 | 0 |  |
| `2026-12-06_203146` | skip | | | | | | | shorter than 2.5 s |
| `2026-12-06_203320` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_203434` | differs | 63 | 38 | 16 | 9 | 3 | 0 |  |
| `2026-12-06_203952` | differs | 59 | 33 | 24 | 2 | 0 | 0 |  |
| `2026-12-06_204241` | skip | | | | | | | link events (0 unanswered polls, 2 gaps): covered by emu/test_emu.py |
| `2026-12-06_204825` | skip | | | | | | | link events (0 unanswered polls, 3 gaps): covered by emu/test_emu.py |
| `2026-12-06_205741` | differs | 39 | 31 | 7 | 1 | 0 | 0 | Outside Auto Dial button with no number stored: nothing sent |
| `2026-12-06_210216` | differs | 24 | 19 | 4 | 1 | 0 | 0 |  |
| `2026-12-06_210404` | differs | 33 | 25 | 5 | 3 | 0 | 0 |  |
| `2026-12-06_210659` | differs | 47 | 33 | 4 | 10 | 16 | 0 |  |
| `2026-12-06_211107` | differs | 21 | 6 | 0 | 15 | 7 | 0 |  |
| `2026-12-06_211336` | same | 3 | 3 | 0 | 0 | 0 | 0 |  |
| `2026-12-06_211530` | differs | 35 | 35 | 0 | 0 | 1 | 3 |  |
| `2026-12-06_212132` | differs | 25 | 11 | 0 | 14 | 1 | 4 |  |
| `2026-12-06_224021` | differs | 42 | 34 | 8 | 0 | 3 | 10 |  |
| `2026-12-06_224935` | same | 21 | 21 | 0 | 0 | 0 | 3 |  |
| `2026-12-06_225745` | same | 13 | 13 | 0 | 0 | 0 | 1 |  |
| `2026-12-06_230208` | same* | 27 | 23 | 4 | 0 | 0 | 0 |  |
| `2026-12-06_230454` | differs | 64 | 56 | 8 | 0 | 2 | 19 |  |
| `2026-12-06_230946` | same | 50 | 50 | 0 | 0 | 0 | 10 |  |
| `2026-12-06_231453` | same | 40 | 40 | 0 | 0 | 0 | 6 |  |
| `2026-12-06_233356` | same* | 22 | 17 | 5 | 0 | 0 | 1 |  |
| `2026-12-06_234331` | same | 20 | 20 | 0 | 0 | 0 | 6 |  |
| `2026-12-06_234457` | same | 20 | 20 | 0 | 0 | 0 | 6 |  |
| `2026-12-07_000014` | differs | 34 | 17 | 3 | 14 | 3 | 0 | T/P to P during a call: [M1] words, meaning [?]; not modelled, waits for the hang-up |
| `2026-12-07_200644` | same | 28 | 28 | 0 | 0 | 0 | 3 |  |
| `2026-12-07_201449` | same | 27 | 27 | 0 | 0 | 0 | 1 |  |
| `2026-12-07_202102` | same | 39 | 39 | 0 | 0 | 0 | 1 |  |
| `2026-12-07_202934` | differs | 45 | 26 | 12 | 7 | 4 | 4 |  |
| `2026-12-07_203422` | differs | 29 | 16 | 5 | 8 | 6 | 0 |  |
| `2026-12-07_203621` | skip | | | | | | | link events (1 unanswered polls, 0 gaps): covered by emu/test_emu.py |
| `2026-12-07_204130` | same | 26 | 26 | 0 | 0 | 0 | 0 |  |
| `2026-12-07_204418` | differs | 27 | 20 | 6 | 1 | 2 | 1 |  |
| `2026-12-07_204648` | same | 9 | 9 | 0 | 0 | 0 | 1 |  |
| `2026-12-07_204822` | differs | 26 | 22 | 0 | 4 | 0 | 5 |  |
| `2026-12-07_205502` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
| `2026-12-07_205710` | same | 6 | 6 | 0 | 0 | 0 | 0 |  |
| `2026-12-07_205933` | same | 2 | 2 | 0 | 0 | 0 | 0 |  |
