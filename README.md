# Tree Reaction Algorithms

A recursive tree-layout algorithm that grew out of an old pygame experiment — a real-time
fractal tree growth sim driven by trigonometric branch angles. The growth sim's still here
(`tree_reaction_simulation.py`), and the practical layout version
(`tree_layout_algorithm.py`) got pulled out and used in
[PathForge](https://github.com/iz8nzax05/PathForge-) for laying out story nodes.

Each branch reacts to its parent's angle and position instead of aiming for a tidy grid, so the
result looks more like an actual tree than most layout algorithms — branches spread, shorten,
and vary as they go deeper, with spacing that adjusts automatically for bigger trees.

```bash
pip install pygame
python tree_reaction_simulation.py
```

Using the layout algorithm on its own:
```python
from tree_layout_algorithm import TreeLayoutAlgorithm
tree_layout = TreeLayoutAlgorithm(branch_angle=math.radians(35), branch_factor=0.85)
positions = tree_layout.layout_tree(nodes, links)
```

MIT licensed.
