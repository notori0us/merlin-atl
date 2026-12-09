# 2026-12-07c, evening: last passive bench session (meter work, then captures)

Bench session with Chris, meant to wrap up the passive measuring (he wants it finished
soon). Plan and order: `notes/2026-12-07b`, 19:25, and the session itself. Append-only.
Bench state at the start: not yet confirmed (asked: power lost since 2026-12-06 22:40?
line 11 plugged in? which meter?).

## 2026-12-07 19:46 Unplugged set, resistance pins 1 to 2: 303 to 307 ohm

Asked for: the 10-button set, unplugged from everything, handset down, T/P centre,
meter on ohms at the cord plug, pins 1-2, 1-6, 2-6, 3-6, each with the leads both ways.
Chris: "303-307ohm so yeah". Read as the pins 1-2 figure [I: he did not name the
pins, the set model or whether the range is the two lead directions]. It agrees with
the 300 ohm termination of US 4,454,383 [D]. [M1]

## 2026-12-07 19:56 Unplugged sets by meter: three models (corrects the entry above)

The 303 to 307 ohm above was the BIS-34D, pins 1 to 2 (Chris). All readings as Chris
typed them; meter model, lead polarity and whether leads were swapped: not stated [?].

| Pins | BIS-34D | 10-button | BIS-10 |
|---|---|---|---|
| 1 to 2 | 303-307 ohm | 299 ohm | 302 ohm |
| 1 to 6 | 21.47 kohm | "7.88Ohm" as typed | 22.53 kohm |
| 2 to 6 | 21.47 kohm | 7.88 Mohm | 22.53 kohm |
| 3 to 6 | "started at under 1Mohm, then increased slowly, evenntually slowing to 2.1MOhm or so" | "started at -something, then slowly drianed to 0, then 4.845kOhm" | OL |

- 1 to 2 is 300 ohm on all three: the termination of US 4,454,383 [D], now [M] on the
  set side (three sets, one reading each).
- The 10-button's "7.88Ohm" for 1 to 6 must be 7.88 Mohm [I]: with 299 ohm between
  pins 1 and 2 the two readings to pin 6 cannot differ by more than 299 ohm. To confirm
  with Chris.
- 1 / 2 to 6: the two BIS sets about 22 kohm, alike on both wires; the 10-button
  7.88 Mohm. Unpowered, so this is the path through the unpowered bias circuit, not
  the bias a running set applies [I]. The capture headers show about 2.3 V idle with
  a 10-button set as with a BIS set (crude sort of the header medians by file name,
  not a controlled comparison), so the 10-button's bias is active when powered [I].
- 3 to 6: three different behaviours. Drift = a capacitor charging from the meter; a
  negative reading draining to zero = a capacitor still charged from use; OL = no
  conduction at the meter's test voltage, in that lead direction. A meter cannot say
  what the supply input draws in operation (B-22). [I]

## 2026-12-07 20:03 Voltages at the 410 by meter, jack 10 at the tap

Chris confirms the 10-button's 1 to 6 reading: megohms ("7.81 now MOhm").
Asked for: scope leads off first; meter on DC volts at the tap on jack 10. Readings as
typed (which lead on which pin was asked as red on the first-named pin; not confirmed):

| | No set | BIS-34D plugged in, idle |
|---|---|---|
| 3 to 6 | -48.31 V | -45.55 V |
| 1 to 6 | "about 1.825v" | "2.335v or so" |
| 2 to 6 | "about 1.850v" | "2.365 or so" |

- Supply: 2.76 V lower with one idle BIS-34D, so the feed has series resistance; with
  the set's current unknown the resistance is unknown (B-22). The -48 V is now two
  readings, 2026-12-04 and today, both jack 10. [M]
- Idle level with no set: 1.83 to 1.85 V on a meter against 1.66 to 1.76 V through the
  scope, so the scope does load the 410's bias; a source resistance of some tens of
  kilohms would do that [I, rough: different days, input resistances assumed 10 Mohm
  for the meter and 1 Mohm per scope channel].
- With a set: 2.335 / 2.365 V, the scope's 2.35 V. The set's bias is stiff by comparison.
- Pin 2 reads 25 to 30 mV above pin 1 in both cases. Expected from the traffic, not a
  DC offset [I]: a frame is about 2.4 % of the time (4.8 % with the reply), about
  1.45 V differential, and the idle words are mostly zero bits (pin 2 higher). The
  assistant had said the polls would not move the meter; they do, by this much.

## 2026-12-07 20:06 two holds in one capture (B-26): one reminder series, not two

