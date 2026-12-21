import os
import subprocess
from pathlib import Path

import kaggle.api

# --- Config ---
USERNAME = "shivang23f20002722"
OUTPUT_DIR = Path("./kaggle-portfolio")

# --- Collect all notebooks (paginated) ---
all_notebooks = []
page = 1
while True:
    batch = kaggle.api.kernels_list(user=USERNAME, page=page)
    if not batch:
        break
    all_notebooks.extend(batch)
    page += 1

print(f"Found {len(all_notebooks)} notebooks")

# --- Download each into its own folder ---
for nb in all_notebooks:
    ref = nb.ref  # e.g. "username/some-slug"
    folder = OUTPUT_DIR / ref.replace("/", "_")
    folder.mkdir(parents=True, exist_ok=True)

    # Pull source .ipynb + metadata
    subprocess.run(
        ["kaggle", "kernels", "pull", ref, "-p", str(folder), "-m"],
        check=True,
    )
    print(f"  ✓ {ref}")

# --- Write top-level README ---
readme_lines = ["# Kaggle Portfolio", "", "| Competition | Link |", "|---|---|"]
for nb in all_notebooks:
    ref = nb.ref
    title = nb.title.replace("|", "\\|")
    url = f"https://www.kaggle.com/code/{ref}"
    readme_lines.append(f"| {title} | [Notebook]({url}) |")

(OUTPUT_DIR / "README.md").write_text("\n".join(readme_lines))

# --- Per-notebook README stubs ---
for nb in all_notebooks:
    folder = OUTPUT_DIR / nb.ref.replace("/", "_")
    stub = folder / "README.md"
    if not stub.exists():
        stub.write_text(
            f"# {nb.title}\n\n"
            f"- **Kaggle:** https://www.kaggle.com/code/{nb.ref}\n"
            f"- **Approach:** *(fill in)*\n"
            f"- **Result:** *(fill in)*\n"
            f"- **Limitation:** *(fill in)*\n"
        )

print(f"Done → {OUTPUT_DIR.resolve()}")
print("Next: cd kaggle-portfolio && git init && git add . && git commit")   