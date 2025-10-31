import random

free_blocks = list(range(10))
files = {}


def take_blocks(k):
    global free_blocks
    if k > len(free_blocks):
        return None
    chosen = random.sample(free_blocks, k)
    for b in chosen:
        free_blocks.remove(b)
    return chosen


def return_blocks(block_list):
    global free_blocks
    free_blocks.extend(block_list)
    free_blocks = sorted(set(free_blocks))


def create_linked(filename, n):
    if filename in files:
        print(f"[!] File '{filename}' đã tồn tại.")
        return
    if n <= 0:
        print("[!] Số block phải > 0.")
        return
    chosen = take_blocks(n)
    if chosen is None:
        print("[!] Không đủ block trống.")
        return
    files[filename] = {"type": "linked", "blocks": chosen}
    print(f"[OK] Tạo file (Linked) '{filename}' với chuỗi block: {chosen}")


def create_indexed(filename, n):
    if filename in files:
        print(f"[!] File '{filename}' đã tồn tại.")
        return
    if n <= 0:
        print("[!] Số block phải > 0.")
        return
    chosen = take_blocks(n + 1)
    if chosen is None:
        print("[!] Không đủ block trống (cần n+1 cho Indexed).")
        return
    index_block = chosen[0]
    data_blocks = chosen[1:]
    files[filename] = {"type": "indexed", "index": index_block, "data": data_blocks}
    print(
        f"[OK] Tạo file (Indexed) '{filename}' | index={index_block}, data={data_blocks}"
    )


def read_file(filename):
    if filename not in files:
        print(f"[!] Không tìm thấy file '{filename}'.")
        return
    meta = files[filename]
    if meta["type"] == "linked":
        chain = " -> ".join(map(str, meta["blocks"])) + " -> NULL"
        print(f"[READ Linked] {filename}: {chain}")
    else:
        print(f"[READ Indexed] {filename}: index={meta['index']} -> {meta['data']}")


def delete_file(filename):
    if filename not in files:
        print(f"[!] Không tìm thấy file '{filename}'.")
        return
    meta = files.pop(filename)
    if meta["type"] == "linked":
        return_blocks(meta["blocks"])
        print(f"[OK] Xóa file '{filename}' (Linked). Trả lại blocks: {meta['blocks']}")
    else:
        all_blocks = [meta["index"]] + meta["data"]
        return_blocks(all_blocks)
        print(f"[OK] Xóa file '{filename}' (Indexed). Trả lại blocks: {all_blocks}")


def status():
    print("=== STATUS ===")
    print("Free blocks:", sorted(free_blocks))
    if not files:
        print("Files: (trống)")
    else:
        print("Files:")
        for name, meta in files.items():
            if meta["type"] == "linked":
                print(f"  - {name} [Linked]: {meta['blocks']}")
            else:
                print(
                    f"  - {name} [Indexed]: index={meta['index']}, data={meta['data']}"
                )
    print("==============")


def help_menu():
    print(
        """
Lệnh:
  create linked <filename> <n>   - Tạo file theo Linked Allocation với n block dữ liệu
  create indexed <filename> <n>  - Tạo file theo Indexed Allocation (n block dữ liệu + 1 block chỉ mục)
  read <filename>                - Hiển thị chuỗi block của file
  delete <filename>              - Xóa file và trả lại block
  status                         - Xem trạng thái free_blocks và file
  help                           - Trợ giúp
  exit                           - Thoát
"""
    )


def main():
    print("=== File Allocation Simulation ===")
    print(f"free_blocks khởi tạo: {free_blocks}")
    help_menu()
    while True:
        try:
            cmd = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if not cmd:
            continue
        if cmd.lower() == "exit":
            print("Bye!")
            break
        if cmd.lower() == "help":
            help_menu()
            continue
        if cmd.lower() == "status":
            status()
            continue

        parts = cmd.split()
        if len(parts) == 0:
            continue

        if parts[0] == "create" and len(parts) == 4:
            _, method, filename, n = parts
            try:
                n = int(n)
            except ValueError:
                print("[!] n phải là số nguyên.")
                continue
            if method.lower() == "linked":
                create_linked(filename, n)
            elif method.lower() == "indexed":
                create_indexed(filename, n)
            else:
                print("[!] Phương pháp phải là 'linked' hoặc 'indexed'.")
        elif parts[0] == "read" and len(parts) == 2:
            read_file(parts[1])
        elif parts[0] == "delete" and len(parts) == 2:
            delete_file(parts[1])
        else:
            print("[!] Lệnh không hợp lệ. Gõ 'help' để xem hướng dẫn.")


if __name__ == "__main__":
    main()
