"""Generate and analyze a gravity-only baseball trajectory.

This is the verified starting point for the Assignment 10 project. It uses a
small time step to generate position and velocity data until the baseball
returns to ground level. A later version will add air resistance.
"""

from pathlib import Path
import math

import matplotlib.pyplot as plt
import pandas as pd


# --- Physical assumptions ---
GRAVITY = 9.81  # m/s^2, downward acceleration near Earth's surface
INITIAL_SPEED = 40.0  # m/s, about 90 mph
LAUNCH_ANGLE_DEGREES = 45.0  # degrees above horizontal
TIME_STEP = 0.01  # seconds; smaller values improve numerical accuracy


def simulate_projectile(initial_speed, launch_angle_degrees, time_step):
    """Return time-step data for a projectile affected only by gravity.

    Parameters are expressed in SI units: meters, seconds, and meters/second.
    Each row in the returned list is one simulated measurement.
    """
    launch_angle_radians = math.radians(launch_angle_degrees)

    # Break the initial velocity into horizontal and vertical components.
    velocity_x = initial_speed * math.cos(launch_angle_radians)
    velocity_y = initial_speed * math.sin(launch_angle_radians)

    time = 0.0
    position_x = 0.0
    position_y = 0.0
    measurements = []

    while True:
        speed = math.hypot(velocity_x, velocity_y)
        measurements.append(
            {
                "time_s": time,
                "x_m": position_x,
                "y_m": position_y,
                "vx_m_per_s": velocity_x,
                "vy_m_per_s": velocity_y,
                "speed_m_per_s": speed,
            }
        )

        # Gravity produces no horizontal acceleration in this baseline model.
        acceleration_x = 0.0
        acceleration_y = -GRAVITY

        # Euler's method: update velocity, then use it to update position.
        velocity_x += acceleration_x * time_step
        velocity_y += acceleration_y * time_step
        position_x += velocity_x * time_step
        position_y += velocity_y * time_step
        time += time_step

        # Stop once the ball has passed the ground after launch.
        if position_y < 0.0:
            break

    return measurements


def summarize_trajectory(data):
    """Calculate the measurements we will later compare across models."""
    final_row = data[-1]
    maximum_height = max(row["y_m"] for row in data)
    return {
        "range_m": final_row["x_m"],
        "flight_time_s": final_row["time_s"],
        "maximum_height_m": maximum_height,
    }


def save_plot(data, plot_path):
    """Save a trajectory plot from the generated data."""
    plt.figure(figsize=(9, 5))
    plt.plot(data["x_m"], data["y_m"], color="royalblue", linewidth=2)
    plt.title("Baseball Trajectory: Gravity Only")
    plt.xlabel("Horizontal position (m)")
    plt.ylabel("Vertical position (m)")
    plt.axhline(0, color="black", linewidth=0.8)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(plot_path, dpi=150)
    plt.close()


def main():
    """Generate data, save it, make a plot, and print a short analysis."""
    data_directory = Path("data")
    plot_directory = Path("plots")
    data_directory.mkdir(exist_ok=True)
    plot_directory.mkdir(exist_ok=True)

    measurements = simulate_projectile(
        INITIAL_SPEED, LAUNCH_ANGLE_DEGREES, TIME_STEP
    )
    data = pd.DataFrame(measurements)
    summary = summarize_trajectory(measurements)

    csv_path = data_directory / "baseline_trajectory.csv"
    plot_path = plot_directory / "baseline_trajectory.png"
    data.to_csv(csv_path, index=False)
    save_plot(data, plot_path)

    print("Gravity-only baseline complete")
    print(f"Range: {summary['range_m']:.2f} m")
    print(f"Maximum height: {summary['maximum_height_m']:.2f} m")
    print(f"Flight time: {summary['flight_time_s']:.2f} s")
    print(f"Generated data: {csv_path}")
    print(f"Plot: {plot_path}")


if __name__ == "__main__":
    main()
