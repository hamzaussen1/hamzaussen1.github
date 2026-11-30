# Qabyldau AI

A mobile app that turns a recorded doctor visit into a clear card for the patient:
complaints, diagnosis, medicines and how to take them, tests, next visit — in
Kazakh, Russian or English. Works with mixed Kazakh–Russian speech.

Project for Infomatrix-Asia 2027 (AI Programming). Full specification: [SPEC.md](SPEC.md).

## Status

- [x] Stage 1 tooling: test set of 10 dialogues, metrics, STT comparison script — see [eval/README.md](eval/README.md)
- [ ] Stage 1 results: record the dialogues and choose the speech-to-text provider
- [ ] Stage 2: server
- [ ] Stage 3: app — recording and visit card
- [ ] Stage 4: reminders, sharing, read-aloud
- [ ] Stage 5: user testing
- [ ] Stage 6: documentation and demo video

## Safety

The app only retells what the doctor said. It does not give medical advice.
Every fact on the card is linked to a quote from the recording.
