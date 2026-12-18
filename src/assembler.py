"""Ассемблер УВМ: Этап 2 (формирование машинного кода)."""

import argparse
import re

OP_LOAD = 58
OP_READ = 180
OP_WRITE = 238


def parse_line(line: str) -> dict | None:
    """Разбирает строку алгебраического ассемблера в словарь полей."""
    clean = line.split("#", 1)[0].strip()
    if not clean:
        return None

    m_load = re.fullmatch(r"R\[(\d+)\]\s*=\s*(\d+)", clean)
    if m_load:
        b_val, c_val = int(m_load.group(1)), int(m_load.group(2))
        return {"A": OP_LOAD, "B": b_val, "C": c_val}

    m_read = re.fullmatch(r"R\[(\d+)\]\s*=\s*MEM\[R\[(\d+)\]\]", clean)
    if m_read:
        c_val, b_val = int(m_read.group(1)), int(m_read.group(2))
        return {"A": OP_READ, "B": b_val, "C": c_val}

    m_write = re.fullmatch(r"MEM\[R\[(\d+)\]\]\s*=\s*R\[(\d+)\]", clean)
    if m_write:
        b_val, c_val = int(m_write.group(1)), int(m_write.group(2))
        return {"A": OP_WRITE, "B": b_val, "C": c_val}

    raise ValueError(f"Ошибка синтаксиса: {clean}")


def encode_cmd(cmd: dict) -> bytes:
    """Преобразует команду из промежуточного вида в машинный код."""
    val = cmd["A"] | (cmd["B"] << 8) | (cmd["C"] << 14)
    size = 5 if cmd["A"] == OP_LOAD else 3
    return val.to_bytes(size, byteorder="little")


def assemble_file(src_path: str, bin_path: str, test_mode: bool) -> None:
    """Сохраняет машинный код в бинарный файл и выводит его размер."""
    with open(src_path, "r", encoding="utf-8") as f:
        ir_list = [c for line in f if (c := parse_line(line)) is not None]

    binary = b"".join(encode_cmd(c) for c in ir_list)
    with open(bin_path, "wb") as f:
        f.write(binary)

    print(f"Размер двоичного файла: {len(binary)} байт")
    if test_mode:
        for cmd in ir_list:
            hex_bytes = ", ".join(f"0x{b:02X}" for b in encode_cmd(cmd))
            print(hex_bytes)


def main() -> None:
    """Точка входа CLI ассемблера."""
    parser = argparse.ArgumentParser(description="УВМ Ассемблер (Этап 2)")
    parser.add_argument("src", help="Путь к исходному файлу")
    parser.add_argument("out", help="Путь к двоичному файлу")
    parser.add_argument(
        "--test", action="store_true", help="Режим теста"
    )
    args = parser.parse_args()
    assemble_file(args.src, args.out, args.test)


if __name__ == "__main__":
    main()
