#!/usr/bin/env python3
"""Classical Ciphers Toolkit — introductory IT lab edition.
Run: python classical_ciphers_toolkit.py (or python3 on macOS/Linux).
Python 3.8+; standard library only. No NumPy or pip installation required.
Use the official assignment for graded requirements. Educational use only.
"""
from collections import Counter
from string import ascii_letters as ASCII_LETTERS
import hashlib
import re

VERSION = "2.0"


def _require_key(key):
    if not re.fullmatch(r"[A-Za-z]+", key):
        raise ValueError("Use a nonempty keyword containing only A-Z letters, e.g. KEY.")

def mod_inverse(a, m=26):
    """Modular inverse via Extended Euclidean Algorithm."""
    a %= m
    if a == 0:
        raise ValueError(f"No modular inverse for a={a} under mod {m}")
    t, new_t = 0, 1
    r, new_r = m, a
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if r != 1:
        raise ValueError(f"No modular inverse for a={a} under mod {m}")
    return t % m

def caesar_cipher(text, step, mode="encrypt"):
    U, L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'
    out = []
    if mode == "decrypt":
        step = -step
    for ch in text:
        if ch in U:
            out.append(U[(U.index(ch) + step) % 26])
        elif ch in L:
            out.append(L[(L.index(ch) + step) % 26])
        else:
            out.append(ch)
    return ''.join(out)

def brute_force_caesar(cipher_text):
    return [(step, caesar_cipher(cipher_text, step, mode="decrypt"))
            for step in range(1, 26)]

_EN_FREQ = {
    'a':8.12,'b':1.49,'c':2.71,'d':4.32,'e':12.02,'f':2.30,'g':2.03,'h':5.92,
    'i':7.31,'j':0.10,'k':0.69,'l':3.98,'m':2.61,'n':6.95,'o':7.68,'p':1.82,
    'q':0.11,'r':6.02,'s':6.28,'t':9.10,'u':2.88,'v':1.11,'w':2.09,'x':0.17,
    'y':2.11,'z':0.07
}

def atbash_cipher(text):
    U, L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'
    trans = {}
    for i in range(26):
        trans[U[i]] = U[25 - i]
        trans[L[i]] = L[25 - i]
    return ''.join(trans.get(ch, ch) for ch in text)

def affine_encrypt(text, a, b):
    mod_inverse(a, 26)  # reject keys that cannot be decrypted
    U, L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'
    out = []
    for ch in text:
        if ch in U:
            out.append(U[(a * U.index(ch) + b) % 26])
        elif ch in L:
            out.append(L[(a * L.index(ch) + b) % 26])
        else:
            out.append(ch)
    return ''.join(out)

def affine_decrypt(text, a, b):
    U, L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'
    out = []
    inv_a = mod_inverse(a, 26)
    for ch in text:
        if ch in U:
            out.append(U[(inv_a * (U.index(ch) - b)) % 26])
        elif ch in L:
            out.append(L[(inv_a * (L.index(ch) - b)) % 26])
        else:
            out.append(ch)
    return ''.join(out)

def vigenere_encrypt(text, key):
    _require_key(key)
    U, L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'
    out, key_nums, ki = [], [U.index(k.upper()) for k in key if k in ASCII_LETTERS], 0
    if not key_nums:
        raise ValueError("Keyword must include letters A-Z.")
    for ch in text:
        if ch in U:
            shift = key_nums[ki % len(key_nums)]
            out.append(U[(U.index(ch) + shift) % 26]); ki += 1
        elif ch in L:
            shift = key_nums[ki % len(key_nums)]
            out.append(L[(L.index(ch) + shift) % 26]); ki += 1
        else:
            out.append(ch)
    return ''.join(out)

def vigenere_decrypt(text, key):
    _require_key(key)
    U, L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'
    out, key_nums, ki = [], [U.index(k.upper()) for k in key if k in ASCII_LETTERS], 0
    if not key_nums:
        raise ValueError("Keyword must include letters A-Z.")
    for ch in text:
        if ch in U:
            shift = key_nums[ki % len(key_nums)]
            out.append(U[(U.index(ch) - shift) % 26]); ki += 1
        elif ch in L:
            shift = key_nums[ki % len(key_nums)]
            out.append(L[(L.index(ch) - shift) % 26]); ki += 1
        else:
            out.append(ch)
    return ''.join(out)

