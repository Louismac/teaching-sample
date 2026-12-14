# Answers: week3 exercises

Try each exercise before you look. The answer shows one way; yours may differ and still be right.

## 01 · ex01_text_and_numbers.py

Change

```python
label = "mouse x: " + dot.mouse_x
```

to

```python
label = "mouse x: " + str(dot.mouse_x)
```

`+` adds numbers but joins strings, so Python won't guess which you mean when there's one of each. `str()` turns the number into text first.

## 02 · ex02_left_or_right.py

Change

```python
if dot.mouse_x > 0:
```

to

```python
if dot.mouse_x < dot.width // 2:
```

`dot.mouse_x > 0` is True almost everywhere, so it's nearly always red. Comparing with `dot.width // 2` splits the window in half.

## 03 · ex03_top_left_only.py

Change

```python
if dot.mouse_x < half_w or dot.mouse_y < half_h:
```

to

```python
if dot.mouse_x < half_w and dot.mouse_y < half_h:
```

Top left means left **and** top. Bonus: change the comparisons to light up the bottom right quarter instead.

## 04 · ex04_cat_detector.py

Change

```python
# print(amp)
```

to

```python
print(amp)
```

Change

```python
self.threshold = 1.0
```

to

```python
self.threshold = 0.1
```

`print()` is the quickest way to find out what's actually in a variable. Around 0.1 should work for meow.wav, but the best value depends on your file and speakers. Finding it by experiment is the skill being practised.

## 05 · ex05_stuck_at_zero.py

Change

```python
def setup(self):
    self.face = [
        (450, 300), (437, 361), (400, 411), (346, 442), (284, 449), (225, 429),
        (178, 388), (153, 331), (153, 268), (178, 211), (224, 170), (284, 150),
        (346, 157), (400, 188), (437, 238), (270, 250), (256, 269), (233, 261),
        (233, 238), (256, 230), (370, 250), (356, 269), (333, 261), (333, 238),
        (356, 230), (356, 376), (330, 393), (300, 400), (269, 393), (243, 376)
    ]

def draw(self):
    self.index = 0
    dot.background
```

to

```python
def setup(self):
    self.face = [
        (450, 300), (437, 361), (400, 411), (346, 442), (284, 449), (225, 429),
        (178, 388), (153, 331), (153, 268), (178, 211), (224, 170), (284, 150),
        (346, 157), (400, 188), (437, 238), (270, 250), (256, 269), (233, 261),
        (233, 238), (256, 230), (370, 250), (356, 269), (333, 261), (333, 238),
        (356, 230), (356, 376), (330, 393), (300, 400), (269, 393), (243, 376)
    ]
    self.index = 0

def draw(self):
    dot.background
```

Set things up once in `setup()`, change them in `draw()`. `self.` makes the variable belong to the sketch, so it keeps its value from one frame to the next.
