# Week 3: Editing

**Coding idea:** conditionals and state

## Check out the code we saw in the lecture

Run every example from the top folder of the repository, for example:

    python week3/week3-cut.py

Quit with `q`.

### Examples, in lecture order

| File | What it shows |
|---|---|
| `week3-cut.py` | The first cut |
| `week3-cut-else.py` | else: what to do otherwise |
| `week3-three-shots.py` | elif: more than two shots |
| `week3-mouse-cut.py` | Let the viewer make the cut |
| `week3-hotspot.py` | and: both must be true |
| `week3-caption.py` | A layer that appears for a while |
| `week3-flash.py` | A condition on the frame count |
| `week3-remember.py` | A position the sketch remembers |
| `week3-bounce.py` | An if can change the state: bounce |
| `week3-latch.py` | A cut that happens once and stays |
| `week3-dissolve.py` | A dissolve is a cut that takes time |
| `week3-amplitude.py` | Amplitude: how loud is it right now? |
| `week3-gate.py` | A gate: cut on the volume |
| `week3-sound-state.py` | Sound and state together |

## Confirming Python concepts (Bottom up)

`exercises/` has 5 short exercises with `ANSWERS.md`.

## Open Exercise (Top Down)

- **Core:** Make a short edit of at least three shots, cut by time with `if`, `elif` and `else`, with one caption that appears and disappears.

- **Stretch:** Add state to your edit. This can be a dissolve, or a cut that the viewer triggers and that stays. This could even be triggered by sound!

- **Open:** If you are getting comfortablr you can try an interactive film where the viewer's mouse decides what is seen. Or a music video cut entirely on volume.

Pictures are in `media/` at the top of the repository. 

`c4dm.py` in this folder provides `load` and `load_folder`.
