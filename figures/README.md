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
- No images taken from the web: figures must be original and are licensed CC BY-SA 4.0 like the rest of the content. The one exception is below.

Reference a figure from a page with a relative path, as a paragraph of its own; the alt text is also shown as the caption (math allowed):

```markdown
![Trajectory and displacement](../../../figures/mechanics/kinematics/trajectory-displacement.svg)
```

## Images from open sources (Medicine)

Anatomy and other Medicine pages may embed an image made by someone else, because many structures can't reasonably be drawn from code. A figure generated from code is still preferred when it can show the same thing.

- **Licences:** public domain, CC0, CC BY (any version), or CC BY-SA 3.0 or 4.0. Nothing NC or ND, and no "free for education" images without a licence. [docs/SOURCES.md](../docs/SOURCES.md#images) lists good sources and ones to avoid. Check the licence on the file's own page: on Wikimedia Commons it varies from file to file.
- **Where:** in the page's folder, like any figure: `figures/anatomy/cardiorespiratory-system/heart-anterior-view.png`.
- **Format:** SVG when the source has one, otherwise PNG (drawings) or JPEG (photographs, scans). At most 1600 px on the longest side and 400 KB; crop to what the page needs.
- **Source file:** next to the image, a YAML file with the same name and `.source.yml` (`heart-anterior-view.source.yml`):
  ```yaml
  source: https://commons.wikimedia.org/wiki/File:<file name>   # the file's own page, not a search
  title: "Heart, anterior view"
  author: Henry Vandyke Carter, in H. Gray, Anatomy of the Human Body (1918)
  licence: public domain                                        # or CC0, CC BY 4.0, CC BY-SA 4.0, ...
  changes: cropped, labels translated to Terminologia Anatomica terms
  ```
- **Credit in the caption:** the alt text, shown as the caption, ends with the author and licence, so the credit is on the page itself:
  ```markdown
  ![Heart, anterior view. H. V. Carter, Gray's Anatomy (1918), public domain](../../../figures/anatomy/cardiorespiratory-system/heart-anterior-view.png)
  ```
- These images keep their own licence. They are not relicensed CC BY-SA 4.0 by being in the repository.