def rail_fence_encrypt(text, rails):
    if rails < 2 or not text:
        return text
    fence = [[] for _ in range(rails)]
    rail, direction = 0, 1
    for ch in text:
        fence[rail].append(ch)
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1
    return ''.join(''.join(row) for row in fence)

def rail_fence_decrypt(cipher, rails):
    if rails < 2 or not cipher:
        return cipher
    pattern = list(range(rails)) + list(range(rails - 2, 0, -1))
    idxs = [pattern[i % len(pattern)] for i in range(len(cipher))]
    counts = [idxs.count(r) for r in range(rails)]
    rails_str, pos = [], 0
    for count in counts:
        rails_str.append(list(cipher[pos:pos+count]))
        pos += count
    out, rail_pos = [], [0]*rails
    for r in idxs:
        out.append(rails_str[r][rail_pos[r]])
        rail_pos[r] += 1
    return ''.join(out)

def _keyword_order(keyword):
    pairs = [(ch, i) for i, ch in enumerate(keyword)]
    pairs.sort(key=lambda x: (x[0], x[1]))  # stable: letter then original index
    return [idx for _, idx in pairs]

def _letters_only_upper(s):
    return re.sub(r'[^A-Z]', '', s.upper()).replace("J","I")

def generate_playfair_matrix(key):
    key = _letters_only_upper(key)
    seen, matrix = "", []
    for ch in key + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in seen:
            seen += ch
            matrix.append(ch)
    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, ch):
    for r, row in enumerate(matrix):
        if ch in row:
            return r, row.index(ch)
    return None

def char_to_num(ch): return ord(ch.upper()) - ord('A')

def num_to_char(n):  return chr(n % 26 + ord('A'))

def autokey_encrypt(text, key):
    _require_key(key)
    U = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    text = re.sub(r'[^A-Za-z]', '', text).upper()
    key_stream = re.sub(r'[^A-Za-z]', '', key).upper() + text
    out, ki = "", 0
    for ch in text:
        shift = U.index(key_stream[ki])
        out += U[(U.index(ch) + shift) % 26]
        ki += 1
    return out

def autokey_decrypt(cipher, key):
    _require_key(key)
    U = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    cipher = re.sub(r'[^A-Za-z]', '', cipher).upper()
    out, ki = "", 0
    key_stream = re.sub(r'[^A-Za-z]', '', key).upper()
    for ch in cipher:
        shift = U.index(key_stream[ki])
        plain = (U.index(ch) - shift) % 26
        plain_ch = U[plain]
        out += plain_ch
        key_stream += plain_ch
        ki += 1
    return out

def beaufort_cipher(text, key):
    _require_key(key)
    U = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    text = re.sub(r'[^A-Za-z]', '', text).upper()
    key_nums = [U.index(k.upper()) for k in key if k in ASCII_LETTERS]
    if not key_nums:
        raise ValueError("Keyword must include letters A-Z.")
    out, ki = "", 0
    for ch in text:
        shift = key_nums[ki % len(key_nums)]
        out += U[(shift - U.index(ch)) % 26]
        ki += 1
    return out

def hybrid_encrypt(plain_text, step):
    return atbash_cipher(caesar_cipher(plain_text, step, "encrypt"))

def hybrid_decrypt(cipher_text, step):
    return caesar_cipher(atbash_cipher(cipher_text), step, "decrypt")

# Validation and algorithms with explicit formatting rules.
def _chi2_score(text):
    letters = [c.lower() for c in text if c in ASCII_LETTERS]
    if not letters:
        return float('inf')
    counts = Counter(letters)
    return sum((counts[c] - f * len(letters) / 100)**2 /
               (f * len(letters) / 100) for c, f in _EN_FREQ.items())


def auto_decrypt_caesar(cipher_text):
    if not any(c in ASCII_LETTERS for c in cipher_text):
        raise ValueError('Enter ciphertext containing English letters A-Z.')
    return min(brute_force_caesar(cipher_text), key=lambda pair: _chi2_score(pair[1]))


