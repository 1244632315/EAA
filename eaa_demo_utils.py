from __future__ import annotations

from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np
from torch_em.util.util import get_random_colors


def resolve_release_root(cwd: Path | None = None) -> Path:
    cwd = Path.cwd().resolve() if cwd is None else Path(cwd).resolve()
    candidates = [
        cwd,
        cwd / "release" / "eaa_v1",
        cwd.parent / "eaa_v1" if cwd.name == "release" else None,
    ]
    for candidate in candidates:
        if candidate is not None and (candidate / "eaa_minimal_demo.ipynb").exists():
            return candidate
    raise RuntimeError("Could not locate the release/eaa_v1 folder from the current working directory.")


def load_rgb_patch(path: str | Path) -> np.ndarray:
    image = cv2.imread(str(path), -1)
    if image is None:
        raise FileNotFoundError(f"Could not read image: {path}")
    if image.ndim != 3 or image.shape[-1] != 3:
        raise ValueError(f"Expected a 3-channel RGB patch, got shape {image.shape}")
    return image.astype(np.float32)


def normalize_rgb_patch(image: np.ndarray, percentiles: tuple[float, float] = (1, 99)) -> np.ndarray:
    channels = []
    for channel in cv2.split(image.astype(np.float32)):
        vmin, vmax = np.percentile(channel, percentiles)
        if vmax <= vmin:
            channels.append(np.zeros_like(channel, dtype=np.float32))
        else:
            normalized = np.clip((channel - vmin) / (vmax - vmin + 1e-8), 0, 1)
            channels.append(normalized.astype(np.float32))
    return np.stack(channels, axis=-1)


def center_point(image: np.ndarray) -> np.ndarray:
    height, width = image.shape[:2]
    return np.array([height // 2, width // 2], dtype=float)


def center_instance_mask(instance_map: np.ndarray) -> tuple[np.ndarray, int]:
    height, width = instance_map.shape
    instance_id = int(instance_map[height // 2, width // 2])
    if instance_id <= 0:
        return np.zeros_like(instance_map, dtype=bool), 0
    return instance_map == instance_id, instance_id


def show_overlay(ax, image: np.ndarray, mask: np.ndarray | None, title: str, point: np.ndarray | None = None) -> None:
    ax.imshow(image)
    if mask is not None:
        ax.imshow(mask.astype(np.uint8), alpha=0.35, cmap="spring")
    if point is not None:
        ax.plot([point[1]], [point[0]], "ro", ms=3)
    ax.set_title(title)
    ax.axis("off")


def show_instance_map(ax, instance_map: np.ndarray, title: str) -> None:
    ax.imshow(instance_map, cmap=get_random_colors(instance_map), interpolation="nearest")
    ax.set_title(title)
    ax.axis("off")


def get_sample_paths(data_dir: Path, sample_names: list[str]) -> list[Path]:
    paths = [data_dir / name for name in sample_names]
    missing = [str(path) for path in paths if not path.exists()]
    if missing:
        raise FileNotFoundError("Missing sample images:\n" + "\n".join(missing))
    return paths


def save_point_result(
    output_path: Path,
    image: np.ndarray,
    point: np.ndarray,
    point_mask: np.ndarray,
    point_score: float,
) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    show_overlay(axes[0], image, None, "Input", point=point)
    show_overlay(axes[1], image, point_mask, f"Point Prompt\nscore={point_score:.3f}", point=point)
    fig.tight_layout()
    fig.savefig(output_path, dpi=220)
    plt.close(fig)


def save_automatic_result(
    output_path: Path,
    image: np.ndarray,
    instance_map: np.ndarray,
    instance_id: int,
) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    show_overlay(axes[0], image, None, "Input", point=None)
    show_instance_map(axes[1], instance_map, f"Instance Map\nN={int(instance_map.max())}, center={instance_id}")
    fig.tight_layout()
    fig.savefig(output_path, dpi=220)
    plt.close(fig)
