from pathlib import Path

folders = [
    "data/raw/aws",
    "data/raw/azure",
    "data/parquet",
    "src",
    "sql",
    "tests",
    "docs"
]

for folder in folders:
    path = Path(folder)
    path.mkdir(parents=True, exist_ok=True)

    placeholder = path / ".gitkeep"
    placeholder.touch(exist_ok=True)

print("Project folders created successfully!")