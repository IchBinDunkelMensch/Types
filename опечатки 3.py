import random

KEYBOARD = [
    ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
    ["й", "ц", "у", "к", "е", "н", "г", "ш", "щ", "з", "х"],
    ["ф", "ы", "в", "а", "п", "р", "о", "л", "д", "ж", "э"],
    ["SHIFT", "я", "ч", "с", "м", "и", "т", "ь", "б", "ю", "BS"]
]

PUNCT_SEQ = ["!", ".", ",", "?"]

def get_typo_char_logic(char, use_case_typo, use_punct_typo):
    is_upper = char.isupper()
    c_low = char.lower()

    if use_punct_typo and c_low in PUNCT_SEQ:
        idx = PUNCT_SEQ.index(c_low)
        possible = []
        if idx > 0: possible.append(PUNCT_SEQ[idx-1])
        if idx < len(PUNCT_SEQ) - 1: possible.append(PUNCT_SEQ[idx+1])
        return random.choice(possible) if possible else char

    r_idx, col_idx = -1, -1
    for r, row in enumerate(KEYBOARD):
        if c_low in row:
            r_idx, col_idx = r, row.index(c_low)
            break
   
    if r_idx == -1:
        return char

    neighs = []
    weights = []
    offsets = [
        (0, -1, 40), (0, 1, 40),
        (-1, 0, 20), (1, 0, 20),
        (-1, -1, 5), (-1, 1, 5),
        (1, -1, 5), (1, 1, 5)
    ]

    for dr, dc, w in offsets:
        nr, nc = r_idx + dr, col_idx + dc
        if 0 <= nr < len(KEYBOARD) and 0 <= nc < len(KEYBOARD[nr]):
            val = KEYBOARD[nr][nc]
            if val == "SHIFT" and not use_case_typo:
                continue
            if val == "BS":
                continue
            neighs.append(val)
            weights.append(w)
           
    if not neighs:
        return char

    res = random.choices(neighs, weights=weights, k=1)[0]
   
    if res == "SHIFT":
        return "SHIFT_ACTION"
   
    return res.upper() if is_upper else res

def apply_full_logic(text, total_pct, use_case, use_punct, use_skip, skip_pct):
    final_text = []
    shift_next = False
   
    for char in text:
        if char == " ":
            final_text.append(char)
            continue

        if random.random() * 100 < total_pct:
            if use_skip and random.random() * 100 < skip_pct:
                continue

            action = get_typo_char_logic(char, use_case, use_punct)
           
            if action == "SHIFT_ACTION":
                shift_next = True
                continue
            else:
                current_char = action
        else:
            current_char = char

        if shift_next:
            if current_char.isupper():
                current_char = current_char.lower()
            else:
                current_char = current_char.upper()
            shift_next = False
           
        final_text.append(current_char)
       
    return "".join(final_text)

def check_bool(val):
    val = val.lower()
    if val in ["y", "+"]: return True
    if val in ["n", "-"]: return False
    return None

if __name__ == "__main__":
    t_input = input("Текст: ")
   
    try:
        p_main = float(input("Общий % опечаток: "))
        if not (0 <= p_main <= 100): raise ValueError
       
        c_flag = check_bool(input("Менять регистр (y/+ или n/-): "))
        if c_flag is None: raise ValueError
       
        p_flag = check_bool(input("Менять знаки (y/+ или n/-): "))
        if p_flag is None: raise ValueError
       
        s_flag = check_bool(input("Пропускать символы (y/+ или n/-): "))
        if s_flag is None: raise ValueError
       
        p_skip = 0.0
        if s_flag:
            p_skip = float(input("% пропусков (внутри опечаток): "))
            if not (0 <= p_skip <= 100): raise ValueError
           
        print("\nРезультат:")
        print(apply_full_logic(t_input, p_main, c_flag, p_flag, s_flag, p_skip))
       
    except ValueError:
        print("Ошибка: введены некорректные данные или число вне диапазона 0-100.")
