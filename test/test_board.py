from board import Board

def test_clear_lines_simple():
    b = Board(columns=4, rows=4)
    for x in range(4):
        b.grid[3][x] = (1,1,1)
    cleared = b.clear_lines()
    assert cleared == 1
    assert all(cell is None for cell in b.grid[0])

if __name__ == '__main__':
    test_clear_lines_simple()
    print('ok')