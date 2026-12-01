# Classical Ciphers Toolkit v 2.0

An interactive, keyboard-driven introduction to classical cryptography for IT students. Explore 11 historical ciphers, encrypt and decrypt messages, investigate weaknesses, and generate integrity hashes using a prewritten Python program. **No Python programming is required to complete the lab.**

**Educational use only:** Classical ciphers are not secure for modern communications. MD5 and SHA-1 are legacy hash algorithms and are unsuitable for modern collision-resistant security. Never enter real passwords, private information, or confidential messages.

## 1. Run in your browser (recommended for beginners)

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/ntious/Information-Security-Assurance-Labs/HEAD?urlpath=lab/tree/labs/Encryption/lab_encryption_classical)

[Launch the Classical Ciphers Toolkit in Binder (text link)](https://mybinder.org/v2/gh/ntious/Information-Security-Assurance-Labs/HEAD?urlpath=lab/tree/labs/Encryption/lab_encryption_classical)

Binder runs the program in your browser without installing Python on your computer. A GitHub account is not required for the public Binder workflow.

1. Select the Launch Binder link above. Allow the environment to initialize; the first launch may take longer than subsequent launches.
2. In JupyterLab, look for the file browser and confirm that `classical_ciphers_toolkit.py` is visible.
3. Open a terminal using **File > New > Terminal**. A terminal is a text-based window where you enter commands.
4. Check your current folder with `pwd` and list its files with `ls`. If the script is not listed, locate the lab folder in the file browser and open a terminal there. If your terminal is at the repository root, run:

   ```bash
   cd labs/Encryption/lab_encryption_classical
   ```

5. Run the program:

   ```bash
   python classical_ciphers_toolkit.py
   ```

6. Confirm that the startup message identifies Toolkit v2.0. At the main menu, type `D` and press Enter to run an ungraded practice demonstration.

This toolkit is a Python **script**, not a Jupyter notebook. Interact with it through the terminal. No NumPy or pip installation is required for v2.0. Binder sessions are temporary; save your lab evidence in your own document as you work.

## 2. Run locally (alternative)

### Requirements

- Python 3.8 or later is the intended minimum; Python 3.11 or later is recommended. The current revision was tested with Python 3.13.5.
- No third-party Python packages are required by this toolkit.

### Download and launch

1. Install Python if necessary from [Python downloads](https://www.python.org/downloads/). On Windows, enable the option to add Python to PATH if offered by your installer.
2. Open the [repository home page](https://github.com/ntious/Information-Security-Assurance-Labs). Select **Code > Download ZIP**, then extract the ZIP file. Alternatively, download the script directly from its GitHub file page using the download control.
3. Open the extracted `labs/Encryption/lab_encryption_classical` folder (or the folder where you saved the script).
4. Open a terminal in that folder. On Windows, you can type `powershell` in File Explorer's address bar and press Enter. On macOS/Linux, open a terminal and use `cd` followed by the quoted folder path.
5. Check Python with `python --version`. If unavailable, try `py --version` on Windows or `python3 --version` on macOS/Linux.
6. Run one of the following commands, using the interpreter that worked in step 5:

   ```bash
   python classical_ciphers_toolkit.py
   ```

   Windows alternative: `py classical_ciphers_toolkit.py`.

   macOS/Linux alternative: `python3 classical_ciphers_toolkit.py`.

## 3. Main menu and navigation

```text
=== Classical Ciphers Toolkit ===
0 - Help / About
D - Demo Mode (quick examples)
1 - Caesar
2 - Atbash
3 - Affine
4 - Vigenere
5 - Rail Fence
6 - Columnar Transposition
7 - Playfair
8 - Hill (2x2)
9 - Autokey
10 - Beaufort
11 - Hybrid (Caesar then Atbash)
H - Hash text (MD5 and SHA-1)
Q - Quit
Choose an option:
```

Type an option and press Enter. At the main menu, `D` runs the demo; inside a cipher menu, `D` means decrypt. Use `E` to encrypt, `X` to return to the main menu, `/back` to cancel a pending operation at a text or key prompt, and `Q` to quit from the main menu. To restart after quitting, run the same Python command again.

### First practice exercise (ungraded)

1. At the main menu, enter `1` for Caesar.
2. Enter `E` for Encrypt.
3. At the plaintext prompt, enter `HELLO`.
4. At the step prompt, enter `3`. The encrypted result should be `KHOOR`.
5. Enter `D` in the Caesar menu. Enter `KHOOR` and the same key, `3`. The decrypted result should be `HELLO`.
6. Enter `X` to return to the main menu.

The program displays a labeled, copyable result block containing the cipher, operation, input, key and output. This practice is not an additional graded task.

### Caesar cryptanalysis options

- `B` (Brute Force): displays the decryptions for all 25 nontrivial shifts.
- `A` (Auto Decrypt): tests the shifts and selects the most likely English plaintext using letter-frequency scoring. This is a statistical guess, not a guarantee; check that the result makes sense.

## 4. Cipher reference and verified practice examples

Use the same key for encryption and decryption. Enter messages on one line; press Enter only after the entire message is entered. Keywords must contain English letters A–Z only. The examples below are practice inputs, not answers to the assessed lab.

| Menu | Cipher and concept | Example input | Example key | Encrypted result | Decrypted result |
| --- | --- | --- | --- | --- | --- |
| 1 | Caesar – fixed substitution | `HELLO` | 3 | `KHOOR` | `HELLO` |
| 2 | Atbash – reversed alphabet | `HELLO WORLD` | None | `SVOOL DLIOW` | `HELLO WORLD` |
| 3 | Affine – mathematical substitution | `HELLO` | a=5, b=8 | `RCLLA` | `HELLO` |
| 4 | Vigenère – keyword-based substitution | `HELLO` | `KEY` | `RIJVS` | `HELLO` |
| 5 | Rail Fence – zigzag transposition | `HELLO WORLD` | 3 rails | `HOREL OLLWD` | `HELLO WORLD` |
| 6 | Columnar – column transposition | `HELLO WORLD` | `ZEBRA` | `ODLREOLLHW` | `HELLOWORLD` |
| 7 | Playfair – letter-pair substitution | `HELLO WORLD` | `MONARCHY` | `CFSUPMVNMTBZ` | `HELXLOWORLDX` |
| 8 | Hill – matrix-based letter pairs | `HELLO` | a11=3, a12=3, a21=2, a22=5 | `HIOZHN` | `HELLOX` |
| 9 | Autokey – plaintext-extended keyword | `HELLO WORLD` | `KEY` | `RIJSSHZFHR` | `HELLOWORLD` |
| 10 | Beaufort – reciprocal substitution | `HELLO` | `KEY` | `DANZQ` | `HELLO` |
| 11 | Hybrid – Caesar followed by Atbash | `HELLO` | 3 | `PSLLI` | `HELLO` |

### Why decrypted text sometimes looks different

- Caesar, Atbash, Affine, Vigenère, Rail Fence and Hybrid preserve spaces and punctuation in a round trip. Rail Fence rearranges all characters, including spaces.
- Columnar removes spaces and pads with X as needed. Decryption retains padding to avoid deleting genuine trailing X characters.
- Playfair removes nonletters, uses uppercase, merges J with I, and inserts X or Q fillers where needed.
- Hill accepts English letters and spaces, uses uppercase, and pads odd-length messages with X. Use the example matrix if you are unsure which values to enter. The four values must form an invertible matrix modulo 26.
- Autokey and Beaufort remove nonletters and produce uppercase output. Beaufort has both E and D options, which use the same calculation.

These formatting differences are normal and do not necessarily indicate failed decryption. For additional cipher demonstrations, short messages containing English letters are easiest to use. Affine requires `a` to have no common factor with 26 other than 1; `b` is 0–25. The toolkit validates these values and provides examples in its prompts.

## 5. Generate hashes (MD5 and SHA-1)

At the main menu, select `H`. Enter the exact lab text on one line and press Enter. The program displays both digests, the input representation (which makes hidden whitespace easier to identify), and the UTF-8 byte count. Spaces, punctuation and capitalization affect the hash; pressing Enter to submit does not include a newline in the hashed data.

Ungraded practice: enter `abc` without quotation marks or extra spaces.

- MD5: `900150983cd24fb0d6963f7d28e17f72`
- SHA-1: `a9993e364706816aba3e25717850c26c9cd0d89d`

Use the built-in tool or an external hashing website as authorized by your official assignment. Hashing is not encryption: a cryptographic hash is designed to be one-way. Comparing a digest against a trusted reference helps detect changes. MD5 and SHA-1 are included for historical learning only.

## 6. Evidence, accessibility and assignment requirements

Follow your official Canvas assignment and rubric for the required questions, cipher choices, screenshots and explanations. The README and practice examples do not add graded requirements. For IT1050 M14, the two additional ciphers must be selected from the assignment's approved list.

- Copy results as you work into your own submission document; do not depend on Binder to save them.
- Keep the input, key and result together, labeled with the relevant question number.
- Where authorized by the assignment, submit labeled text transcripts instead of screenshots. Include the same information that the screenshot would show.
- The interface is keyboard-driven and uses linear text menus; no color or visual-only symbols are required to operate it. Actual compatibility with your screen reader depends on the terminal and browser environment. Contact the instructor if you encounter an accessibility barrier.

## 7. Troubleshooting

| Problem | What to try |
| --- | --- |
| Binder is loading slowly or fails to start | Retry the launch link. If it remains unavailable, use the local alternative or contact the instructor. |
| Python is not recognized | Try the interpreter alternatives in Section 2 and verify your installation. |
| Python cannot open the script file | Confirm the terminal folder contains `classical_ciphers_toolkit.py`. Use `ls` or Windows `dir` to list files. |
| The program asks for NumPy | You may be running the older toolkit. Confirm v2.0 is installed; no NumPy is required for this version. |
| A menu option does not work | Read the current menu. Use X to return to the main menu before selecting another cipher. |
| A key is rejected | Follow the on-screen example and allowed range. Use `/back` to cancel a pending input. |
| Decrypted text contains extra X or Q characters | Check the cipher's padding and normalization rules in Section 4. |
| Hashes differ from the expected result | Compare the exact input, punctuation, spaces and byte count; remove unintended line breaks or trailing spaces. |
| Binder disconnects or the toolkit closes | Restart the environment or script and resume using your saved evidence. |

If you need help, tell the instructor which question, menu option and error message you encountered. Do not include private information.

## 8. Learning concepts and supporting materials

- **Substitution:** Caesar, Atbash, Affine, Vigenère, Autokey and Beaufort.
- **Transposition:** Rail Fence and Columnar.
- **Polygraphic encryption:** Playfair and Hill.
- **Hybrid systems:** Caesar followed by Atbash demonstrates composition, not modern encryption strength.
- **Integrity:** MD5 and SHA-1 illustrate the sensitivity of hashes to changes in data.

The objective is to understand cryptographic transformations, key selection, cryptanalysis and the need for modern cryptography through hands-on experimentation.

Supporting materials: [Classical cipher notes](CLASSICAL_CIPHERS_NOTES.md), [student usage guide](STUDENT_USAGE.md), and [lab instructions](LAB_INSTRUCTIONS.md). If these resources differ from the current Canvas assignment or toolkit, follow the official assignment and report the discrepancy.

Optional exploration, not graded unless explicitly assigned: add historical ciphers, implement frequency analysis, build visualizations or experiment with command-line arguments.

## 9. Binder configuration (instructor maintenance)

The Binder badge targets the repository and lab folder shown below. Keep one README in the classical cipher lab folder; this document replaces the previous version.

```text
Information-Security-Assurance-Labs/
  .binder/
    requirements.txt
    runtime.txt
  labs/
    Encryption/
      lab_encryption_classical/
        classical_ciphers_toolkit.py
        README.md
        CLASSICAL_CIPHERS_NOTES.md
        STUDENT_USAGE.md
        LAB_INSTRUCTIONS.md
```

The toolkit itself uses only the Python standard library. Binder still needs its Jupyter environment. The existing shared `.binder/requirements.txt` may include `numpy`, `notebook`, `jupyterlab`, and `ipykernel`; do not remove shared dependencies without checking other labs. Review the existing Python runtime configuration against current Binder support before changing it.

Before release, verify the Binder link in a fresh session, synchronize supporting materials and screenshots with v2.0, and test keyboard and screen-reader workflows. Keep instructor answer keys and assignment-specific automated tests outside the student-facing public repository. The examples in Section 4 were generated using the revised toolkit, not the older README.

## Author

**I. K. Nti**  
Assistant Professor – Information Technology

For educational use only.
