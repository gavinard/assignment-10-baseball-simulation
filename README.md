# Assignment 10: Baseball Projectile Simulation

This project investigates how air resistance affects a baseball's trajectory.

## Research question

How does air resistance affect a baseball's range, maximum height, flight time,
and optimal launch angle?

## Project stages

1. Simulate a baseball with gravity only (`simulate_baseline.py`).
2. Add two-dimensional quadratic air resistance.
3. Run the model for many launch angles and compare the results.
4. Save generated data as CSV files and create plots.

## First model: gravity only

The baseline model uses these equations:

\[
a_x = 0, \qquad a_y = -g
\]

The program advances time in small increments. At each increment it calculates
the ball's velocity and position, then saves that simulated measurement. This
is called a numerical simulation.

## Running the project

After Python and the packages in `requirements.txt` are installed, run:

```powershell
python simulate_baseline.py
```

The program writes generated data to `data/` and a plot to `plots/`.
