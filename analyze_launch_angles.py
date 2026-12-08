"""Find the launch angle that gives a baseball the greatest range.

For every whole-number launch angle from 10 to 80 degrees, this program runs
both the gravity-only and air-resistance simulations. The resulting summary
data are saved as a CSV and plotted for analysis.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from simulate_baseline import simulate_projectile
from simulate_with_drag import simulate_projectile_with_drag, summarize_trajectory


INITIAL_SPEED = 40.0  # m/s
TIME_STEP = 0.01  # s
ANGLES_DEGREES = range(10, 81)  # 10, 11, ..., 80 degrees


def generate_angle_data():
    """Run both physics models once for every launch angle."""
    results = []

    for angle in ANGLES_DEGREES:
        baseline_data = simulate_projectile(INITIAL_SPEED, angle, TIME_STEP)
        drag_data = simulate_projectile_with_drag(INITIAL_SPEED, angle, TIME_STEP)

        baseline_summary = summarize_trajectory(baseline_data)
        drag_summary = summarize_trajectory(drag_data)

        # One row combines the two models for a single experimental condition.
        results.append(
            {
                "launch_angle_degrees": angle,
                "baseline_range_m": baseline_summary["range_m"],
                "drag_range_m": drag_summary["range_m"],
                "baseline_maximum_height_m": baseline_summary["maximum_height_m"],
                "drag_maximum_height_m": drag_summary["maximum_height_m"],
                "baseline_flight_time_s": baseline_summary["flight_time_s"],
                "drag_flight_time_s": drag_summary["flight_time_s"],
            }
        )

    return pd.DataFrame(results)


def save_range_plot(results, plot_path):
    """Save range-versus-angle curves for the two models."""
    plt.figure(figsize=(9, 5))
    plt.plot(
        results["launch_angle_degrees"],
        results["baseline_range_m"],
        label="Gravity only",
        color="gray",
        linestyle="--",
    )
    plt.plot(
        results["launch_angle_degrees"],
        results["drag_range_m"],
        label="Gravity and air resistance",
        color="firebrick",
        linewidth=2,
    )
    plt.title("Baseball Range as a Function of Launch Angle")
    plt.xlabel("Launch angle (degrees)")
    plt.ylabel("Range (m)")
    plt.xticks(range(10, 81, 10))
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(plot_path, dpi=150)
    plt.close()


def main():
    """Generate angle-sweep data, save it, graph it, and report the optimum."""
    data_directory = Path("data")
    plot_directory = Path("plots")
    data_directory.mkdir(exist_ok=True)
    plot_directory.mkdir(exist_ok=True)

    results = generate_angle_data()
    csv_path = data_directory / "launch_angle_analysis.csv"
    plot_path = plot_directory / "range_vs_launch_angle.png"
    results.to_csv(csv_path, index=False)
    save_range_plot(results, plot_path)

    best_baseline = results.loc[results["baseline_range_m"].idxmax()]
    best_drag = results.loc[results["drag_range_m"].idxmax()]

    print("Launch-angle analysis complete")
    print(
        "Best gravity-only angle: "
        f"{best_baseline['launch_angle_degrees']:.0f} degrees "
        f"({best_baseline['baseline_range_m']:.2f} m)"
    )
    print(
        "Best angle with air resistance: "
        f"{best_drag['launch_angle_degrees']:.0f} degrees "
        f"({best_drag['drag_range_m']:.2f} m)"
    )
    print(f"Generated data: {csv_path}")
    print(f"Plot: {plot_path}")


if __name__ == "__main__":
    main()
