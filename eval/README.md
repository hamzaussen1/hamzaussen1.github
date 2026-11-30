# Evaluation (stage 1)

This folder holds the test set and the scripts that measure how well the AI works.

```
eval/
├── dialogues/            10 scripted doctor visits (text + "correct" card)
│   └── 01_ru_therapist_tonsillitis/
│       ├── script.txt          what the actors read
│       ├── meta.json           language, output language, medication names to check
│       └── expected_card.json  hand-written correct visit card
├── audio/                recordings (NOT in git, except demo_* files)
├── results/              comparison tables (transcripts cache is not in git)
├── metrics.py            WER and medication-name matching (written by hand)
├── dataset.py            reads the dialogues
├── check_dialogues.py    checks that every quote in expected cards is in the script
└── compare_stt.py        runs speech-to-text providers and builds the results table
```

## The test set

| # | Folder | Speech | Card language | What it tests |
|---|---|---|---|---|
| 1 | 01_ru_therapist_tonsillitis | ru | ru | antibiotic course, "only if fever" medicine |
| 2 | 02_ru_cardiology_hypertension | ru | ru | **unclear dose** (bisoprolol) must not be guessed; elderly patient + son |
| 3 | 03_ru_pediatric_rotavirus | ru | ru | unusual frequency ("every 5–10 minutes"), syrup in ml |
| 4 | 04_kk_therapist_flu | kk | kk | no antibiotic prescribed — AI must not add one |
| 5 | 05_kk_pediatric_anemia | kk | kk | drops, 2-month course, continue an existing medicine |
| 6 | 06_kk_dentist_extraction | kk | kk | many after-care rules, "starting tomorrow" |
| 7 | 07_mixed_gastro_gastritis | mixed | ru | code-switching inside sentences; Nurofen is **forbidden**, not prescribed |
| 8 | 08_mixed_endocrine_diabetes | mixed | kk | dose changes after week 1 |
| 9 | 09_mixed_pediatric_otitis | mixed | ru | **unclear dose** + nose drops **without a name** |
| 10 | 10_mixed_neuro_back_pain | mixed | kk | elderly patient + granddaughter, 3 new medicines + 1 existing |

The dialogues are fictional and were written for this project. They contain no real patient data.

`segment_ids` in `expected_card.json` point to script lines (0 = first spoken line).
They are filled automatically by `python -m eval.check_dialogues --fix`.

The medication object has one field more than SPEC 8.2: `as_needed` (true for
"take only if the fever is above 38.5"). Such medicines get no automatic reminders.

## How to record

1. Two or three people read one `script.txt`, each person their role. Lines starting
   with `#` and text in `[brackets]` are not read aloud.
2. Speak naturally, like in a real clinic. Small mistakes and pauses are fine —
   but do not change medication names, doses or numbers.
3. Where a line says `[неразборчиво]` / `[күбірлеп]`, the doctor mumbles on purpose.
4. Record with a normal phone voice recorder, phone lying on the table between people
   (like a real visit). Try to record 2–3 dialogues in a noisier room too.
5. Save the file as `eval/audio/<folder name>.<ext>`, for example
   `eval/audio/04_kk_therapist_flu.m4a`. Supported: m4a, mp3, wav, ogg, opus, aac, flac, webm.
6. Everyone who is recorded must agree. Recordings stay on your computer
   (`eval/audio/` is in `.gitignore`).

## How to run

From the repository root:

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r server/requirements.txt
cp server/.env.example server/.env                  # then put your API key(s) in server/.env

python -m pytest eval/tests                         # unit tests
python -m eval.check_dialogues                      # check the test data
python -m eval.compare_stt --providers openai_whisper elevenlabs
```

`ffmpeg` must be installed. Each recording is sent to each provider only once;
the result is cached in `eval/results/transcripts/`, so re-running is free.
The table is saved to `eval/results/stt_comparison.md`.

## Metrics

- **WER (word error rate)** = (replaced + missing + extra words) / words in the script.
  Texts are lowercased and punctuation is removed before comparing.
  Known limitation: if a provider writes numbers as digits ("500") while the script
  has words ("пятьсот"), this counts as an error. It affects all providers, so the
  ranking is still fair, but absolute WER is a bit pessimistic.
- **Drug names exact / close** — share of medication names from `meta.json` that
  appear in the transcript. Kazakh and Russian endings are allowed
  ("парацетамолды" counts for "парацетамол"). *Close* also allows a small spelling
  mistake (similarity ≥ 0.8), which the language model can often still fix.
- **Timestamps** — does the provider give time-coded segments? Needed for the
  "listen to the original" button.
