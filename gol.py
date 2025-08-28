from typing import List

Grid = List[List[int]]

def count_live_neighbors(grid: Grid, row: int, col: int) -> int:
    size = len(grid)
    live_count = 0

    for row_offset in (-1, 0, 1):
        for col_offset in (-1, 0, 1):
            if row_offset == 0 and col_offset == 0:
                continue  
            neighbor_row = row + row_offset
            neighbor_col = col + col_offset

            if 0 <= neighbor_row <size and 0 <=neighbor_col < size:
                 live_count += grid[neighbor_row][neighbor_col]
    return live_count

def next_generation(grid: Grid)-> Grid:
    size = len(grid)
    new_grid = [[0]*size for int in range(size)]

    for row in range(size):
        for col in range(size):
            live_neighbors = count_live_neighbors(grid, row, col)
            if grid[row][col] == 1:  
                if live_neighbors < 2 or live_neighbors > 3:
                    new_grid[row][col] = 0  
                else:
                    new_grid[row][col] = 1  
            else:  
                if live_neighbors == 3:
                    new_grid[row][col] = 1 
    return new_grid

def print_grid(grid: Grid):
    for row in grid:
         print(" ".join(str(cell) for cell in row))
    print()

def run_simulation(initial_grid: Grid, generations: int = 10):
    grid = [row[:] for row in initial_grid]
    for generation in range(generations + 1):
        print(f"Generation {generation}:")
        print_grid(grid)
        if generation <  generations:
            grid = next_generation(grid)


blinker = [
    [0,0,0,0,0],
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,0,0],
    [0,0,0,0,0],
]

glider = [
    [0,1,0,0,0],
    [0,0,1,0,0],
    [1,1,1,0,0],
    [0,0,0,0,0],
    [0,0,0,0,0],
]

random_grid = [
    [1,0,0,1,0],
    [0,0,0,1,0],
    [1,0,1,0,0],
    [0,0,1,0,0],
    [0,0,0,1,0],
]


run_simulation(random_grid, generations=10)
run_simulation(blinker, generations=10)
run_simulation(glider, generations=10)
