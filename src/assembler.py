"""Ассемблер УВМ: Этап 1 (промежуточное представление)."""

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


def main() -> None:
    """Точка входа CLI для Этапа 1."""
    parser = argparse.ArgumentParser(description="УВМ Ассемблер (Этап 1)")
    parser.add_argument("src", help="Путь к исходному файлу")
    parser.add_argument("out", help="Путь к выходному файлу")
    parser.add_argument(
        "--test", action="store_true", help="Режим теста"
    )
    args = parser.parse_args()

    with open(args.src, "r", encoding="utf-8") as f:
        ir_list = [c for line in f if (c := parse_line(line)) is not None]

    if args.test:
        for item in ir_list:
            print(f"A={item['A']}, B={item['B']}, C={item['C']}")


if __name__ == "__main__":
    main()
