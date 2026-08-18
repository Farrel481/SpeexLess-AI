# REN Desktop

REN is a push-to-talk AI companion prototype.

This first milestone provides a dependency-free Python desktop interface:

- REN state indicator
- Start/stop session controls
- Conversation view
- Text input that behaves like a future voice transcription

No audio is captured and no AI service is called yet. Those capabilities deliberately arrive in later milestones.

## Run

Windows includes the Python launcher. From this directory, run:

```powershell
py app.py
```

## Planned milestones

1. Push-to-talk and text-to-speech.
2. Local Ollama integration and optional online provider adapter.
3. Image and screenshot context.
4. Headset-button experiments.
5. Android port.

## Privacy principle

REN should only activate its microphone during a user-initiated listening session. Audio must not be retained by default.

