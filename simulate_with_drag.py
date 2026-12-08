"""Generate and analyze a baseball trajectory with quadratic air resistance.

This program uses the same numerical time-step approach as simulate_baseline.py.
The difference is that it calculates an air-drag force at every step and applies
it in the direction opposite to the baseball's current velocity.
"""

from pathlib import Path
import math

import matplotlib.pyplot as plt
import pandas as pd

from simulate_baseline import simulate_projectile


# --- Physical assumptions ---
GRAVITY = 9.81  # m/s^2
AIR_DENSITY = 1.225  # kg/m^3, sea-level air density
BASEBALL_MASS = 0.145  # kg
BASEBALL_DIAMETER = 0.073  # m
DRAG_COEFFICIENT = 0.47  # approximate value for a ball
INITIAL_SPEED = 40.0  # m/s, about 90 mph
LAUNCH_ANGLE_DEGREES = 45.0
TIME_STEP = 0.01  # s

# The frontal area is the circular face presented to the direction of motion.
BASEBALL_AREA = math.pi * (BASEBALL_DIAMETER / 2) ** 2


def simulate_projectile_with_drag(initial_speed, launch_angle_degrees, time_step):
    """Return time-step data for a baseball affected by gravity and air drag."""
    launch_angle_radians = math.radians(launch_angle_degrees)
    velocity_x = initial_speed * math.cos(launch_angle_radians)
    velocity_y = initial_speed * math.sin(launch_angle_radians)

    time = 0.0
    position_x = 0.0
    position_y = 0.0
    measurements = []

    while True:
        speed = math.hypot(velocity_x, velocity_y)

        # Quadratic drag magnitude: F_d = 1/2 * rho * C_d * A * v^2.
        # Writing each component as -factor * v_component guarantees that
        # drag points opposite the complete two-dimensional velocity vector.
        drag_factor = 0.5 * AIR_DENSITY * DRAG_COEFFICIENT * BASEBALL_AREA * speed
        drag_force_x = -drag_factor * velocity_x
        drag_force_y = -drag_factor * velocity_y

        acceleration_x = drag_force_x / BASEBALL_MASS
        acceleration_y = (drag_force_y / BASEBALL_MASS) - GRAVITY

        measurements.append(
            {
                "time_s": time,
                "x_m": position_x,
                "y_m": position_y,
                "vx_m_per_s": velocity_x,
                "vy_m_per_s": velocity_y,
                "speed_m_per_s": speed,
                "drag_force_x_N": drag_force_x,
                "drag_force_y_N": drag_force_y,
                "drag_force_magnitude_N": drag_factor * speed,
            }
        )

        # Euler's method: calculate acceleration, then advance velocity and position.
        velocity_x += acceleration_x * time_step
        velocity_y += acceleration_y * time_step
        position_x += velocity_x * time_step
        position_y += velocity_y * time_step
        time += time_step

        if position_y < 0.0:
            break

    return measurements


def summarize_trajectory(data):
    """Return range, flight time, and maximum height from generated data."""
    return {
        "range_m": data[-1]["x_m"],
        "flight_time_s": data[-1]["time_s"],
        "maximum_height_m": max(row["y_m"] for row in data),
    }


def save_comparison_plot(baseline_data, drag_data, plot_path):
    """Save a plot that directly compares no-drag and drag trajectories."""
    plt.figure(figsize=(9, 5))
    plt.plot(
        baseline_data["x_m"],
        baseline_data["y_m"],
        label="Gravity only",
        color="gray",
        linestyle="--",
    )
    plt.plot(
        drag_data["x_m"],
        drag_data["y_m"],
        label="Gravity and air resistance",
        color="firebrick",
        linewidth=2,
    )
    plt.title("Effect of Air Resistance on a Baseball Trajectory")
    plt.xlabel("Horizontal position (m)")
    plt.ylabel("Vertical position (m)")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(plot_path, dpi=150)
    plt.close()


def main():
    """Generate both models, export drag data, and make a comparison plot."""
    data_directory = Path("data")
    plot_directory = Path("plots")
    data_directory.mkdir(exist_ok=True)
    plot_directory.mkdir(exist_ok=True)

    baseline_measurements = simulate_projectile(
        INITIAL_SPEED, LAUNCH_ANGLE_DEGREES, TIME_STEP
    )
    drag_measurements = simulate_projectile_with_drag(
        INITIAL_SPEED, LAUNCH_ANGLE_DEGREES, TIME_STEP
    )

    baseline_data = pd.DataFrame(baseline_measurements)
    drag_data = pd.DataFrame(drag_measurements)
    summary = summarize_trajectory(drag_measurements)

    csv_path = data_directory / "drag_trajectory.csv"
    plot_path = plot_directory / "trajectory_comparison.png"
    drag_data.to_csv(csv_path, index=False)
    save_comparison_plot(baseline_data, drag_data, plot_path)

    print("Air-resistance simulation complete")
    print(f"Range: {summary['range_m']:.2f} m")
    print(f"Maximum height: {summary['maximum_height_m']:.2f} m")
    print(f"Flight time: {summary['flight_time_s']:.2f} s")
    print(f"Generated data: {csv_path}")
    print(f"Comparison plot: {plot_path}")


if __name__ == "__main__":
    main()
