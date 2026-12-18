"""Автотесты для ассемблера и интерпретатора УВМ (Вариант 30)."""

from src.assembler import encode_cmd, parse_line


def test_spec_encoding() -> None:
    """Проверяет соответствие байтов тестам из спецификации УВМ."""
    cmd1 = parse_line("R[47] = 352")
    assert list(encode_cmd(cmd1)) == [0x3A, 0x2F, 0x58, 0x00, 0x00]

    cmd2 = parse_line("R[54] = MEM[R[52]]")
    assert list(encode_cmd(cmd2)) == [0xB4, 0xB4, 0x0D]

    cmd3 = parse_line("MEM[R[17]] = R[35]")
    assert list(encode_cmd(cmd3)) == [0xEE, 0xD1, 0x08]
