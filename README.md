

## 📌 Project Objectives

The primary objectives of CryptoLabX are:

- Understand fundamental concepts of cryptography and information security.
- Implement classical and modern encryption algorithms.
- Perform cryptanalysis using statistical and computational techniques.
- Understand common software security vulnerabilities.
- Explore practical cryptographic attacks and their countermeasures.
- Implement and evaluate cryptographic algorithms.
- Analyze pseudo-random number generators and their security limitations.
- Use Static Application Security Testing (SAST) tools to identify and remediate vulnerabilities.

---

## 📚 Laboratory Assignments

### 1. Shift Cipher – Cryptanalysis

**Objective:** Implement the Shift Cipher and perform cryptanalysis using different techniques.

**Topics Covered:**
- Shift Cipher encryption and decryption.
- Brute-force attack.
- Dictionary-based scoring.
- Chi-Square statistical analysis.
- Comparison of predicted keys.
- Failure analysis and observations.

**Techniques Used:**
- Exhaustive key search.
- English dictionary matching.
- Letter frequency analysis.
- Chi-Square analysis.

### 2. Monoalphabetic Substitution Cipher and Cryptanalysis

**Objective:** Implement a Monoalphabetic Substitution Cipher and recover plaintext using frequency and pattern analysis.

**Topics Covered:**
- Encryption and decryption.
- Letter-frequency analysis.
- Percentage frequency calculation.
- One-letter, two-letter, and three-letter word analysis.
- Repeated word and letter pattern analysis.
- Iterative substitution recovery.
- Key reconstruction and verification.

**Major Functions:**
- `frequency_analysis()`
- `word_frequency_analysis()`
- `pattern_analysis()`
- `apply_substitution()`
- `display_partial_plaintext()`
- `verify_solution()`

### 3. Vigenère Cipher Cryptanalysis Using Kasiski Examination

**Objective:** Recover the probable key and plaintext of a Vigenère-encrypted message without knowing the original key.

**Topics Covered:**
- Vigenère encryption and decryption.
- Kasiski Examination.
- Repeated pattern identification.
- Distance calculation and GCD.
- Index of Coincidence (IC).
- Frequency analysis.
- Key-length estimation.
- Key recovery and plaintext verification.

**Major Functions:**
- `clean_ciphertext()`
- `find_repeated_patterns()`
- `calculate_distances()`
- `find_factors()`
- `kasiski_analysis()`
- `calculate_ic()`
- `split_into_groups()`
- `frequency_analysis()`
- `find_shift()`
- `find_key()`
- `vigenere_decrypt()`
- `vigenere_encrypt()`
- `verify()`

### 4. Playfair Cipher

**Objective:** Implement Playfair Cipher encryption and decryption using a 5×5 key matrix.

**Topics Covered:**
- Key matrix generation.
- I/J combination.
- Plaintext preprocessing.
- Digraph formation.
- Repeated-letter handling.
- Same-row encryption rule.
- Same-column encryption rule.
- Rectangle encryption rule.
- Decryption.
- Digraph frequency analysis.
- Encryption and decryption verification.

**Major Functions:**
- `generate_key_matrix()`
- `prepare_plaintext()`
- `create_digraphs()`
- `playfair_encrypt()`
- `playfair_decrypt()`
- `digraph_frequency()`
- `verify()`

### 5. Padding Oracle Attack

**Objective:** Understand and demonstrate how an attacker can recover plaintext from AES-CBC ciphertext by exploiting a padding oracle, without knowing the encryption key.

**Topics Covered:**
- AES-CBC encryption mode.
- PKCS#7 padding.
- Padding oracle vulnerability.
- Ciphertext block manipulation.
- Byte-by-byte plaintext recovery.
- Oracle query counting.
- Attack verification.
- Security recommendations.

**Key Concepts:**
- CBC mode of operation.
- XOR manipulation.
- Valid and invalid padding responses.
- Chosen-ciphertext attack.
- Authenticated encryption as a countermeasure.

