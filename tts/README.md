# tts/

`learnbox-tts`: the text-to-speech service behind the **Listen** button.

- A small Python HTTP service on a Unix socket only (no network port).
- The Go server is its only client: it extracts the lesson text, keeps the
  audio cache and asks for one chunk at a time.
- Runs as its own user, started on demand, with a memory cap.

`test_learnbox_tts.py` holds its tests.
