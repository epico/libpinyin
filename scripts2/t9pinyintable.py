# -*- coding: utf-8 -*-

import os
from t9pinyin import T9_TO_PINYIN

def gen_t9_pinyin_table():
    """Generates the T9_TO_PINYIN array in C code style."""
    entries = []
    keys = sorted(T9_TO_PINYIN.keys(), key=lambda x: (len(x), x))

    # Generate the main table mapping the t9 number string to its corresponding pinyin array
    for t9_num in keys:
        pinyins = T9_TO_PINYIN[t9_num]
        pinyin_strs = ', '.join([f'"{p}"' for p in pinyins]) + ', NULL'
        entries.append(f'    {{"{t9_num}", {{{pinyin_strs}}}}},')

    entries.append('    {NULL, {NULL}}')

    return '\n'.join(entries)

if __name__ == "__main__":
    print(gen_t9_pinyin_table())
