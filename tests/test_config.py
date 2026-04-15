from pathlib import Path

from src.utils.config import build_project_paths, load_config


def test_build_project_paths():
    root = Path("c:/project")
    config = load_config(Path(__file__).resolve().parents[1] / "configs" / "base_config.yaml")
    paths = build_project_paths(root, config)

    assert paths.raw == root / "data" / "raw"
    assert paths.processed == root / "data" / "processed"
    assert paths.curated == root / "data" / "curated"
