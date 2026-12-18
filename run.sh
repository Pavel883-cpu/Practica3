#!/bin/bash
python3 src/assembler.py examples/copy_array.asm program.bin --test
python3 src/interpreter.py program.bin dump.xml 0:15
