# Classical Ciphers Toolkit – Student and Independent Learner Guide

## About This Guide

Welcome to the **Information Security Assurance Labs** repository!

This guide provides step-by-step instructions for using the Classical Ciphers Toolkit to explore historical encryption, decryption, cryptanalysis, and cryptographic hashing.

It is designed for:

- First-year Information Technology students.
- Cybersecurity and computer science students.
- Independent learners.
- Educators conducting cryptography demonstrations.
- Anyone interested in understanding classical encryption techniques.

**No previous Python programming experience is required.** The toolkit is a prewritten, interactive Python program. You select menu options, enter messages and keys, and observe the results.

> **Security notice:** Classical ciphers are intended for educational exploration only. They must not be used to protect sensitive information in modern applications.

---

## 1. Locate the Correct Lab Folder

All classical cryptography resources are located in:

```text
Information-Security-Assurance-Labs/
└── labs/
    └── Encryption/
        └── lab_encryption_classical/
```

### Repository Resources

| File | Purpose |
|---|---|
| `classical_ciphers_toolkit.py` | Main interactive Python program. |
| `README.md` | Toolkit overview, installation instructions, and reference examples. |
| `CLASSICAL_CIPHERS_NOTES.md` | Historical background, cipher operations, strengths, and weaknesses. |
| `LAB_INSTRUCTIONS.md` | Structured laboratory activities. |
| `STUDENT_USAGE.md` | This practical user guide. |
| `INSTRUCTOR_NOTES.md` | Supporting guidance intended for educators. |

Start with the README and this guide. Refer to the cipher notes when you want to understand the mathematics, historical context, or security properties of a particular cipher.

---

## 2. Choose How to Run the Toolkit

You can use either of the following methods. Both provide the same cryptographic functionality.

| Method | Recommended for | Installation |
|---|---|---|
| Binder | Beginners and users who prefer a browser-based environment. | None on your computer. |
| Local execution | Users who prefer to work on their own computer. | Python required. |

### Option A – Run in Binder (Recommended for Beginners)

