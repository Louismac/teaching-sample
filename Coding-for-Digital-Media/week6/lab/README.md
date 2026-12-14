# Week 6: Cut and paste audio

**Coding idea:** slicing and arrays

## Check out the code we saw in the lecture

Run every example from the top folder of the repository, for example:

    python week6/week6-waveform.py

Quit with `q`. These examples need `librosa` as well as Dorothy.

### Examples, in lecture order

| File | What it shows |
|---|---|
| `week6-waveform.py` | Load a sound, print its length in samples and seconds, draw the waveform with a playhead |
| `week6-cut.py` | Cut by seconds: the first second, the last second and the middle, joined in a new order |
| `week6-bars.py` | Cut by beats: work out samples per bar and per beat, then slice on the beat |
| `week6-paste.py` | Paste: overwrite two beats of one sound with two beats of another |
| `week6-mix.py` | Mix: add two sounds together so both are heard |
| `week6-quieter.py` | Volume: multiply every sample by a number |
| `week6-fadein.py` | Fade: multiply by a ramp made with `np.linspace` (as written, the ramp runs from 1 to 0, so it fades out) |
| `week6-reverse.py` | Reverse with `np.flip` |
| `week6-slower.py` | Speed: play the same samples at half the sample rate |
| `week6-faster.py` | Speed: resample, then play at the original rate |
| `week6-paste-into-blank.py` | A blank tape: paste and mix sounds into 60 seconds of silence |
| `week6-paste-into-blank-rhythmic.py` | A blank tape with rhythm: place one drum hit at calculated beat positions in a loop |
| `week6-beat-match.py` | Extension: stretch one loop so its tempo matches another |

Helpers: `util.py` draws the bar and beat lines over the waveform. `fft.py` is an older spectrum sketch that uses a drawing call from a previous version of Dorothy and may not run; week 7 has the current version.

## Open Exercise

- **Core:** Make a 30-second collage on a blank tape from at least three sounds, using cut, paste and one edit.
- **Stretch:** Introduce some complexity either where you are pasting your sounds (e.g. try cutting on beats, or use a loop to place sounds in a rhythm) or manipulate your source sounds in code (you can add fades, a reverse or a speed change).
- **Open:** Try to make whole piece from a single source sound!

Sounds are in `week6/audio/`. `exercises/` has 10 short exercises with `ANSWERS.md`.
