"""Shared helpers for the MoneyPuck analysis notebooks."""

from pathlib import Path
from typing import NamedTuple, Optional

from matplotlib.path import Path as MplPath
from matplotlib.patches import Arc, Circle, PathPatch, Rectangle, Wedge
import pandas as pd


FT = 0.3048
LENGTH = 100 * FT
WIDTH = 85 * FT
GOAL_X = 89 * FT


class ProjectPaths(NamedTuple):
    root: Path
    data: Path
    output: Path


def get_project_paths() -> ProjectPaths:
    """Resolve project folders relative to the project, not the notebook CWD."""
    root = Path(__file__).resolve().parents[2]
    data_candidates = (root / "dataset", root / "datasets")
    data = next(
        (
            candidate
            for candidate in data_candidates
            if (candidate / "shots_2025.csv").is_file()
        ),
        None,
    )
    if data is None:
        data = next(
            (candidate for candidate in data_candidates if candidate.is_dir()),
            data_candidates[0],
        )

    output = root / "notebooks" / "models"
    output.mkdir(parents=True, exist_ok=True)
    return ProjectPaths(root=root, data=data, output=output)


def load_shots(paths: Optional[ProjectPaths] = None) -> pd.DataFrame:
    """Load shots_2025.csv, supporting both historical data-folder spellings."""
    paths = paths or get_project_paths()
    csv_path = paths.data / "shots_2025.csv"
    if not csv_path.is_file():
        candidates = (paths.root / "dataset", paths.root / "datasets")
        checked = ", ".join(str(candidate / "shots_2025.csv") for candidate in candidates)
        raise FileNotFoundError(f"shots_2025.csv introuvable. Chemins vérifiés : {checked}")

    print(f"ROOT: {paths.root}")
    print(f"CSV chargé : {csv_path}")
    return pd.read_csv(csv_path, low_memory=False)


def convert_feet_to_meters(feet: float) -> float:
    return feet * FT
    
def draw_rink(ax):

    half_width = WIDTH / 2
    radius = 28 * FT

    # Contour avec coins arrondis uniquement côté but
    k = 0.5522847498
    x = LENGTH
    y = half_width
    r = radius

    vertices = [
        (0, -y),
        (x-r, -y),
        (x-r+k*r, -y),
        (x, -y+r-k*r),
        (x, -y+r),
        (x, y-r),
        (x, y-r+k*r),
        (x-r+k*r, y),
        (x-r, y),
        (0, y),
        (0, -y)
    ]

    codes = [
        MplPath.MOVETO,
        MplPath.LINETO,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.CURVE4,
        MplPath.LINETO,
        MplPath.CLOSEPOLY
    ]

    rink = PathPatch(
        MplPath(vertices, codes),
        facecolor="#f5f8fa",
        edgecolor="#333333",
        linewidth=2,
        zorder=1
    )

    ax.add_patch(rink)

    # Ligne rouge centrale
    ax.axvline(
        0, color="red",
        linewidth=2, zorder=3
    )

    # Ligne bleue
    ax.axvline(
        25 * FT, color="blue",
        linewidth=2, zorder=3
    )

    # Ligne de but
    goal_line = ax.axvline(
        GOAL_X, color="red",
        linewidth=1.5, zorder=3
    )

    goal_line.set_clip_path(rink)

    # Demi-cercle central
    ax.add_patch(Arc(
        (0, 0),
        30 * FT,
        30 * FT,
        theta1=-90,
        theta2=90,
        color="blue",
        linewidth=1.5,
        zorder=3
    ))

    # Cercles d'engagement
    for y in [-22 * FT, 22 * FT]:

        ax.add_patch(Circle(
            (69 * FT, y),
            radius=15 * FT,
            fill=False,
            edgecolor="red",
            linewidth=1,
            alpha=0.7,
            zorder=3
        ))

        ax.add_patch(Circle(
            (69 * FT, y),
            radius=0.2,
            color="red",
            zorder=3
        ))

    # Zone du gardien (représentation simplifiée)
    ax.add_patch(Wedge(
        (GOAL_X, 0),
        6 * FT,
        90,
        270,
        facecolor="#b3d9ff",
        edgecolor="red",
        alpha=0.5,
        zorder=3
    ))

    # Cage du but
    ax.add_patch(Rectangle(
        (GOAL_X, -3 * FT),
        4 * FT,
        6 * FT,
        edgecolor="red",
        facecolor="none",
        linewidth=2,
        zorder=4
    ))

    # Mise en forme
    ax.set_xlim(-0.5, LENGTH + 0.5)
    ax.set_ylim(-half_width - 0.5, half_width + 0.5)
    ax.set_aspect("equal")

    ax.set_xlabel("Position longitudinale X (m)")
    ax.set_ylabel("Position transversale Y (m)")

    return rink