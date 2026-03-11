#!/usr/bin/env python3
"""life - Conway's Game of Life simulator. Zero deps."""
import sys, random, time, os

def random_grid(w, h, density=0.3):
    return {(x,y) for x in range(w) for y in range(h) if random.random() < density}

def step(cells):
    neighbors = {}
    for x, y in cells:
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                if dx == 0 and dy == 0: continue
                n = (x+dx, y+dy)
                neighbors[n] = neighbors.get(n, 0) + 1
    new = set()
    for cell, count in neighbors.items():
        if count == 3 or (count == 2 and cell in cells):
            new.add(cell)
    return new

def render(cells, w, h):
    lines = []
    for y in range(h):
        lines.append("".join("█" if (x,y) in cells else " " for x in range(w)))
    return "\n".join(lines)

def main():
    w, h = 40, 20
    gens = 100
    if len(sys.argv) > 1: w = int(sys.argv[1])
    if len(sys.argv) > 2: h = int(sys.argv[2])
    if len(sys.argv) > 3: gens = int(sys.argv[3])
    cells = random_grid(w, h)
    for g in range(gens):
        os.system("clear" if os.name != "nt" else "cls")
        print(f"Generation {g+1} | Alive: {len(cells)}")
        print(render(cells, w, h))
        if not cells: print("Extinct!"); break
        cells = step(cells)
        time.sleep(0.1)

if __name__ == "__main__":
    main()
