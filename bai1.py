def first_fit(blocks, process):
    for i in range(len(blocks)):
        if blocks[i] >= process:
            blocks[i] -= process
            return i
    return -1


def best_fit(blocks, process):
    best_index = -1
    best_size = float("inf")
    for i in range(len(blocks)):
        if blocks[i] >= process and blocks[i] < best_size:
            best_size = blocks[i]
            best_index = i
    if best_index != -1:
        blocks[best_index] -= process
    return best_index


def worst_fit(blocks, process):
    worst_index = -1
    worst_size = -1
    for i in range(len(blocks)):
        if blocks[i] >= process and blocks[i] > worst_size:
            worst_size = blocks[i]
            worst_index = i
    if worst_index != -1:
        blocks[worst_index] -= process
    return worst_index


free_blocks = [3, 8, 7, 10]
p = int(input("Nhập kích thước tiến trình cần cấp phát: "))

blocks_ff = free_blocks.copy()
blocks_bf = free_blocks.copy()
blocks_wf = free_blocks.copy()

i = first_fit(blocks_ff, p)
print("\nFIRST FIT:")
if i != -1:
    print(f"Tiến trình được cấp vào vùng {i+1}, còn lại:", blocks_ff)
else:
    print("Không cấp phát được!")

i = best_fit(blocks_bf, p)
print("\nBEST FIT:")
if i != -1:
    print(f"Tiến trình được cấp vào vùng {i+1}, còn lại:", blocks_bf)
else:
    print("Không cấp phát được!")

i = worst_fit(blocks_wf, p)
print("\nWORST FIT:")
if i != -1:
    print(f"Tiến trình được cấp vào vùng {i+1}, còn lại:", blocks_wf)
else:
    print("Không cấp phát được!")
