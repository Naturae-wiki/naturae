# Figures

Every figure is generated from code, so anyone can fix it with a PR.

- The script lives in the same subfolder as the page that uses it, e.g. `figures/mechanics/kinematics/trajectory-displacement.py`.
- It writes an SVG with the same name next to itself (`trajectory-displacement.svg`). Commit the SVG together with the script.
- Python + matplotlib for static plots and diagrams, or hand-written SVG when that is simpler.
- Interactive or animated figures don't belong here: they are lightweight components of the site.
- No images taken from the web: figures must be original and are licensed CC BY-SA 4.0 like the rest of the content.

Reference a figure from a page with a relative path:

```markdown
![Trajectory and displacement](../../../figures/mechanics/kinematics/trajectory-displacement.svg)
```
