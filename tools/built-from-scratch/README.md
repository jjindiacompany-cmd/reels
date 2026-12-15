# Built From Scratch renderer (Parts 2-9 style)
- episodes.py: per-episode text (hook, 6 steps, fact, end/tease), title, description, tags.
- s_<key>.py: one drawing module per structure: background(c, gt) + layers L1..L6 (each draws its step, a = 0..1 progress).
- tts.py: Kokoro voice am_michael, speed 1.05 -> /home/claude/bfs/audio (model files in /home/claude/kk from kokoro-onnx release model-files-v1.0).
- build.py <part...>: renders 1080x1920 30fps video + voice + generated music -> /home/claude/bfs/out.
Paths assume the folder is copied to /home/claude/bfs. Needs: pip install pycairo kokoro-onnx soundfile; Poppins font.
