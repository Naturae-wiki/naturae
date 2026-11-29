# Figures

Every figure is generated from code, so anyone can fix it with a PR.

- The script lives in the same subfolder as the page that uses it, e.g. `figures/mechanics/kinematics/trajectory-displacement.py`.
- It writes an SVG with the same name next to itself (`trajectory-displacement.svg`). Commit the SVG together with the script.
- Python + matplotlib for static plots and diagrams, or hand-written SVG when that is simpler.
- Every matplotlib script loads the shared style, `figures/naturae.mplstyle` (dark ink, transparent background, the site's colours), and saves without a date so the SVG only changes when the figure does:
  ```python
  FIGURES = next(p for p in Path(__file__).resolve().parents if p.name == "figures")
  plt.style.use(FIGURES / "naturae.mplstyle")
  ...
  fig.savefig(Path(__file__).with_suffix(".svg"), metadata={"Date": None})
  ```
  Install with `pip install matplotlib`. The site shows figures on a light panel in both its themes.
- Shorter option: import the shared helpers in `figures/naturae.py`, which load the style and save the SVG for you:
  ```python
  import sys
  from pathlib import Path
  sys.path.insert(0, str(next(p for p in Path(__file__).resolve().parents if p.name == "figures")))
  from naturae import plt, np, INK, RED, BLUE, arrow, bare, save
  ```
- Interactive or animated figures don't belong here: they are lightweight components of the site.
- No images taken from the web: figures must be original and are licensed CC BY-SA 4.0 like the rest of the content.

Reference a figure from a page with a relative path, as a paragraph of its own; the alt text is also shown as the caption (math allowed):

```markdown
![Trajectory and displacement](../../../figures/mechanics/kinematics/trajectory-displacement.svg)
```
