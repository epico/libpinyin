t9_mapping = {
    '2': 'abc',
    '3': 'def',
    '4': 'ghi',
    '5': 'jkl',
    '6': 'mno',
    '7': 'pqrs',
    '8': 'tuv',
    '9': 'wxyz'
}

# Reverse mapping for convenience
char_to_t9 = {}
for digit, chars in t9_mapping.items():
    for char in chars:
        char_to_t9[char] = digit

def get_t9_number(pinyin: str) -> str:
    """Converts a pinyin string to its T9 number representation."""
    return ''.join(char_to_t9.get(c, c) for c in pinyin.lower() if c.isalpha())

#print (char_to_t9)

import fullpinyin

T9_TO_PINYIN = {}
for pinyin in fullpinyin.PINYIN_DICT.keys():
    t9_num = get_t9_number(pinyin)
    if t9_num not in T9_TO_PINYIN:
        T9_TO_PINYIN[t9_num] = []
    T9_TO_PINYIN[t9_num].append(pinyin)

for k in T9_TO_PINYIN:
    T9_TO_PINYIN[k].sort()
