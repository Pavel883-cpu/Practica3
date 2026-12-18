"""Интерпретатор УВМ: Этап 3 (модель памяти и базовые операции)."""

import argparse
import xml.etree.ElementTree as etree

OP_LOAD = 58
OP_READ = 180
OP_WRITE = 238


def decode_next(data: bytes, offset: int) -> tuple[dict, int]:
    """Декодирует одну команду УВМ из байтового потока."""
    opcode = data[offset]
    if opcode == OP_LOAD:
        raw = int.from_bytes(data[offset : offset + 5], "little")
        b_val = (raw >> 8) & 0x3F
        c_val = (raw >> 14) & 0x1FFFFF
        return {"A": OP_LOAD, "B": b_val, "C": c_val}, offset + 5

    raw = int.from_bytes(data[offset : offset + 3], "little")
    b_val = (raw >> 8) & 0x3F
    c_val = (raw >> 14) & 0x3F
    return {"A": opcode, "B": b_val, "C": c_val}, offset + 3


def save_xml_dump(
    mem: list[int], start: int, end: int, out_path: str) -> None
)
    """Сохраняет выбранный диапазон ячеек памяти в XML-файл."""
    root = etree.Element("memory")
    for addr in range(start, end + 1):
        cell = etree.SubElement(root, "cell", address=str(addr))
        cell.text = str(mem[addr])
    tree = etree.ElementTree(root)
    etree.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True)


def run_vm(bin_path: str, dump_path: str, mem_range: str) -> None:
    """Выполняет программу на УВМ и сохраняет XML-дамп памяти."""
    with open(bin_path, "rb") as f:
        code = f.read()

    memory = [0] * 1024
    regs = [0] * 64
    offset = 0

    while offset < len(code):
        cmd, offset = decode_next(code, offset)
        a_val, b_val, c_val = cmd["A"], cmd["B"], cmd["C"]
        if a_val == OP_LOAD:
            regs[b_val] = c_val
        elif a_val == OP_READ:
            regs[c_val] = memory[regs[b_val]]
        elif a_val == OP_WRITE:
            memory[regs[b_val]] = regs[c_val]

    start_str, end_str = mem_range.split(":")
    save_xml_dump(memory, int(start_str), int(end_str), dump_path)


def main() -> None:
    """Точка входа CLI интерпретатора."""
    parser = argparse.ArgumentParser(
        description="УВМ Интерпретатор (Вар. 30)"
    )
    parser.add_argument("bin", help="Путь к бинарному файлу")
    parser.add_argument("dump", help="Путь к XML-файлу дампа")
    parser.add_argument("range", help="Диапазон адресов (например 0:15)")
    args = parser.parse_args()
    run_vm(args.bin, args.dump, args.range)


if __name__ == "__main__":
    main()