[![Launch Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/ntious/Information-Security-Assurance-Labs/HEAD?urlpath=lab/tree/labs/Encryption/lab_encryption_classical)

[Open the Classical Ciphers Toolkit in Binder](https://mybinder.org/v2/gh/ntious/Information-Security-Assurance-Labs/HEAD?urlpath=lab/tree/labs/Encryption/lab_encryption_classical)

Binder provides a temporary computing environment that runs directly in your web browser.

#### Step 1: Launch Binder

Open the Binder link above or select **Launch Binder** from the repository README.

Binder may take several minutes to prepare the environment. Loading time depends on server availability and whether the environment needs to be rebuilt.

#### Step 2: Locate the Lab Folder

When JupyterLab opens, confirm that the file browser displays:

```text
labs/Encryption/lab_encryption_classical
```

Look for the file:

```text
classical_ciphers_toolkit.py
```

If you are already in this folder, continue to the next step.

Otherwise, navigate through the folders using the JupyterLab file browser.

#### Step 3: Open a Terminal

From the JupyterLab Launcher, locate the **Other** section and select **Terminal**.

Alternatively, use:

```text
File > New > Terminal
```

Do not select Python Notebook, Python Console, or Python File. The toolkit is designed to run as an interactive terminal application.

#### Step 4: Verify Your Location

Enter:

```bash
ls
```

Confirm that `classical_ciphers_toolkit.py` appears in the file listing.

If it does not appear, locate the correct lab folder before continuing.

#### Step 5: Start the Toolkit

Enter:

```bash
python classical_ciphers_toolkit.py
```

Press Enter.

The Classical Ciphers Toolkit menu should appear.

**No additional NumPy installation is required for the updated toolkit.**

> **Important:** Binder sessions are temporary. Save your results, screenshots, and written observations outside Binder as you complete each activity.

---

### Option B – Run Locally on Your Computer

Use this option if you prefer to run the toolkit on your own computer.

#### Step 1: Install Python

If Python is not installed, visit:

[Download Python from the official Python website](https://www.python.org/downloads/)

Python 3.11 or later is recommended. The toolkit uses the Python standard library and does not require NumPy or other third-party Python packages.

Verify your installation:

```bash
python --version
```

On some systems, use:

```bash
python3 --version
```

On Windows, the following may also work:

```powershell
py --version
```

#### Step 2: Download the Repository

Open the GitHub repository:

[Information Security Assurance Labs](https://github.com/ntious/Information-Security-Assurance-Labs)

Select **Code**, then **Download ZIP**.

Extract the downloaded ZIP file to a convenient location on your computer.

Alternatively, experienced Git users may clone the repository.

#### Step 3: Locate the Lab Folder

Open the extracted repository and navigate to:

```text
labs/Encryption/lab_encryption_classical
```

Confirm that the folder contains `classical_ciphers_toolkit.py`.

#### Step 4: Open a Terminal

You can use:

- Windows PowerShell.
- Windows Command Prompt.
- macOS Terminal.
- Linux Terminal.
- Visual Studio Code integrated terminal.

Visual Studio Code is optional and is not required to complete the activities.

Open your terminal in the lab folder or navigate to it using the `cd` command.

#### Step 5: Run the Program

```bash
python classical_ciphers_toolkit.py
```

If your system uses `python3`, enter:

```bash
python3 classical_ciphers_toolkit.py
```

Windows users may also use:

```powershell
py classical_ciphers_toolkit.py
```

When the toolkit menu appears, your environment is ready.

---

## 3. Understanding the Main Menu

The toolkit provides eleven historical ciphers, a demonstration mode, and a hashing utility.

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

Enter the number or letter corresponding to the activity you want to perform, then press Enter.

### Navigation Commands

| Command | Purpose |
|---|---|
| `0` | View help and general information from the main menu. |
| `D` | Run Demo Mode from the main menu. |
| `1–11` | Select a classical cipher. |
| `E` | Encrypt a message within a cipher menu. |
| `D` | Decrypt a message within a cipher menu. |
| `B` | Display all 25 Caesar decryption candidates. |
| `A` | Automatically select the most likely Caesar plaintext. |
| `H` | Generate MD5 and SHA-1 hashes from the main menu. |
| `X` | Return to the main menu from a cipher menu. |
| `/back` | Cancel the current operation at an input prompt. |
| `Q` | Exit the toolkit from the main menu. |

**Menu commands depend on your current location.** For example, `D` opens Demo Mode from the main menu but performs decryption inside a cipher menu.

If you accidentally close the toolkit, run the Python execution command again.

---

## 4. Start with an Ungraded Practice Exercise

Before exploring individual ciphers, verify that the toolkit is working.

### Practice 1 – Run Demo Mode

From the main menu, enter:

```text
D
```

The toolkit displays example encryption and decryption operations.

Observe how plaintext is transformed into ciphertext and how the original message is recovered.

The demonstration is intended for practice. Formal course participants should follow their assigned submission instructions.

### Practice 2 – Encrypt a Message with Caesar

From the main menu:

1. Enter `1` to select Caesar.
2. Enter `E` to select encryption.
3. Enter the plaintext `HELLO WORLD`.
4. Enter the numerical key `3`.

Expected ciphertext:

```text
KHOOR ZRUOG
```

### Practice 3 – Decrypt the Message

Remain inside the Caesar Cipher menu.

1. Enter `D` to select decryption.
2. Enter the ciphertext `KHOOR ZRUOG`.
3. Enter the same numerical key `3`.

Expected decrypted text:

```text
HELLO WORLD
```

You have now completed a successful encryption and decryption cycle.

Enter `X` to return to the main menu.

---

## 5. Explore the Classical Ciphers

The toolkit allows you to experiment with eleven different historical encryption techniques.

| Menu | Cipher | Suggested Practice Key | Suggested Difficulty |
|---:|---|---|---|
| 1 | Caesar | Shift: `3` | Beginner |
| 2 | Atbash | No key required | Beginner |
| 3 | Affine | `a = 5`, `b = 8` | Intermediate |
| 4 | Vigenère | `KEY` | Beginner |
| 5 | Rail Fence | `3` rails | Beginner |
| 6 | Columnar Transposition | `ZEBRA` | Intermediate |
| 7 | Playfair | `MONARCHY` | Intermediate |
| 8 | Hill (2×2) | Matrix entries: `3`, `3`, `2`, `5` | Advanced |
| 9 | Autokey | `KEY` | Intermediate |
| 10 | Beaufort | `KEY` | Intermediate |
| 11 | Hybrid Caesar then Atbash | Shift: `3` | Beginner |

The difficulty levels are suggestions, not restrictions.

You may use the recommended keys or experiment with your own valid parameters.

### General Encryption Workflow

1. Select a cipher from the main menu.
2. Choose encryption.
3. Enter a short plaintext message.
4. Enter the required key or parameters.
5. Record the generated ciphertext.
6. Choose decryption.
7. Enter the ciphertext and the same key.
8. Compare the decrypted output with the original plaintext.

Use simple practice messages such as:

```text
HELLO WORLD
```

```text
INFORMATION SECURITY
```

Avoid entering real passwords, personal information, or confidential messages.

### Entering Messages Correctly

Enter each message as one continuous line.

If you copy text from a PDF or another document, check that unintended line breaks have not been inserted.

Press Enter only after entering the complete message.

---

## 6. Understanding Cipher-Specific Requirements

Different ciphers use different types of keys and text transformations.

### Caesar Cipher

The key must be a whole number between 1 and 25.

The same key is required for encryption and decryption.

### Affine Cipher

The Affine Cipher requires two numerical keys, `a` and `b`.

For successful decryption, `a` must have a modular inverse under modulo 26.

Recommended beginner parameters:

```text
a = 5
b = 8
```

### Keyword-Based Ciphers

Vigenère, Columnar Transposition, Playfair, Autokey, and Beaufort use keywords.

Begin with English alphabetic characters, such as:

```text
KEY
```

Record the exact keyword you use. Do not assume that capitalization and formatting behave identically across every cipher.

### Rail Fence Cipher

The Rail Fence Cipher requires a number of rails.

Begin with three rails and observe how the character positions change.

### Hill Cipher (2×2)

The Hill Cipher uses a matrix containing four numerical values.

A recommended valid matrix is:

```text
| 3  3 |
| 2  5 |
```

The four matrix positions are:

```text
| a11  a12 |
| a21  a22 |
```

When using the guided matrix selection, you can select the recommended matrix or enter your own.

If entering your own matrix, provide one whole number at a time and press Enter after each value.

```text
a11: 3
a12: 3
a21: 2
a22: 5
```

Do not enter all four numbers as a comma-separated value at an individual numerical prompt.

Not every matrix is mathematically reversible. If your matrix is rejected, review the validation message or use the recommended matrix.

Use the same matrix for encryption and decryption.

### Beaufort Cipher

Beaufort uses the same underlying mathematical transformation for encryption and decryption.

The updated toolkit provides separate encryption and decryption menu choices for consistency with the other ciphers.

---

## 7. Understand Formatting and Padding

Some ciphers transform the formatting of the original message in addition to encrypting its letters.

This behavior is expected.

| Cipher | Formatting Behavior |
|---|---|
| Caesar | Preserves spaces and punctuation. |
| Atbash | Preserves spaces and punctuation. |
| Affine | Preserves spaces and punctuation. |
| Vigenère | Preserves spaces and punctuation. |
| Rail Fence | Rearranges characters, including spaces. |
| Columnar Transposition | Removes spaces and may introduce padding. |
| Playfair | Combines I/J, removes nonletter characters, and may insert filler characters. |
| Hill | Uses letter pairs and may add padding to odd-length messages. |
| Autokey | Normalizes alphabetic text. |
| Beaufort | Normalizes alphabetic text. |
| Hybrid Caesar then Atbash | Applies two substitution transformations. |

For example, a cipher may transform:

```text
HELLO WORLD
```

into a normalized decrypted result such as:

```text
HELLOWORLD
```

Another cipher may include a padding character:

```text
HELLOX
```

These differences do not necessarily indicate an encryption or decryption failure.

Read the cipher-specific instructions and consider the expected text transformations when comparing results.

---

## 8. Explore Cryptanalysis

Cryptanalysis involves examining encrypted messages and attempting to recover information without initially knowing the correct key.

### Caesar Brute Force

Select Caesar from the main menu, then choose:

```text
B
```

Enter a Caesar-encrypted practice message.

The toolkit displays the candidate plaintexts for all 25 nontrivial shifts.

Examine the outputs and identify the meaningful message.

### Caesar Auto Decrypt

Choose:

```text
A
```

The toolkit evaluates the possible shifts and selects the most likely English plaintext.

Automatic decryption uses statistical language patterns. Its result is a best guess and may not always be correct, particularly for very short messages.

### Vigenère Candidate-Key Testing

Encrypt a practice message using a keyword of your choice.

Next, create several possible keywords, including the original one.

Test them individually using the Vigenère decryption function.

Observe how the correct key produces meaningful plaintext while incorrect keys generally do not.

These exercises demonstrate why keyspace, language patterns, and key selection matter in cryptography.

---

## 9. Generate MD5 and SHA-1 Hashes

The toolkit includes a built-in hashing utility.

Unlike encryption, hashing produces a fixed-length digest and is designed as a one-way operation.

### Option A – Built-In Hashing Tool

From the main menu, enter:

```text
H
```

Enter the following practice text:

```text
abc
```

Expected MD5:

```text
900150983cd24fb0d6963f7d28e17f72
```

Expected SHA-1:

```text
a9993e364706816aba3e25717850c26c9cd0d89d
```

Repeat the activity using:

```text
abcd
```

Compare the MD5 values with each other and the SHA-1 values with each other.

Observe how a small change in the input affects the resulting hashes.

### Option B – External Hashing Website

You may alternatively use:

[MD5 and SHA-1 Hash Generator](https://www.md5hashgenerator.com/)

Enter your practice text and locate the MD5 and SHA-1 outputs.

Website interfaces may change. If results are generated automatically, there is no need to locate a separate Generate button.

### Important Hashing Considerations

- Spaces, punctuation, capitalization, and line breaks affect hash values.
- Identical inputs produce identical hashes when the same algorithm and encoding are used.
- Small changes to the input generally produce substantially different hashes.
- Hashing is not reversible encryption.
- MD5 and SHA-1 are legacy algorithms and are no longer appropriate for modern collision-resistant security applications.

Never enter real passwords or confidential information into an online hashing service.

---

## 10. Record Your Results

Documenting results helps you understand, reproduce, and explain your experiments.

For each cipher, consider recording:

| Information | Example |
|---|---|
| Cipher | Caesar |
| Operation | Encryption |
| Original plaintext | `HELLO WORLD` |
| Key | `3` |
| Generated ciphertext | `KHOOR ZRUOG` |
| Decrypted plaintext | `HELLO WORLD` |
| Observation | The original message was recovered using the same key. |

### Option A – Screenshots

Capture the relevant program output showing the cipher, operation, input, key, and result.

Avoid capturing unrelated personal information, usernames, private directory paths, or other applications.

### Option B – Copyable Text Results

The toolkit produces labeled result blocks that can be copied directly into a document.

For example:

```text
--- Copyable result ---

Cipher: Caesar
Operation: Encrypt
Input plaintext: HELLO WORLD
Key: 3
Encrypted: KHOOR ZRUOG

--- End result ---
```

Text-based results are particularly useful for screen-reader users, users with visual impairments, and learners who prefer searchable, selectable evidence.

Independent learners may use either documentation method.

Students completing a formal assignment should follow the evidence requirements specified by their instructor.

---

## 11. Suggested Independent Learning Activities

If you are exploring the repository independently, try the following activities in sequence.

| Activity | Learning Goal |
|---|---|
| Encrypt and decrypt using Caesar. | Understand basic substitution. |
| Break a Caesar-encrypted message. | Understand brute-force attacks and limited keyspaces. |
| Encrypt and decrypt using Vigenère. | Explore keyword-based substitution. |
| Test several candidate keywords. | Understand basic cryptanalysis. |
| Explore two additional ciphers. | Compare different encryption techniques. |
| Generate MD5 and SHA-1 hashes. | Understand cryptographic hashing. |
| Modify one character and compare hashes. | Explore input sensitivity and digital integrity. |
| Reflect on your observations. | Explain why modern cryptography is necessary. |

For each cipher, consider these questions:

1. How does the cipher transform its input?
2. What role does the key play?
3. What is one strength of the cipher?
4. What is one weakness?
5. Could this cipher protect sensitive information today? Why or why not?

These are suggested learning activities, not mandatory assessments for independent users.

---

## 12. Guidance for Students Completing a Course Assignment

If you are using this repository as part of a formal course, your instructor-provided assignment and grading rubric take precedence over the general practice activities in this guide.

For the IT1050 Cryptology Through Time laboratory, refer to the current assignment in Canvas for:

- The required plaintexts and ciphertexts.
- Assigned encryption keys.
- Required practical activities.
- Written explanations and reflection questions.
- Evidence and screenshot requirements.
- Grading criteria and point allocations.
- Submission deadlines.

The toolkit demonstration examples are intended for practice and should not replace assigned messages unless your instructor explicitly permits it.

Follow the current assignment's question numbering and submission instructions.

Independent learners do not need a Canvas account or access to a formal course to use the toolkit.

---

## 13. Troubleshooting

| Problem | Suggested Solution |
|---|---|
| Binder takes a long time to load. | Allow the environment to initialize. If it repeatedly fails, try local execution. |
| The terminal cannot find the Python script. | Confirm that you are in the correct lab folder and that the file exists. |
| Python is not recognized. | Check the Python installation or try `python3` or `py`. |
| The toolkit displays an unexpected menu. | Check which cipher menu is currently active. Enter `X` to return to the main menu. |
| A numerical key is rejected. | Check the permitted numerical range and enter one whole number. |
| A keyword is rejected. | Use a valid keyword containing English alphabetic characters. |
| The Hill matrix is rejected. | Use the recommended reversible matrix or select another valid matrix. |
| The decrypted message contains extra characters. | Check the cipher's normalization and padding rules. |
| The decrypted message is unreadable. | Confirm that you selected the correct cipher and used the original key. |
| The hash values do not match. | Verify capitalization, punctuation, spaces, line breaks, and the selected algorithm. |
| You entered the wrong message or key. | Use `/back` at an input prompt to cancel the operation. |
| You accidentally quit the toolkit. | Run the Python execution command again. |
| Binder disconnects. | Relaunch Binder and continue using results saved outside the temporary environment. |

If you encounter a persistent problem, record the command, input, and exact error message.

Course participants should contact their instructor or teaching assistant. Independent users may consult the repository documentation or report reproducible technical issues through the GitHub Issues section.

Do not include confidential information when reporting problems.

---

## 14. Accessibility and Inclusive Learning

The toolkit is designed around a keyboard-operated, text-based interface.

Accessibility-oriented features include:

- Linear menu navigation.
- Descriptive input prompts.
- Text-based error messages.
- Guided parameter examples.
- Clearly labeled result blocks.
- Keyboard-based operation cancellation.
- Text-based hashing without requiring an external website.

You can copy results into an accessible document rather than relying exclusively on visual screenshots.

If your browser-based terminal presents accessibility difficulties, consider running the toolkit in a local terminal compatible with your assistive technology.

For formal coursework, contact your instructor when an accessible alternative is needed.

Compatibility may vary across operating systems, terminal applications, browsers, and assistive technologies.

---

## 15. Continue Learning

Use the accompanying repository resources to explore the historical and mathematical foundations of classical cryptography.

- `README.md` provides the technical overview and reference examples.
- `CLASSICAL_CIPHERS_NOTES.md` explains cipher history, operations, strengths, and limitations.
- `LAB_INSTRUCTIONS.md` provides structured learning activities.

Advanced learners may also inspect the Python source code to understand how the cryptographic algorithms are implemented.

Writing or modifying Python code is optional unless required by a separate assignment.

---

## Educational Purpose

The purpose of this toolkit is to help learners understand how cryptographic transformations work through direct experimentation.

By exploring historical ciphers, you can better appreciate:

- Encryption and decryption.
- Key selection and key management.
- Substitution and transposition.
- Cryptanalysis and brute-force attacks.
- Cryptographic hashing and data integrity.
- The security limitations of historical algorithms.
- The need for modern cryptographic standards.

Experiment with different messages and keys, observe the results, and reflect on why different techniques provide different levels of security.

---

## Author

**I. K. Nti**  
Assistant Professor – Information Technology

Information Security Assurance Labs  
For educational use only.