def columnar_encrypt(text, keyword):
    _require_key(keyword)
    text = text.replace(' ', '')
    cols = len(keyword)
    padded = text.ljust((len(text) + cols - 1) // cols * cols, 'X')
    return ''.join(padded[col::cols] for col in _keyword_order(keyword))


def columnar_decrypt(cipher, keyword):
    _require_key(keyword)
    cols = len(keyword)
    if len(cipher) % cols:
        raise ValueError('Ciphertext length must be a multiple of keyword length. Copy the complete ciphertext.')
    rows = len(cipher) // cols
    columns = [''] * cols
    for i, col in enumerate(_keyword_order(keyword)):
        columns[col] = cipher[i*rows:(i+1)*rows]
    # Preserve all X characters: padding cannot be distinguished from real Xs.
    return ''.join(columns[c][r] for r in range(rows) for c in range(cols))


def format_playfair_text(text):
    text = _letters_only_upper(text)
    result, i = [], 0
    while i < len(text):
        a = text[i]
        filler = 'Q' if a == 'X' else 'X'
        if i+1 == len(text) or text[i+1] == a:
            result.extend((a, filler))
            i += 1
        else:
            result.extend((a, text[i+1]))
            i += 2
    return ''.join(result)


def _playfair(text, key, decrypt=False):
    _require_key(key)
    matrix = generate_playfair_matrix(key)
    if decrypt:
        text = text.upper()
        if not re.fullmatch(r'[A-IK-Z]+', text) or len(text) % 2:
            raise ValueError('Copy the complete Playfair ciphertext: even number of A-Z letters, without J or spaces.')
    else:
        text = format_playfair_text(text)
        if not text:
            raise ValueError('Enter a message with English letters.')
    out = []
    shift = -1 if decrypt else 1
    for i in range(0, len(text), 2):
        ra, ca = find_position(matrix, text[i])
        rb, cb = find_position(matrix, text[i+1])
        if ra == rb:
            out.extend((matrix[ra][(ca+shift)%5], matrix[rb][(cb+shift)%5]))
        elif ca == cb:
            out.extend((matrix[(ra+shift)%5][ca], matrix[(rb+shift)%5][cb]))
        else:
            out.extend((matrix[ra][cb], matrix[rb][ca]))
    return ''.join(out)


def playfair_encrypt(text, key):
    return _playfair(text, key)


def playfair_decrypt(text, key):
    return _playfair(text, key, True)


def mod_inverse_matrix(matrix, mod=26):
    """Validate and calculate the modular inverse of a 2x2 matrix."""

    from math import gcd

    a, b = map(int, matrix[0])
    c, d = map(int, matrix[1])

    determinant = a * d - b * c
    common_factor = gcd(determinant, mod)

    if common_factor != 1:
        raise ValueError(
            f"\nThe selected matrix is not a valid Hill Cipher key.\n"
            f"\nYour matrix:\n"
            f"| {a}  {b} |\n"
            f"| {c}  {d} |\n"
            f"\nDeterminant: {determinant}\n"
            f"Common factor with {mod}: {common_factor}\n"
            f"\nThe determinant must share no common factor "
            f"with {mod} other than 1.\n"
            f"Otherwise, the original message cannot always "
            f"be recovered uniquely.\n"
            f"\nTry the recommended matrix:\n"
            f"| 3  3 |\n"
            f"| 2  5 |\n"
        )

    inv = mod_inverse(determinant, mod)

    return [
        [d * inv % mod, -b * inv % mod],
        [-c * inv % mod, a * inv % mod]
    ]


def _hill_transform(text, matrix):
    a,b = matrix[0]; c,d = matrix[1]
    out = []
    for i in range(0, len(text), 2):
        x,y = map(char_to_num, text[i:i+2])
        out.extend((num_to_char(a*x+b*y), num_to_char(c*x+d*y)))
    return ''.join(out)


def hill_encrypt(text, key_matrix):
    mod_inverse_matrix(key_matrix)
    text = text.replace(' ', '').upper()
    if not re.fullmatch(r'[A-Z]+', text):
        raise ValueError('Use English letters and optional spaces only for Hill.')
    if len(text)%2:
        text += 'X'
    return _hill_transform(text, key_matrix)


def hill_decrypt(cipher, key_matrix):
    cipher = cipher.upper()
    if not re.fullmatch(r'[A-Z]+', cipher) or len(cipher)%2:
        raise ValueError('Copy the complete Hill ciphertext: an even number of letters without spaces.')
    return _hill_transform(cipher, mod_inverse_matrix(key_matrix))


# Interactive layer: identical navigation and labeled evidence for every cipher.
# /back cancels a pending operation without treating ordinary X or Q as commands.
class CancelOperation(Exception):
    pass


def ask(prompt):
    value = input(prompt + ': ')
    if value.strip().lower() == '/back':
        raise CancelOperation
    return value


def read_text(label, letters=False):
    while True:
        text = ask(label + ' (one line)')
        if not text.strip():
            print('Please enter a nonempty message.')
        elif letters and not any(c in ASCII_LETTERS for c in text):
            print('Please include at least one English letter A-Z.')
        else:
            return text


def read_int(label, low, high, allowed=None):
    while True:
        try:
            n = int(ask(label))
            if low <= n <= high and (allowed is None or n in allowed):
                return n
        except ValueError:
            pass
        print('Enter ' + (', '.join(map(str, allowed)) if allowed else f'a whole number from {low} to {high}') + '.')


def get_step():
    return read_int('Enter step (1-25; e.g. 3)', 1, 25)


def get_affine_keys():
    a = read_int("Enter a (e.g. 5; must share no factor with 26 other than 1)", 1, 25,
                 [1,3,5,7,9,11,15,17,19,21,23,25])
    b = read_int('Enter b (0-25; e.g. 8)', 0, 25)
    return a,b


def read_key(example='KEY'):
    while True:
        key = ask(f'Enter keyword (letters A-Z only; e.g. {example})').strip()
        try:
            _require_key(key)
            return key
        except ValueError as error:
            print(error)


def read_matrix():
    """Guide students through selecting a valid Hill Cipher key."""

    while True:

        print("\n--- Hill Cipher Key Setup ---")

        print("The Hill Cipher uses a 2x2 matrix as its key.")
        print("The same matrix must be used for encryption")
        print("and decryption.")

        print("\nRecommended matrix for beginners:")
        print("| 3  3 |")
        print("| 2  5 |")

        print("\n1 - Use the recommended matrix")
        print("2 - Enter your own matrix")
        print("X - Cancel and return to the cipher menu")

        choice = ask("Choose an option").strip().upper()

        if choice == "X":
            raise CancelOperation()

        elif choice == "1":
            matrix = [[3, 3], [2, 5]]

        elif choice == "2":

            print("\nMatrix positions:")
            print("| a11  a12 |")
            print("| a21  a22 |")

            print("\nEnter ONE whole number at a time.")
            print("Press Enter after each number.")
            print("Each number must be between 0 and 25.")
            print("Do not enter comma-separated values.")

            a11 = read_int("a11 - Top left (0-25)", 0, 25)
            a12 = read_int("a12 - Top right (0-25)", 0, 25)
            a21 = read_int("a21 - Bottom left (0-25)", 0, 25)
            a22 = read_int("a22 - Bottom right (0-25)", 0, 25)

            matrix = [
                [a11, a12],
                [a21, a22]
            ]

        else:
            print("Invalid option. Choose 1, 2, or X.")
            continue

        try:
            mod_inverse_matrix(matrix)

            print("\nSelected matrix:")
            print(f"| {matrix[0][0]}  {matrix[0][1]} |")
            print(f"| {matrix[1][0]}  {matrix[1][1]} |")

            print("\nMatrix validation: PASSED")
            print("This matrix supports encryption and decryption.")
            print("Remember to record this key for your lab report.")

            return matrix

        except ValueError as error:
            print(error)
            print("Please select another matrix.")


# name, brief operation, key type, encryption function, decryption function
CIPHERS = {
    '1': ('Caesar', 'Shifts letters by a fixed number. Preserves spaces and punctuation.', 'step',
          lambda t,k: caesar_cipher(t,k,'encrypt'), lambda t,k: caesar_cipher(t,k,'decrypt')),
    '2': ('Atbash', 'Reverses the alphabet. No key needed; preserves formatting.', 'none',
          lambda t,k: atbash_cipher(t), lambda t,k: atbash_cipher(t)),
    '3': ('Affine', 'Uses two numbers to substitute letters. Preserves formatting.', 'affine',
          lambda t,k: affine_encrypt(t,*k), lambda t,k: affine_decrypt(t,*k)),
    '4': ('Vigenere', 'Uses keyword-based letter shifts; nonletters do not advance the key.', 'keyword', vigenere_encrypt,vigenere_decrypt),
    '5': ('Rail Fence', 'Reorders characters in a zigzag, including spaces and punctuation.', 'rails',rail_fence_encrypt,rail_fence_decrypt),
    '6': ('Columnar Transposition', 'Removes spaces, rearranges columns, and pads with X. Decryption retains padding.', 'keyword',columnar_encrypt,columnar_decrypt),
    '7': ('Playfair', 'Uses letter pairs; removes nonletters, merges J with I, adds X or Q filler.', 'keyword',playfair_encrypt,playfair_decrypt),
    '8': ('Hill (2x2)', 'Uses pairs of letters and a reversible matrix; removes spaces and pads odd lengths with X.', 'matrix',hill_encrypt,hill_decrypt),
    '9': ('Autokey', 'Extends the keyword using plaintext; removes nonletters and uses uppercase.', 'keyword',autokey_encrypt,autokey_decrypt),
    '10': ('Beaufort', 'Uses the same calculation for encryption and decryption; removes nonletters and uses uppercase.', 'keyword',beaufort_cipher,beaufort_cipher),
    '11': ('Hybrid (Caesar then Atbash)', 'Applies two substitutions; preserves formatting.', 'step',hybrid_encrypt,hybrid_decrypt),
}


def get_key(kind, text, number):
    if kind == 'none': return None
    if kind == 'step': return get_step()
    if kind == 'affine': return get_affine_keys()
    if kind == 'matrix': return read_matrix()
    if kind == 'rails': return read_int('Number of rails (2-100; e.g. 3)', 2, 100)
    return read_key({'6':'ZEBRA','7':'MONARCHY'}.get(number,'KEY'))


def evidence(name, operation, text, key, result, kind):
    print('\n--- Copyable result ---')
    print('Cipher:', name)
    print('Operation:', operation)
    print('Input plaintext:' if operation == 'Encrypt' else 'Input ciphertext:', text)
    if kind == 'affine': print(f'Key: a={key[0]}, b={key[1]}')
    elif kind == 'matrix': print(f'Key: a11={key[0][0]}, a12={key[0][1]}, a21={key[1][0]}, a22={key[1][1]}')
    else: print('Key:', 'Not required' if key is None else key)
    print('Encrypted:' if operation == 'Encrypt' else 'Decrypted:', result)
    print('--- End result ---')
    print('Copy the result into your lab document or capture it as evidence.')


def cipher_menu(number):
    name, description, kind, encrypt, decrypt = CIPHERS[number]
    while True:
        print(f'\n--- {name} Cipher ---')
        print(description)
        print('E - Encrypt\nD - Decrypt')
        if number == '1': print('B - Brute Force (show all 25 shifts)\nA - Auto Decrypt (best English guess)')
        print('X - Back to main menu')
        choice = input('Choice: ').strip().upper()
        if choice == 'X': return
        if choice not in ('E','D') and not (number == '1' and choice in ('A','B')):
            print('Invalid choice. Select an option listed above.'); continue
        try:
            print('Enter /back at any input prompt to cancel this operation.')
            text = read_text('Enter plaintext' if choice == 'E' else 'Enter ciphertext', letters=number not in ('5','6'))
            if choice == 'B':
                print('Input ciphertext:', text)
                for step, guess in brute_force_caesar(text): print(f'Shift {step}: {guess}')
                print('Choose the result that makes sense in English.'); continue
            if choice == 'A':
                step, plain = auto_decrypt_caesar(text)
                print('Automatic result is a statistical guess; check that the text makes sense.')
                evidence(name,'Decrypt',text,step,plain,kind)
                continue
            key = get_key(kind,text,number)
            result = (encrypt if choice == 'E' else decrypt)(text,key)
            if not result: raise ValueError('No output. Use a nonempty message with letters.')
            evidence(name,'Encrypt' if choice == 'E' else 'Decrypt',text,key,result,kind)
            if number in ('6','7','8'):
                print('Note: padding or text normalization may remain after decryption; see the cipher description.')
            if number == '10': print('Beaufort uses the same calculation in both directions.')
        except CancelOperation:
            print('Operation cancelled. Choose another option.')
        except ValueError as error:
            print('Input problem:', error, '\nTry the operation again with valid input.')


def caesar_menu(): cipher_menu('1')
def atbash_menu(): cipher_menu('2')
def affine_menu(): cipher_menu('3')
def vigenere_menu(): cipher_menu('4')
def rail_fence_menu(): cipher_menu('5')
def columnar_menu(): cipher_menu('6')
def playfair_menu(): cipher_menu('7')
def hill_menu(): cipher_menu('8')
def autokey_menu(): cipher_menu('9')
def beaufort_menu(): cipher_menu('10')
def hybrid_menu(): cipher_menu('11')


def hash_text(text):
    """Educational legacy digests, computed over exact UTF-8 input."""
    data = text.encode('utf-8')
    return hashlib.md5(data).hexdigest(), hashlib.sha1(data).hexdigest()


def hashing_menu():
    print('\nHashing practice / alternative to the external website.')
    print('MD5 and SHA-1 are legacy algorithms, not safe for collision-resistant security.')
    print('Use only lab text. Do not enter real passwords or private data.')
    print('Spaces and punctuation count. Enter one line; Enter itself is not hashed.')
    try:
        text = read_text('Enter text')
        md5, sha1 = hash_text(text)
        print('\n--- Copyable result ---')
        print('Input text:', text)
        print('Input representation:', repr(text))
        print('UTF-8 bytes:', len(text.encode('utf-8')))
        print('MD5:', md5)
        print('SHA-1:', sha1)
        print('--- End result ---')
    except CancelOperation:
        print('Operation cancelled.')
    except ValueError as error:
        print('Hashing unavailable in this Python environment:', error)


def demo_mode():
    print('\n--- Ungraded demo: HELLO WORLD ---')
    msg = 'HELLO WORLD'
    for n,k in [('1',3),('4','KEY'),('2',None)]:
        name,_,kind,enc,dec = CIPHERS[n]
        result = enc(msg,k)
        evidence(name,'Encrypt',msg,k,result,kind)
        print('Round-trip decrypted:',dec(result,k))
    print('Demo complete. Follow your Canvas assignment for graded requirements.')


def help_menu():
    print('''
Help / About
This is a prewritten program. No coding is needed to complete the lab.
Type a menu option and press Enter. Enter each message on one line.
At the main menu, D runs an ungraded demo. Inside a cipher, D decrypts.
X returns to the main menu. /back cancels a pending input operation.
Q quits from the main menu. To restart, run the same Python command.
Use the same key for encryption and decryption. Copy the entire result.
Some ciphers change formatting or add padding; read the on-screen note.
Save evidence outside temporary browser sessions as you work.
Follow the official Canvas assignment for required ciphers and evidence.
All ciphers here are historical teaching examples, not modern security.
''')


def main():
    print(f'Classical Ciphers Toolkit v{VERSION} | Educational use only')
    print('No Python programming required. Choose D for a quick ungraded demo.')
    try:
        while True:
            print('\n=== Classical Ciphers Toolkit ===')
            print('0 - Help / About\nD - Demo Mode (quick examples)')
            for number, (name,*_) in CIPHERS.items(): print(f'{number} - {name}')
            print('H - Hash text (MD5 and SHA-1)\nQ - Quit')
            choice = input('Choose an option: ').strip().upper()
            if choice == 'Q': break
            if choice == '0': help_menu()
            elif choice == 'D': demo_mode()
            elif choice == 'H': hashing_menu()
            elif choice in CIPHERS: cipher_menu(choice)
            else: print('Invalid choice. Select a listed option.')
    except (EOFError, KeyboardInterrupt):
        print('\nSession ended. Restart the toolkit to continue.')
    print('Goodbye! Save your lab evidence before closing the environment.')


if __name__ == '__main__':
    main()