### 6. Cryptographic Prime Generation Using Miller–Rabin

**Objective:** Generate a probable prime number of 512-bit length using the Miller–Rabin primality test.

**Topics Covered:**
- Random odd candidate generation.
- Binary representation and bit length.
- Miller–Rabin primality testing.
- Modular exponentiation.
- Witness selection.
- Multiple testing rounds.
- Probabilistic primality verification.
- Independent primality checking.

**Experimental Results:**
- Generated prime candidate.
- Actual bit length.
- Number of candidates tested.
- Number of Miller–Rabin rounds.
- Execution time.
- Independent verification.

### 7. Operating System Random Number Generation Analysis

**Objective:** Evaluate operating-system random number generation mechanisms and investigate their suitability for cryptographic applications.

**Random Number Sources:**
- Linux `/dev/urandom`
- OpenSSL `rand` utility.
- Windows CNG or .NET cryptographic random number API.

**Topics Covered:**
- Generation of at least 1 MB random data.
- Byte-frequency distribution.
- Bit distribution.
- Repeated pattern analysis.
- Serial correlation.
- Statistical testing.
- Linux and Windows random number generation mechanisms.
- Cryptographic security of random number generators.

### 8. MT19937 Stream Cipher and Predictable Token Attack

**Objective:** Understand why a statistical pseudo-random number generator is unsuitable for cryptographic applications.

**Part A – MT19937 Stream Cipher**
- MT19937 implementation.
- Keystream generation.
- XOR-based encryption and decryption.
- Known-plaintext attack.
- Generation of plaintext with a known sequence.
- Brute-force recovery of a 16-bit seed.
- Full plaintext verification.

**Part B – Predictable Password Reset Tokens**
- Timestamp-based seed generation.
- 16-byte token generation.
- Unix timestamp analysis.
- Timestamp brute-force attack.
- Token prediction.
- Recovered timestamp verification.

**Security Concepts:**
- Pseudo-Random Number Generators (PRNG).
- Seed recovery.
- Known-plaintext attacks.
- Predictable token generation.
- Cryptographically Secure PRNGs (CSPRNGs).

### 9. Secure Application Development – Assignment 3

**Objective:** Develop a small application containing intentionally introduced security vulnerabilities to understand common software security weaknesses.

The application is selected according to the assigned group number and the provided application allocation table.

**Possible Application Types:**
- ATM System
- Online Banking
- Hospital Management System
- Library Management System
- Drone Control System
- Cryptocurrency Wallet
- Student Portal
- E-Commerce Website
- Password Manager
- IoT Device Management

**Possible Vulnerabilities:**
- SQL Injection.
- Cross-Site Scripting (XSS).
- Broken Access Control.
- Hardcoded Credentials.
- Improper Input Validation.
- Missing Authentication.
- Information Leakage.
- Insecure File Handling.

The application demonstrates core functionalities and intentionally introduced vulnerabilities for educational security testing.

### 10. SAST-Based Security Analysis and Vulnerability Remediation – Assignment 4

**Objective:** Use Static Application Security Testing (SAST) to identify, analyze, and remediate vulnerabilities in the application developed in Assignment 3.

**Topics Covered:**
- SAST tool installation and configuration.
- Source-code vulnerability scanning.
- Identification of reported security issues.
- Vulnerability categorization and severity analysis.
- True Positive (TP) identification.
- False Positive (FP) analysis.
- Missed Vulnerability (MV) identification.
- Manual vulnerability verification.
- Vulnerability remediation.
- Before-and-after scan comparison.
- Security verification after fixing vulnerabilities.

**Required Reports:**
- `sast_initial_report.pdf`
- `vulnerability_analysis.pdf`
- `remediation_report.pdf`

---

## 🛠️ Technologies and Tools

The following technologies and tools are used across the laboratory assignments, depending on the implementation:

