# Tree Reaction Algorithms

A recursive tree-layout algorithm that grew out of an old pygame experiment. That experiment was
a real-time fractal tree growth sim, driven by trigonometric branch angles, and it's still here
(`tree_reaction_simulation.py`). The practical half of it, `tree_layout_algorithm.py`, got pulled
out and used in [PathForge](https://github.com/iz8nzax05/PathForge-) to lay out story nodes.

Instead of aiming for a tidy grid, each branch reacts to its parent's angle and position, so it
spreads, shortens, and varies as it goes deeper. Spacing adjusts automatically as the tree grows,
which is why it ends up looking like an actual tree instead of a typical layout algorithm's
output.

```bash
pip install pygame
python tree_reaction_simulation.py
```

Button 1 triggers instant growth, Button 2 cycles colors, Button 3 slows growth down so you can
watch it branch.

Using the layout algorithm on its own:
```python
from tree_layout_algorithm import TreeLayoutAlgorithm
tree_layout = TreeLayoutAlgorithm(branch_angle=math.radians(35), branch_factor=0.85)
positions = tree_layout.layout_tree(nodes, links)
```

MIT licensed.
