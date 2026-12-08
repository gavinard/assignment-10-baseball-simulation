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

## Verified results

Using an initial speed of 40 m/s and a 45 degree launch angle, the
gravity-only model produced a range of 162.63 m, a maximum height of 40.63 m,
and a flight time of 5.75 s. With the selected baseball drag assumptions, the
same launch produced a range of 84.53 m, a maximum height of 27.31 m, and a
flight time of 4.69 s.

An angle sweep from 10 to 80 degrees found that the gravity-only model has its
greatest range at 45 degrees (162.63 m), while the drag model has its greatest
range at 40 degrees (85.37 m). Air resistance makes high-angle launches spend
more time losing energy to drag, shifting the optimal angle below 45 degrees.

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