| Category | Technologies / Tools |
|---|---|
| Programming Languages | Python, C, C++ |
| Classical Cryptography | Shift, Playfair, Vigenère, Monoalphabetic |
| Modern Cryptography | AES, AES-CBC |
| Cryptanalysis | Brute Force, Frequency Analysis, Kasiski, Chi-Square |
| Mathematical Algorithms | Miller–Rabin, GCD, Modular Arithmetic |
| Random Number Generation | MT19937, Linux `/dev/urandom`, OpenSSL, Windows CNG |
| Security Testing | SAST Tools |
| Version Control | Git and GitHub |
| Documentation | Markdown, PDF, Laboratory Notebook |

---

## 📂 Repository Structure

## 📂 Repository Structure


CryptoLabX/
│
├── MT19937_Predictable_Token_Attack/
│   └── Predictable password reset token attack
│
├── MT19937_Stream_Cipher/
│   └── MT19937 stream cipher and seed recovery
│
├── OS_Random_Number_Analysis/
│   └── Operating system random number generation analysis
│
├── analysis/
│   └── Statistical and cryptographic analysis
│
├── attacks/
│   └── Cryptanalysis and practical attack implementations
│
├── classical/
│   └── Classical cipher implementations
│
├── math/
│   └── Mathematical algorithms and number theory
│
├── modern/
│   └── Modern cryptographic algorithms
│
├── outputs/
│   └── Generated outputs and experimental results
│
├── secure_application/
│   ├── src/
│   ├── reports/
│   ├── screenshots/
│   ├── sast/
│   │   ├── config/
│   │   └── raw_output/
│   ├── outputs/
│   ├── testcases/
│   └── README.md
│
├── tests/
│   └── Test cases and verification
│
├── utils/
│   └── Helper functions and utilities
│
├── vigenere/
│   └── Vigenère cipher and cryptanalysis
│
├── .gitignore
├── README.md
├── log.txt
├── main.py
└── padding_oracle_submission.zip


*Note: Individual directories contain their respective source files, documentation, test cases, and experimental outputs.*

*Note: The structure represents the recommended organization. Individual folders contain the corresponding implementation files, reports, test cases, and outputs.*

---

## 🧪 Testing and Verification

The implementations include appropriate testing and verification wherever applicable:

- Encryption and decryption consistency.
- Brute-force key recovery.
- Dictionary scoring comparison.
- Statistical frequency analysis.
- Key-length estimation.
- Re-encryption verification.
- Recovered plaintext validation.
- Prime number verification.
- Randomness statistical analysis.
- Oracle query measurement.
- Before-and-after SAST comparison.

---

## 📖 Learning Outcomes

Through these laboratory assignments, the following concepts are explored:

1. Understanding classical and modern cryptographic algorithms.
2. Implementing encryption and decryption techniques.
3. Understanding cryptanalysis and key recovery.
4. Applying statistical techniques to encrypted data.
5. Understanding practical cryptographic vulnerabilities.
6. Demonstrating padding oracle and predictable-token attacks.
7. Generating probable primes using Miller–Rabin.
8. Evaluating operating-system random number generators.
9. Understanding the limitations of non-cryptographic PRNGs.
10. Identifying and remediating software vulnerabilities using SAST.

---

## 🔒 Security Disclaimer

This repository is developed strictly for academic and educational purposes as part of Cryptography Laboratory coursework.

All vulnerability demonstrations, cryptographic attacks, and security experiments are intended to be performed on self-developed applications, generated ciphertexts, and simulated environments.

The intentionally vulnerable application is designed for controlled laboratory testing and should not be deployed in a production environment.

---

## 👥 Contributors

**Course:** Cryptography Laboratory  
**Project:** CryptoLab_group11 
**Institution:** Malaviya National Institute of Technology Jaipur  
**Academic Work:** Laboratory Assignment

---

## 📌 Conclusion

CryptoLabX provides practical exposure to cryptographic algorithms, cryptanalysis techniques, security attacks, random number generation, and secure software development.

The repository combines theoretical understanding with hands-on implementation, testing, vulnerability analysis, and remediation to develop a strong foundation in cryptography and information security.

**Repository:** CryptoLabX
