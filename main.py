import random
from ast import compare

sudoku = []
# with open("in.txt") as f:
#     for i in range(11):
#         s = f.readline()
#         e = s.split(' ')
#         if len(e) < 3:
#             continue
#         for item in e:
#             for j in range(3):
#                 sudoku.append(int(item[j]))
# print(sudoku)

def read_from_file(file_name, sd):
    with open(file_name) as f:
        for i in range(11):
            s = f.readline()
            e = s.split('|')
            for split_item in e:
                split_item = split_item.strip()
                v = split_item.split(' ')
                if len(v) < 3:
                    continue
                for v_item in v:
                    if v_item == '' or v_item == ' ':
                        continue
                    if v_item == '.':
                        d = 0
                    else:
                        d = int(v_item)
                    sd.append(d)

def print_sudoku(sd):
    for i in range(9):
        for j in range(9):
            print(sd[i*9+j] if sd[i*9+j] != 0 else '.', end=" | " if j % 3 == 2 and j < 8 else ' ')
        print('\n---------------------' if i % 3 == 2 and i < 8 else '')

read_from_file("in_004_master.txt", sudoku)

print_sudoku(sudoku)

def solve_step(sd):
    c = 0
    for k in sd:
        if k == 0:
            c += 1
    return c

print(solve_step(sudoku))

def check_row(rn, sd):
    x = rn * 9
    c1 = 0
    for i1 in range(9):
        if sd[x + i1] == 0:
            c1 += 1
    return c1


print(check_row(0, sudoku))

def check_column(cn, sd):
    c2 = 0
    for i2 in range(cn, 81, 9):
        if sd[i2] == 0:
            c2 += 1
    return c2

print(check_column(2, sudoku))

def check_block(bn, sd):
    d1 = bn // 3
    e1 = bn % 3
    c3 = 0
    for i3 in range(d1 * 3, d1 * 3 + 3):
        for j3 in range(e1 * 3, e1 * 3 + 3):
            if sd[i3 * 9 + j3] == 0:
                c3 += 1
    return c3

print(check_block(2, sudoku))

def solve_one_row(rn, sd):
    print("Solving row", rn)

def solve_one_column(cn, sd):
    print("Solving column", cn)

def solve_one_block(bn, sd):
    print("Solving block", bn)

def solve_sudoku(sd):
    for i4 in range(9):
        if check_row(i4, sd) == 1:
            solve_one_row(i4, sd)
        if check_column(i4, sd) == 1:
            solve_one_column(i4, sd)
        if check_block(i4, sd) == 1:
            solve_one_block(i4, sd)

solve_sudoku(sudoku)

sudoku_allow_digits = [[i + 1 for i in range(9)] for j in range(81)]

print(sudoku_allow_digits)

def find_row(n):
   return n // 9

def find_column(n):
    return n % 9

def find_block(n):
    r = find_row(n) // 3
    c = find_column(n) // 3
    return r * 3 + c

def exclude_digits_row(sd, sad, r, c, k81):
    for i7 in range(9*r, 9*(r+1)):
        if sd[i7] != 0 and sd[i7] in sad[k81]:
            sad[k81].remove(sd[i7])

def exclude_digits_col(sd, sad, c, r, k81):
    for i8 in range(c, 81, 9):
        # print(i8, end=" ")
        if sd[i8] != 0 and sd[i8] in sad[k81]:
            sad[k81].remove(sd[i8])

def block_loop(sd, k81):
    bn = find_block(k81)
    br = bn // 3
    bc = bn % 3
    bb = 27 * br + 3 * bc
    b_arr = []
    for i in range(3):
        for j in range(3):
            g = 9*i + bb + j
            b_arr.append(g)
    return block_loop_var(sd, b_arr)

def block_loop_var(sd, c_arr):
    v_arr = []
    for i in c_arr:
        v_arr.append(sd[i])
    return v_arr

def exclude_digits_blk(sd, sad, k81):
    for item in sad[k81]:
        if item in block_loop(sd, k81):
            sad[k81].remove(item)

def exclude_digits(sd):
    for i6 in range(81):
        if sd[i6] != 0:
            sudoku_allow_digits[i6] = [sd[i6]]
        else:
            exclude_digits_row(sd, sudoku_allow_digits, find_row(i6), find_column(i6), i6)
            exclude_digits_col(sd, sudoku_allow_digits, find_column(i6), find_row(i6), i6)
            exclude_digits_blk(sd, sudoku_allow_digits, i6)
            edr_sad_row(sd, sudoku_allow_digits, i6)

exclude_digits(sudoku)
print(sudoku_allow_digits)

print_sudoku(sudoku)

def compare_cells(sd, sad):
    c = 0
    for i in range(81):
        if sd[i] == 0:
            if len(sad[i]) == 1:
                sd[i] = sad[i][0]
                c =+ 1
    return c

print(compare_cells(sudoku, sudoku_allow_digits))
print_sudoku(sudoku)

def solve_sudoku_2(sd, sad):
    print_sudoku(sd)
    while True:
        exclude_digits(sd)
        c = compare_cells(sd, sad)
        if c == 0:
            break
        print(c)
    print_sudoku(sd)

solve_sudoku_2(sudoku, sudoku_allow_digits)

print(sudoku_allow_digits)