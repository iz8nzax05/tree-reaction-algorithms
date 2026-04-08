# Tree Reaction Algorithms

A collection of novel recursive tree algorithms for hierarchical data visualization and real-time tree growth simulation. These algorithms create natural-looking trees using trigonometric positioning and natural growth patterns.

---

## What's Included

### 1. `tree_layout_algorithm.py` — Practical Tree Layout
A production-ready algorithm for positioning nodes in hierarchical structures, used in PathForge.

### 2. `tree_reaction_simulation.py` — Real-time Tree Growth Simulation
The original pygame-based fractal tree growth simulation that inspired the layout algorithm.

### 3. `tree reaction.py` — Original Discovery File
The archived development file where the algorithm was first found.

---

## The Story Behind These Algorithms

These algorithms were discovered in an archived development file that contained a nice solution. The original `tree reaction.py` was a real-time fractal tree growth simulation using pygame. The layout algorithm was later adapted from this simulation for practical use in the PathForge interactive story creation tool.

---

## Tree Reaction Simulation

The simulation demonstrates the core concepts in real-time:

- **Animated Growth** — watch trees grow organically over time
- **Recursive Branching** — each branch spawns 2–3 children with natural angles
- **Performance Optimization** — uses static rendering for fully grown branches
- **Visual Effects** — color gradients and thickness variations based on depth
- **Interactive Controls** — multiple growth modes and color options

```bash
python tree_reaction_simulation.py
```

Interactive features:
- Button 1: Instant tree growth
- Button 2: Color cycling
- Button 3: Slow growth mode

---

## Tree Layout Algorithm

### What makes this algorithm unique?

Unlike traditional tree layout algorithms that focus on compactness and tidiness, this algorithm creates natural-looking trees that mimic biological growth patterns. It's based on a tree reaction concept where each branch reacts to its parent's position and angle.

### Key innovations

1. **Trigonometric Positioning** — uses `math.cos` and `math.sin` for natural branch angles
2. **Recursive Branch Placement** — each branch calculates its position based on parent's angle
3. **Dynamic Scaling** — automatically adjusts spacing based on tree size
4. **Length Decay** — branches get shorter as they grow, creating natural tree shapes
5. **Configurable Spread** — 35-degree branch spread creates realistic tree structures

### Comparison with other algorithms

| Algorithm | Focus | Method | Result |
|---|---|---|---|
| Reingold-Tilford | Tidiness | Horizontal alignment | Rigid, grid-like |
| Walker's Algorithm | Compactness | Width calculations | Professional but stiff |
| Tree Reaction | Natural Growth | Trigonometric positioning | Organic, tree-like |

---

## Usage

```python
from tree_layout_algorithm import TreeLayoutAlgorithm
import math

tree_layout = TreeLayoutAlgorithm(
    branch_angle=math.radians(35),
    branch_factor=0.85,
    min_branch_length=30.0,
    max_depth=10000
)

nodes = {
    '1': {'name': 'Root'},
    '2': {'name': 'Child 1'},
    '3': {'name': 'Child 2'},
}

links = [
    {'from': '1', 'to': '2'},
    {'from': '1', 'to': '3'},
]

positions = tree_layout.layout_tree(nodes, links)
for node_id, (x, y) in positions.items():
    print(f"Node {node_id}: ({x:.1f}, {y:.1f})")
```

---

## Algorithm Details

### Core concept: Tree Reaction

Each branch reacts to its parent's position and angle:

```python
if num_branches == 1:
    delta = 0
else:
    spread = branch_angle * 2
    delta = (i / (num_branches - 1)) * spread - spread / 2

child_angle = angle + delta
end_x = start_x + length * math.cos(child_angle)
end_y = start_y + length * math.sin(child_angle)
```

### Dynamic scaling

The algorithm automatically adjusts parameters based on tree size:

- 10 nodes or less: base length 100, spacing 60
- 11–30 nodes: base length 120, spacing 80
- 31–60 nodes: base length 150, spacing 100
- 60+ nodes: base length 180, spacing 120

### Length decay

Each level gets shorter branches with random variation:

```python
new_length = length * random.uniform(0.8, branch_factor)
```

---

## Configuration

| Parameter | Default | Description |
|---|---|---|
| `branch_angle` | 35° | Maximum spread angle for branches |
| `branch_factor` | 0.85 | Length scaling factor for child branches |
| `min_branch_length` | 30.0 | Minimum length before stopping |
| `max_depth` | 10000 | Maximum recursion depth |

---

## Running it

```bash
pip install pygame
python tree_reaction_simulation.py
# or
python example.py
```

---

## License

MIT License

## Acknowledgments

Originally made as part of the PathForge interactive story creation tool. The algorithm was refined from a pygame-based fractal tree growth simulation into a practical layout algorithm for hierarchical data visualization.
