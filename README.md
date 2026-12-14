# Prime Number Plot

A Manim animation that plots prime numbers on a spiral and colors each point
and its label with the same repeating rainbow palette.

## Requirements

- Python 3.14 or newer
- Manim Community Edition 0.22.1 or newer
- NumPy
- Manim's rendering dependencies, including FFmpeg and LaTeX for the title scene
- The Montserrat font for the title scene

Install the Python packages with:

```bash
python -m pip install "manim>=0.22.1" numpy
```

Follow the [Manim installation guide](https://docs.manim.community/en/stable/installation.html)
for platform-specific system dependencies.

## Render the scenes

From this directory, render the prime plot:

```bash
manim -pqh main.py PrimePlot
```

Render the title card:

```bash
manim -pqh main.py Prime_Plot_Title
```

The `-p` option opens the rendered video when complete. Remove it when rendering
without a preview.

## How it works

- `is_prime` checks whether a number is prime by testing divisors up to its
  square root.
- `PrimePlot` finds primes from 2 through 30,000, maps them to spiral
  coordinates, and displays a dot and matching label for each prime.
- A repeating rainbow gradient colors the points and labels. The camera
  animates outward to reveal the plotted cluster.
- `Prime_Plot_Title` creates a title card with the spiral formula.

The plot's maximum value, coordinate ranges, and animation settings can be
adjusted in `main.py`.