Bench state from Chris before the take: line jacks A and B on the gateway; the 410 has
lost power since 2026-12-06 22:40, so factory defaults (rule 5). Probes moved to pins 1
and 2 for this take (Chris's "go" after being asked to).
Capture `2026-12-07_200644`, data pair, BIS-34D in the tap on jack 10, 250 s.
`tools/ring_merlin.sh 141 --seconds=240` sent 20:06:51.175, `142` sent 20:07:23.943.
Asked of Chris: answer each call, Hold, hang up, then leave the set alone.

| Capture time, s | Event |
|---|---|
| 2.942 / 3.017 | `83=6`, alert 8F |
| 4.392 | off hook; `83=3` at 4.567 |
| 5.342 | Hold (0x0163); `83` = 7, 3, 1, 8 from 5.442 |
| 6.667 | on hook; marker to `85=2` |
| 35.716 / 35.866 | `85=6`, alert 8F |
| 38.166 | off hook; `85=3` |
| 40.291 | Hold; `85` = 7, 3, 1, 8 from 40.391 |
| 41.541 | on hook; marker to `87=2` |
| 66.665, 129.487, 192.310 | alert 96, each one poll after 0x0000 (decoded lines 2669, 5182, 7695: 2513 polls apart, twice) |
| 245.208 | `83=0`: the far end released line A |

- One reminder series for the station, not one per held line. [M1]
- The second Hold did not restart it: the first reminder came 61.32 s (2453 polls)
  after the first Hold and 26.37 s after the second. [M1]
- The repeat is 2513 polls again (62.82 s), as in `2026-12-06_183326` (2514, 2512). [M]
- The first interval is again shorter than the repeat (by 60 polls, 1.5 s), inside the
  58.8 to 62.6 s seen before.
- What this does not settle: whether the reminders ride a free-running slow beat
  (A-16) or a timer started at the first Hold with some slack. The take was designed
  to compare two series and there was only one. A test that would: hold, wait for the
  reminder, retrieve the call, hold again at an arbitrary moment; under A-16 the new
  first reminder falls a whole number of beats (2513 / 15 polls = 4.188 s) after the
  old one. [I]
- What Chris heard: not yet asked.

Chris, after the take above: the reminders were "one short ring"; line B's call has
cleared.

## 2026-12-07 20:14 hold, retrieve, hold again: the reminder fits a 5.235 s beat, not 4.19 s

Capture `2026-12-07_201449`, data pair, BIS-34D in the tap on jack 10, 230 s.
`tools/ring_merlin.sh 141 --seconds=240` sent 20:14:55.609. Asked of Chris: answer,
Hold, hang up; after the first reminder lift, press line A, Hold again at any moment,
hang up; wait. Chris: "done, heard the second reminder and the third lol".

| Capture time, s | Decoded line | Event |
|---|---|---|
| 12.292 | | Hold (0x0163); `83` = 7, 3, 1, 8 |
| 14.142 | | on hook; marker to `85=2` |
| 70.389 | 2818 | alert 96, 58.097 s (2324 polls) after the Hold |
| 76.564 | | off hook: takes line B (`85=3`), as R4 says a lift never retrieves a held call |
| 77.714 | | line A button (key 68): `85` = 2, 0; `83` = 1, 3 |
| 80.489 | | Hold again; `83` = 7, 3, 1, 8 |
| 82.064 | | on hook |
| 138.411 | 5539 | alert 96, 57.922 s (2317 polls) after the second Hold |
| 201.234 | 8052 | alert 96, 2513 polls after the previous one |

Prediction written before the take (20:06 entry): under A-16 the reminder after the
re-hold falls a whole number of 4.188 s beats (2513 / 15 polls) after the first one.

- Result: 5539 - 2818 = 2721 polls = 16.24 such beats. Refuted. [M1]
- Second argument against 15 beats, independent of the first: the two first reminders
  are 189 and 196 polls (4.7 and 4.9 s) short of the 2513-poll repeat, more than one
  4.19 s beat. A count of beats can fall short by at most one beat. [M]
- What fits, found after the fact: a beat of 2513 / 12 = 209.4 polls (5.235 s), twelve
  to the repeat. 2721 polls = 12.99 beats (1.4 polls from 13); and all eight first
  intervals on record (2317 to 2504 polls) lie between 11 and 12 beats (2304 to 2513).
  Of the divisors 1 to 12 only 12 puts the 2721 on the grid. The timing study had
  named "5.2 s (12 to the 62.8 s)" as its second candidate, and its two transfer
  returns 3348 polls apart are 15.99 of these beats. Caution: the fit was looked for
  after seeing the data, over twelve candidates, so one such fit by chance is about
  1 in 8; with the first-interval range it is better than that, but it is one take.
  The reading "a free-running 5.235 s beat, the reminder on the twelfth beat after
  Hold" stays [I]; the fit is [M1].
- The two first intervals are nearly equal (2324, 2317 polls) because the two Hold
  presses happened to be 2728 polls = 13.03 beats apart, not because the timer is
  fixed: earlier captures gave 58.8 to 62.6 s.
- New [M1]: retrieving a held call and holding it again starts a new count (the
  reminder did not continue on the old 2513-poll series: 2721, not 2513).

## 2026-12-07 20:21 beat test repeated, prediction fixed beforehand: confirmed twice

Capture `2026-12-07_202102`, data pair, BIS-34D in the tap on jack 10, 230 s.
`tools/ring_merlin.sh 141 --seconds=240` sent 20:21:09.389. Prediction stated to Chris
before the take: a reminder after a re-hold falls a whole number of 5.235 s beats
(2513 / 12 = 209.4 polls) after the previous reminder, within a poll or two. Chris
re-held sooner than asked the first time and did a second retrieve and re-hold
("oh didn't wait, so I'll do it again in the middle"); afterwards: "done, heard the
reminders and it's hung up".

| Decoded line | Capture time, s | Event |
|---|---|---|
| 306 | 7.583 | Hold |
| 2732 | 68.230 | alert 96: 2426 polls after its Hold |
| 2954 | 73.780 | Hold again (retrieved at 71.955 s) |
| 5453 | 136.252 | alert 96: 2499 polls after its Hold; 2721 polls after the previous reminder |
| 6042 | 150.977 | Hold again (retrieved at 143.652 s) |
| 8384 | 209.524 | alert 96: 2342 polls after its Hold; 2931 polls after the previous reminder |

- 2721 polls = 12.99 beats (1.4 polls from 13); 2931 polls = 14.00 beats (0.8 polls
  from 14). Both inside the stated window; chance for each about 1 in 50. With the
  2721 of `2026-12-07_201449`: three intervals of three, two of them predicted. [M]
- First intervals 2426, 2499, 2342 polls = 11.58, 11.93, 11.18 beats: all between 11
  and 12, as "the twelfth beat after Hold" requires. Now eleven of eleven on record.
- Best beat from 12, 13 and 14-beat intervals together: about 209.4 polls, 5.234 s.
  Not a whole number of polls, so it is not counted from the poll clock; the word
  goes out on the next poll [I]. Where the beat comes from: [?].
- The reading [I]: the control unit keeps a free-running beat of 5.234 s; a station's
  hold reminder sounds on the twelfth beat after its Hold and every twelve beats
  after; retrieving the call and holding again restarts the count.
- Transfer Return against the same beat, from the table in the timing study (4.1),
  not re-read from the captures: release of the last digit to the return is 0.12
  beats at count 1; 2.42, 2.71, 3.00, 2.97 and 3.50 beats at count 3; 4.19 at count 5.
  "Between n - 1 and n beats" holds for six of the seven; the 3.50
  (`2026-12-06_003027`) does not fit. [I]

## 2026-12-07 20:29 take 16: the refusal ring D6 by microphone

Captures `2026-12-07_202933` (laptop microphone, input level 0.30, laptop beside the
BIS-34D) and `2026-12-07_202934` (data pair, 70 s, BIS-34D in the tap on jack 10).
Asked of Chris: 10-button set (jack 11) off hook on Line A; on the BIS-34D T/P to P,
two reminders, Administer, Auto Dial 11, Line A three times, T/P to centre; hang up
line 11. Chris: "done, heard three low rings".

Data pair: T/P to P 6.934 s; reminder 83 at 7.734 and 12.859 s; Administer (7C)
14.708 s; key 55 at 17.083 s (`94=1`, lines 1, `81=3`); key 68 at 21.233, 22.483 and
23.608 s, each answered by 0x0000 and alert D6 75 ms after the key (21.308, 22.558,
23.683 s), no lamp change; T/P to centre 27.983 s. As `2026-12-06_011535`. [M]

Microphone (`tools/mic_events.py`, then a scratch script: band-limited envelope for
the edges, autocorrelation of the band above 1.4 kHz for the carrier):

| Sound | On, s | Length | Carrier | Envelope line | Level in its band |
|---|---|---|---|---|---|
| reminder 83 | 11.037 | 602 ms | 758.0 Hz | 20.0 Hz | -42.3 dB |
| reminder 83 | 16.197 | 603 ms | 758.2 Hz | 20.0 Hz | -42.9 dB |
| D6 | 24.019 | 210 ms | 535.6 Hz | 20.3 Hz | -39.5 dB |
| D6 | 25.272 | 208 ms | 535.1 Hz | 20.3 Hz | -39.6 dB |
| D6 | 26.425 | 207 ms | 535.6 Hz | 20.1 Hz | -39.4 dB |

- Control for the method: the reminder's M tone reads 758.0 Hz (known 757.6). On the
  0.2 s rings the carrier estimate scatters by about 1 Hz.
- Prediction written on 2026-12-07 before any recording (`tools/synth_sounds.py
  describe D6`, the A-1 decode): L tone 538.79 Hz for 200.4 ms, warbled at 19.955 Hz.
  Measured: 207 to 210 ms, 535.4 Hz, warbled at 20 Hz. Length, tone (L, 0.6 % low,
  inside what L is known to, B-44) and warble agree. [M1: one take, three rings]
- The manual's "single, low-pitched ring" [D] and Chris's "three low rings" agree.
- Level: 3 dB above the quiet reminder in the same file. D6 has the full-level bit
  set, the reminder is the quiet form 13 to 15 dB under a full M ring, so D6 looks
  quieter than "full"; but levels have never been compared across pitches (B-41) and
  the bands differ, so this says nothing yet. [?]
- Clock offset: microphone = data + 2.711, 2.714, 2.742 s on the three D6 words.

## 2026-12-07 20:3x lamp video clip 1: ring-option lamps 6, D, 4 in program mode (B-16, B-17)

Capture `2026-12-07_203422`, data pair, 75 s, while Chris films the BIS-34D's line buttons with his
phone (slow motion asked for; not yet confirmed). Asked: T/P to P, Line A every ten
seconds until the lamp is back where it started, T/P to centre. In the file the set is
at P from the start. Lamp 83: 6 until 23.818 s, D until 28.767 s, 4 until 34.242 s, 6
until 37.992 s, D until 41.667 s, 4 until 44.092 s, 6 until T/P leaves P at 50.067 s.
Two rounds of the cycle Ring, Delayed Ring, No Ring; Line A ends on Ring. [M]
The video has not been seen yet; what the codes look like waits for it.

## 2026-12-07 20:40 lamp video filmed without a data capture (assistant's fault)

The slow-motion video of clip 1 came out six minutes long and huge (Chris); it is not
needed. A repeat at normal speed was started as `2026-12-07_203621` (50 s) before
Chris was ready; nothing was filmed during it. Chris fetched a phone holder and said
go. The two captures started after that (labels clip-1c, clip-1d) never ran: each
waited for "no capture running" with a `pgrep -f capture_atl.py` loop that matched its
own command line, so they waited on themselves until stopped at 20:40. The video
Chris made in that time therefore has no data capture beside it. It is still usable
[I]: the cycle 6, D, 4 is known from `2026-12-07_203422`, and the presses are visible
in the picture. Lesson for the tools: wait on the process id, not on a name pattern.
`2026-12-07_203621` is not empty of interest: between 19.99 and 26.77 s (about
20:36:41 to 20:36:48) it holds about 37 irregular lines, most of them in the second
from 25 s: control frames one or two bits short, status words c043 and 4043, and what
`tools/flag_census.py` counts as one attach with a flagged first reply. Something
disturbed the pair or the set's cord then. Not examined in the raw samples; Chris to
be asked what he was doing (moving the set, the tap or a cord?). Relevant to B-42 if
it was a cord. [?]
Chris, asked: "moved it around yeah" (which of set, tap or cord he did not say). So
handling the hardware produces short frames and the flag bits c043 / 4043 within
seconds [M1, uncontrolled]: in favour of the contact explanation of B-42, not a test
of it, since nothing says which contact moved.

## 2026-12-07 20:41 lamp video clip 1 repeated with the data pair

Chris: "let's do test 1 for exactness". Capture `2026-12-07_204130`, data pair, 60 s,
started directly at 20:41:30; Chris films the BIS-34D's line buttons at normal speed,
phone on a holder. T/P to P at 11.463 s. Lamp 83: 4 from 11.713 s (so the filming
without a capture had left Line A on No Ring), 6 from 16.588 s, D from 21.663 s, 4 from
26.338 s, 6 from 31.763 s, D from 36.562 s, 4 from 42.637 s, 6 from 46.512 s, D from
51.562 s, 4 from 56.936 s to the end of the file at 60 s. Lines B, C, D: 6 throughout.
The set was still at P and Line A on No Ring when the recording ended; what Chris did
after that is not recorded. [M]

## 2026-12-07 20:44 clip 2, first attempt: failed, Line A was on Delayed Ring

Capture `2026-12-07_204418`, data pair, 80 s; `tools/ring_merlin.sh 141 --seconds=120`
sent 20:44:25.324. Chris: "we need to retry clip 2 entirely". In the file: the call
arrives at 4.537 s as `83=6` then `83=4` one poll later and no alert (the Delayed Ring
picture of R3; Line A had been left on D or cycled to it after the 20:41 recording
ended). T/P to P 13.936 s (`83=D`), Line A pressed at 15.411 s (4) and 15.986 s (6 =
Ring), T/P to centre 18.111 s; alert 8F at 19.386 s and every 5.1 s to 39.960 s; `83=2`
at 41.060 s (the originate's 30 s timeout), lift at 41.385 s onto an idle line. Line A
is on Ring afterwards. [M1]

## 2026-12-07 20:45 the video of clip 1 measured: what codes 4, 6 and D look like (B-16, B-17)

Video from Chris's phone: `~/Downloads/20261207_204139.mp4` (64.7 s, 1080 x
1920, about 30 frames a second, 100 MB; not copied into the project). It is the
filming of capture `2026-12-07_204130`. Method (scratch scripts, not kept): the lamp
column cropped out of every frame with ffmpeg, mean red (red lamps) or green (green
lamps) in a 13 x 13 pixel box on each of the ten lamps of the five buttons beside the
dial pad, on / off by a threshold halfway between the 2nd and 98th percentile, frame
times from ffprobe. Clock offset from four lamp words against the first frame showing
them: capture time = video time + 6.23 to 6.26 s.

| Code on Line A | Red lamp | Green lamp |
|---|---|---|
| 4 (No Ring) | off | flashing, 0.50 s on / 0.50 s off |
| 6 (Ring) | on, steady | the same |
| D (Delayed Ring) | on, with one dark frame (now and then two) every 0.40 s | the same |

- The green flash has a period of 1.000 s over 58 cycles; the on and off halves read
  0.47 to 0.53 s at 33 ms a frame. It runs on unchanged through every change of code,
  and the four line lamps (A to D) switch in the same frames. [M1: one video]
- Against the phase bit (bit 12, flips at x.389 and x.889 s of the capture): green
  comes on at x.86 and goes off at x.36 to x.39 of capture time, so the lamp is on
  while the phase bit is 1, to within the 30 to 50 ms the video and the offset allow.
  First measurement in favour of "the phase bit is the flash timebase". [M1]
- Code D's red lamp is not a slow flash, as `PROTOCOL.md` 4.2 assumed: it is on and
  blinks off for one frame (33 ms; two frames a few times) every twelve frames,
  0.40 s. That is the "wink" of US 4,560,837, 350 ms on / 50 ms off [D]. The blinks of
  the three D stretches lie on one 0.40 s grid and do not restart at the lamp word,
  so the set times them itself. [M1]
- Intercom lamp (`81=1`): green steady, red off. Lines B to D (6): red steady.
- Limits: 30 frames a second; nothing here resolves the 50 ms flutter of code 8.

## 2026-12-07 20:48 clip 2, third attempt: codes 6, F, 7, 8 and A on Line A, filmed

Second attempt, capture `2026-12-07_204648` (call sent 20:46:55.068): ringing as
planned (83=6 from 4.403 s, two rings), answered 14.627 s, then the BIS-34D's handset
went down at 28.676 s and the call ended. Chris: "oh I see, I failed, you were
right" (the instruction "hang it up" meant the 10-button set).

Third attempt, capture `2026-12-07_204822`, data pair, 80 s, call sent 20:48:28.863,
queued behind the second so that it started as that one ended. Chris films line A.

| Capture time, s | Lamp 83 | Event |
|---|---|---|
| 4.577 | 6 | call rings (alert 8F 5.077 s) |
| 8.627 | 3 | answered at 8.427 s |
| 11.152 | F (through 6 for one poll) | line 11 on Line A too (it lifted at 9.83 s onto Line B: `94=1`, `85=1`) |
| 16.552 | 3 (through 6) | line 11 hung up, 16.502 s |
| 20.102 | 7 | Hold at 19.977 s |
| 20.152 / 20.177 / 20.202 | 3 / 1 / 8 | |
| 22.052 | 8 | on hook; marker to `85=2` |
| 29.876 | A | Line A button on hook at 29.801 s (`85=0`) |
| 35.426 | 3 | lift at 35.251 s |
| 37.101 | 2 | on hook 36.851 s: call ended (not held) |

- Code A stayed for 5.55 s, until the lift. It is a state ("held here and selected, on
  hook"), not a transition; the 0.85 s in `2026-12-06_211530` was that capture's time
  to the lift. Corrects `PROTOCOL.md` 4.2. [M: two captures]
- Code 7 lasted two polls (50 ms): one or two video frames at best.
- What the codes look like waits for the video.

## 2026-12-07 20:55 the video of clip 2 measured: what codes F, 8 and A look like (B-16, B-17)

Video `~/Downloads/20261207_204826.mp4` (37.4 s, about 30 frames a second,
56 MB; not copied into the project), the filming of capture `2026-12-07_204822`.
Method as for clip 1, boxes on the red and green lamps of Line A and Line B. Clock
offset from six lamp words (83 = 3, F, 3, 8; 85 = 1, 2): capture = video + 2.37 s,
each within one frame.

| Code on Line A | Capture time, s | Red lamp | Green lamp |
|---|---|---|---|
| 6 (ringing, selected) | 4.58 to 8.63 | on | 0.5 s on / 0.5 s off |
| 3 (in use here) | 8.63 to 11.15, 16.55 to 20.10, 35.43 to 37.10 | on | on |
| F (another station on the line too) | 11.15 to 16.53 | 0.5 s on / 0.5 s off | 0.5 s on / 0.5 s off, on exactly while red is off |
| 7 (after Hold) | 20.10 to 20.15 | on | on in both frames; too short to say more |
| 8 (held here) | 20.20 to 29.88 | off | fast flash: two frames on, one off, repeating every three frames |
| A (held here, selected, on hook) | 29.88 to 35.43 | on, steady | the same fast flash |

- Code 8's flutter repeats every three frames, 100 ms, for 9.5 s with a frame slipped
  three or four times: a period of 100 ms within about half a percent, as the 50 / 50 ms
  of US 4,560,837 [D]. The on / off split cannot be read at 30 frames a second. [M1]
- Code A = steady red plus code 8's green. Measured, no longer a guess: the value is
  2 + 8 as 3 is 2 + 1 and 6 is 2 + 4. [M1]
- Code F: red and green alternate, half a second each. [M1 by measurement; Chris's
  earlier description agrees]
- Phase bit: it goes to 1 at x.552 s and to 0 at x.052 s of this capture. Green in
  code 6 goes off at 5.075 s and on at 5.545 s; in F green comes on at 11.535 s. So
  green is on while the phase bit is 1, and in F red is on while it is 0. Second
  video with the same result (clip 1: 20:45 entry). [M]
- Code 7: two frames, both lamps lit in both. Red steady plus green wink (the
  additive reading, 2 + 5) and plain 3 look the same over 50 ms. Still [?].
- Line B's lamps agree with the words: green on 7.46 to 8.73 s of video (`85=1`,
  line 11 on Line B for 1.25 s), red on 19.89 to 27.45 s (`85=2`, the marker).

## 2026-12-07 21:0x movement test (B-42): the disturbance comes from the breadboard tap

Chris's idea: move the hardware and watch the data pair. Plan: a dial key as marker
before each of four moves, five seconds each: 1 the set's cord at the set, 2 the same
cord at the tap, 3 the tap's cord at the control unit's jack, 4 the breadboard and the
scope leads (clear of the pin 3 row). BIS-34D on hook, tap on jack 10.

Three recordings, because the assistant mishandled the starts (queued one recording
behind another and gave no usable "go"; Chris: "eww don't queue, let me know when to
go exactly", and later "we did this for hours and now you're getting into stuck
states"). The rule since: nothing is started while a recording runs; Chris says ready;
one command; "go" at once.

- `2026-12-07_205502`, abandoned after step 2: key 1 at 9.9 s, 1 irregular line at 16 s;
  key 2 at 19.2 s, 11 irregular lines at 24 to 25 s and 30 s.
- `2026-12-07_205710`, not used: no keys, 9 irregular lines at 10 to 19 s.
- `2026-12-07_205933`, the complete take (Chris: "done"): keys 1, 2, 3, 4 at 5.7, 10.3, 18.1 and
  24.9 s. From 4 s to 25.5 s, through the first three moves, not one irregular line and
  no flagged word. From 26 to 30 s, after key 4, 58 irregular lines (short frames,
  stray bursts, missing replies), and 2 more at 37 s; among them control words 0x8100
  and 0x9100 (bit 15) answered by 0x4043 (bit 14) at 28.462 and 28.962 s.

Reading: handling the breadboard tap and the scope leads damages frames on the link
itself, enough for the control unit to flag a missed reply and the set to answer the
flag; the cords and jacks did nothing in the complete take. [M1] In the abandoned take
the cord's tap end gave 11, which fits, since that plug sits in the breadboard
adapter. [I] So the bits 14 and 15 seen in idle captures are most likely made by the
bench tap, not by the Merlin [I]; A-2's reading of what the bits mean is untouched.
Not separated: breadboard against scope leads (moved together).

## 2026-12-07 21:2x supply current (B-22): hookup agreed by doing, no reading, the meter's fuse is blown

Hookup written out for Chris beforehand (in the session): tap's cord out of jack 10,
scope leads off the breadboard, pin 3 jumper on the control unit's side replaced by
the meter on DC current (red toward the set, black toward the control unit), clips not
probes, cord back in. Chris went ahead with it.
Result: "I got 0 and no[w] power to handset"; a jumper in the same spot powers the set,
so the wiring is right and the meter was open. The meter is a Fluke 117 (one current
input, the 10 A socket, 1 mA resolution). Fuse check on ohms from the V socket to the
A socket: OL. The fuse is blown (Chris: "quite possible I cooked the fuse a year
ago"). No current reading was taken. The set was unpowered through an open pin 3 for a
while with the data pair connected; it came up normally with the jumper. [M1]
Replacement per the manual [D]: 11 A, 1000 V fast, Fluke PN 803293.

## 2026-12-07 21:3x supply current of the BIS-34D by sense resistor (B-22)

Amended hookup, written out and agreed in the session: a resistor in series with pin 3
on a clear part of the breadboard (control unit breakout pin 3, jumper, resistor,
jumper, pin 3 row toward the set), the Fluke 117 on DC volts across it, red on the leg
toward the set; tap's cord out of jack 10 and scope leads off while wiring. Resistor:
"6 ohm", read 5.2 ohm on the 117; probes shorted read 0.0 ohm. So 5.2 +/- 0.1 ohm.
Jack 10, BIS-34D. Readings as Chris typed them (volts):

| State | Across 5.2 ohm | Current |
|---|---|---|
| on hook, idle | 0.117 V | 22.5 mA |
| handset off hook | 0.137 V | 26.3 mA |
| speakerphone on | 0.162 V | 31.2 mA |
| T/P at P | 0.135 min, 0.178 max, 0.148 avg | 26.0 to 34.2, average 28.5 mA |
| T/P at T (self-test) | 0.343 min, 0.362 max, 0.352 avg | 66.0 to 69.6, average 67.7 mA |

- Error about 2 % from the resistor, 1 % from the 1 mV step. [M1 per state]
- At about 46 V that is 1.0 W idle and 3.1 W in self-test. [I]
- With the 2.76 V sag measured earlier tonight for the same set idle (no resistor in
  circuit then): feed resistance of the 410 about 2.76 V / 22.5 mA = 123 ohm, if the
  feed is a plain resistance [I]. A pin 3 to 6 voltage at T would test that (about
  40 V predicted).
- Which line was taken off hook, and whether a call was up on the speakerphone: not
  stated.
Asked for pin 3 to 6 with the set at T (first try "OL": the meter was still on
millivolts). On DC volts: "-47.46". Whether the set was at T at that moment, and on
which side of the sense resistor the probes were, is not stated. It does not fit a
plain 123 ohm feed (about -40 V predicted at 68 mA), nor does it sit well with the
-45.55 V read earlier tonight for the same set idle. Not explained; a same-minute
set of three readings (no set, idle, T) asked for. [?]
Chris: the -47.46 V was with the set idle ("oh I didn't run self test"). Then, with
the switch at T: "-47.45". So pin 3 to 6 at the probe point moves by 0.01 V between
22.5 mA and about 68 mA: no sag from this set's load, a source resistance under about
half an ohm at that point [M1; probe side of the sense resistor not stated, the
control unit's side inferred, since the set's side would show 0.24 V from the
resistor alone]. The "123 ohm feed" of the entry above is withdrawn. The -45.55 V
(idle) and -48.31 V (no set) of the 20:0x entry are then not a load sag of this set;
what made them differ is open (other sets plugged in then? drift?). Asked: a reading
with the set unplugged now, and which other sets are on the 410. [?]

## 2026-12-07 21:4x supply voltage against load, read again (corrects the two paragraphs above)

Chris: "oh, I was reading it wrong". Pin 3 to 6 on DC volts, BIS-34D on jack 10
through the tap with the 5.2 ohm resistor still in pin 3:

| T/P | Pin 3 to 6 | Current (entry above) |
|---|---|---|
| centre, idle | -47.43 V | 22.5 mA |
| P | -47.22 to -47.32 V | 26.0 to 34.2 mA, average 28.5 |
| T, self-test | -46.40 to -46.50 V | 66.0 to 69.6 mA, average 67.7 |

"And you can hear the ringer sag almost."

- Idle to T: 0.98 V for 45 mA more, about 22 ohm; idle to P: 0.16 V for 6 mA, about
  27 ohm (coarse). So the supply does sag with the set's load, by about 22 ohm of
  source resistance at the probe point [M1]. If the probes were on the set's side of
  the sense resistor, 5.2 ohm of that is ours and the 410's feed is about 17 ohm;
  side not stated [?].
- Extrapolated to no load: about -47.9 V; the 20:0x entry read -48.31 V with no set.
- The "-47.46 / -47.45, no sag" readings and the "under half an ohm" drawn from them
  are void (misread, Chris). The "123 ohm" stays withdrawn. The -45.55 V of the 20:0x
  entry (idle) does not fit 22 ohm either (it would be about -47.5 V); unexplained,
  possibly a misreading too [?].
Chris: "this was without the resistor, the last 3 readings we just discussed". So
the 22 ohm is the 410's feed as seen at the tap (cords and tap contacts included),
none of it the sense resistor: feed resistance about 22 ohm [M1], open-circuit about
-47.9 V by extrapolation. The resistor was already out of circuit for those three.
Chris, to remove doubt: "the ONLY readings with resister in were the explicit ones
where I told you milivolts" (the 0.117 to 0.362 V set). Every pin 3 to 6 voltage
tonight was read without the resistor. A clean pass with both readings per state is
being set up (resistor back in).

## 2026-12-07 21:5x clean pass, column A: BIS-34D supply current again (B-22)

Resistor (5.2 ohm) back in series with pin 3; Fluke 117 on DC millivolts across it;
BIS-34D on jack 10 through the tap. Readings as typed (the minus sign is the lead
order):

| # | State | Across 5.2 ohm | Current | First pass |
|---|---|---|---|---|
| 1 | set unplugged | 0 | 0 | - |
| 2 | idle, on hook | -113.6 mV | 21.8 mA | 22.5 |
| 3 | handset off hook | -135.0 mV | 26.0 mA | 26.3 |
| 4 | speakerphone on | -160.6 mV | 30.9 mA | 31.2 |
| 5 | T/P at P | -134.5 to -175.4, avg -146.6 mV | 25.9 to 33.7, avg 28.2 mA | 26.0 to 34.2, avg 28.5 |
| 6 | T/P at T | -339.3 to -358.7, avg -349.5 mV | 65.3 to 69.0, avg 67.2 mA | 66.0 to 69.6, avg 67.7 |

The two passes agree within 3 % in every state (the first was read on the volts range
to 1 mV). BIS-34D supply current is [M].
Resistor read again in place with all power cut: "oscillates between 5.1 and
5.2ohm". So 5.15 +/- 0.05 ohm; the currents above (computed with 5.2) are up to 1 %
low. Idle then 22.1 mA, self-test average 67.9 mA.

## 2026-12-07 22:0x clean pass, column B: supply voltage at the set in the same states

Leads: red on the resistor's leg toward the set, black on pin 6; DC volts. Readings
as typed; currents from column A with 5.15 ohm.

| # | State | Pins 3-6, set side | Current | Drop from no-load | Drop / current |
|---|---|---|---|---|---|
| 1 | set unplugged (read last) | -48.19 V | 0 | - | - |
| 2 | idle | -47.32 or -47.33 V | 22.1 mA | 0.87 V | 39 ohm |
| 3 | handset off hook | -47.22 V | 26.2 mA | 0.97 V | 37 ohm |
| 4 | speakerphone on | -47.06 V | 31.2 mA | 1.13 V | 36 ohm |
| 5 | T/P at P | -46.92 to -47.18, avg -47.10 V | 26.1 to 34.1, avg 28.5 mA | 1.09 V | 38 ohm |
| 6 | T/P at T | -45.97 to -46.06, avg -46.01 V | 65.9 to 69.7, avg 67.9 mA | 2.18 V | 32 ohm |

- All of these include the 5.15 ohm resistor. Slope from idle to self-test: 1.315 V
  for 45.8 mA = 28.7 ohm, so 23.6 ohm without the resistor; the pass without the
  resistor an hour earlier gave 21.7 ohm (-47.43 V idle, -46.45 V at T). [M]
- The line through idle and self-test meets zero current at -47.96 V, 0.23 V short of
  the measured -48.19 V (0.39 V short in the earlier pass, -47.92 against -48.31 V).
  So the feed is not a plain resistance down to zero current: a fixed few tenths of a
  volt appear with the first milliamps. What does that (a diode, a regulator, the
  supply's own regulation) is not known. [M1 for the offset, ? for the cause]
- The -45.55 V logged at 20:0x for the idle set fits none of this (three later idle
  readings: -47.43, -47.46, -47.32 V). Taken as a misreading. [I]
- Power: 1.04 W idle, 3.1 W in self-test.

## 2026-12-07 22:1x other sets, volts pass: first set (taken as the BIS-10, to confirm)

Leads as column B (set side of the 5.15 ohm resistor to pin 6), DC volts, set in the
tap on jack 10. Chris did not label the set; he had named the BIS-10 first.

| # | State | Pins 3-6, set side |
|---|---|---|
| 1 | idle, on hook | -47.62 V |
| 2 | handset off hook | -47.48 V |
| 3 | speakerphone on | -47.32 V at minimum volume, -46.88 V at maximum |
| 4 | T/P at T | -46.91 to -47.04, avg -46.98 V |

Chris: "I realize speakervone volume matters"; the same on the BIS-34D: -47.06 to
-46.76 V. So the speakerphone rows of the earlier passes (BIS-34D: -47.06 V, 31 mA)
were at or near minimum volume, and what was playing (dial tone?) is not recorded.
With the BIS-34D line (-47.96 V less 28.7 ohm x I) these voltages would mean about
12 mA idle, 17 mA off hook, 22 to 38 mA on the speakerphone, 34 mA in self-test; the
millivolt pass will say. [I until then]

## 2026-12-07 22:2x other sets, volts pass: the 10-button set

Same leads, DC volts, the classic 10-button set in the tap on jack 10 (Chris: "for
the 10 button set").

| # | State | Pins 3-6, set side |
|---|---|---|
| 1 | idle, on hook | -47.57 V |
| 2 | handset off hook | -47.54 V |
| 3 | speaker on | -47.45 V at minimum volume, -47.18 V at maximum |
| 4 | T/P at T | -47.18 to -47.11, avg -47.15 V; "with the volume maxed, it was avg -47.05" |

So the ringer volume changes the self-test load as the speaker volume changes the
speakerphone load. The volume settings during the BIS-34D and first-set (BIS-10)
self-test readings are not recorded [?]. No unloaded reading was taken between the
sets. What the speaker was playing: not stated.

## 2026-12-07 22:3x other sets, millivolt pass: 10-button and BIS-10 supply current

Resistor read again: 5.1 ohm (Chris: "we're at a 5.1 resistor read"). Fluke 117 on DC
millivolts across it. Currents with 5.1 ohm. The first set of the volts pass was the
BIS-10 (Chris labels both here).

| # | State | 10-button, mV | Current | BIS-10, mV | Current |
|---|---|---|---|---|---|
| 1 | idle, on hook | 76.6 | 15.0 mA | 79.4 | 15.6 mA |
| 2 | handset off hook | 84 | 16.5 mA | 95.6 | 18.7 mA |
| 3 | speaker on, min to max volume | 98 to 141.5 | 19.2 to 27.7 mA | 118 to 187.4 | 23.1 to 36.7 mA |
| 4 | T/P at T (ringer at maximum asked) | 153.92 to 167.4, avg 160.6 | 30.2 to 32.8, avg 31.5 mA | 155.8 to 175.6, avg 165.3 | 30.5 to 34.4, avg 32.4 mA |

- Both draw about 0.7 W idle and under 1.8 W at their worst seen. [M1]
- Against the volts pass (different moments, volume settings not matched exactly):
  BIS-10 idle to speaker maximum 0.74 V for 21 mA, 10-button 0.39 V for 12.7 mA: 35 and
  31 ohm with the resistor, 30 and 26 ohm without. Same order as the BIS-34D's 23 ohm;
  call the feed 23 to 30 ohm. [M1]
- What the speaker was playing in row 3: not stated.

Chris at the end: "got 5.2 on the resistor in the end fyi". Three readings of it
tonight: 5.2, 5.1 to 5.2, 5.1, 5.2 ohm: 5.15 +/- 0.05, so every current is good to
about 1 % from the resistor. The BIS-34D's full-volume speakerphone and self-test
currents were not read. Reference documents, `BENCH.md` section 2, `OPEN.md` and
`PLAN.md` updated at 22:30; the bench state at the end is not confirmed (asked).

## 2026-12-07 22:35 bench state at the end of the session

Chris: "yes, we're back to normal, 34D plugged into tap (10), 10 button into 11,
BIS-10 into 12. scope lead not on breadboard". The sense resistor is out and the
pin 3 jumper back. `BENCH.md` section 2 rewritten to match.

## 2026-12-07 22:48 decision D-23: audio is switched in software (fully digital); end goals

No bench work. Laid out for Chris in the session: A, a codec on every station's audio
pairs with all connecting and mixing in software (about 20 converter channels for 10
stations and 4 lines; risk: echo at each two-wire port); B, station pairs joined by
analogue switches with codecs only at the SIP lines (fewer converters; every bridging
behaviour and the number of talk paths fixed in copper; only "closer to the 410" if
the 410 works that way, which is not verified). Both need the same port front end
(B-20 not measured). Permanent only at the multi-port PCB. Claude recommended A.

Chris: "Yeah so without actually tracing the internals of the 410, which I don't care
to do, or dump actual ROMs, sticking in software is the way to go. Fully digital is
great. If we ever enhance the mini 410 we'll go from there. but our main goal in the
end is 1. faithful emulation in software 2. the ability to iterate quickly
3. comprehensive documentation and archival of the protocol verified by being able
to re-create it"

Recorded: `OPEN.md` D-23 decided; `DESIGN.md` decisions table; `PLAN.md` goals and
Next; `CLAUDE.md` state. He also confirmed this is not the earlier fork (D-22), which
stands. Not traced, by his choice: the 410's internal audio path and its ROMs.

## 2026-12-07 22:55 correction to goal 1

Chris: "I should have said faithful emulation _with_ software. cos yeah, we should be
able to drive real hardware if we know we're right." So goal 1 reads "faithful
emulation with software", and "re-create it" in goal 3 includes real sets working
against our hardware, after the software model is shown right against the captures.
D-23 (fully digital) is unchanged. D-2 is unchanged: driving a set still waits for
the written plan and his agreement. `PLAN.md` corrected.

## 2026-12-07 23:30 next move: software emulators; three agents' paper work

No bench work. Chris: "tonight should be us building emulators in software primarily
so that we have our logic in a way a human can interact with"; and "the emulators
should be not 'I pressed button and 410 did X' it should be 'I pressed button which
sent control signal'"; "unknowns we can still say unknown". He asked for the plan to
be written for a fresh session: `EMULATOR-PLAN.md`. Agents: an evaluation of the
emulators (report only, summarised in that plan); `DRIVE-AD3-DRAFT.md` (driving a set
from the AD3: feasible on paper, unreviewed, nothing agreed); a search for faceplate
drawings into `faceplates/` (running at the time of writing).
