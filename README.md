# HackQuest Season 10 – Round 1 Writeups

This repository contains my official **HackQuest Season 10 – Round 1** challenge solutions and technical writeups.  
All challenges were solved individually using ethical hacking principles, with a focus on clear methodology, reproducibility, and proper documentation.

---

## 📌 Contest Overview

- **Contest**: HackQuest Season 10 – Round 1  
- **Contest Date**: 13 December 2025  
- **Participant**: Anubhav Pandey  
- **University**: Mahatma Jyotiba Phule Rohilkhand University, Bareilly  
- **Core Domains**: Cryptography, Digital Forensics, Steganography, Log Analysis  



## 🏁 Challenges Solved

### 1️⃣ Area 64
- **Category**: Encoding / Forensics  
- **Technique**: Base64 decoding  
- **Summary**: Extracted encoded data from a text file and decoded it to recover the flag.

---

### 2️⃣ SMALL-E
- **Category**: Cryptography (RSA)  
- **Technique**: Low public exponent attack (e = 3)  
- **Tools**: Python 3.9, `gmpy2`, `pycryptodome`  
- **Summary**: Exploited insecure RSA configuration by computing the integer cube root of the ciphertext.

---

### 3️⃣ Hidden Layers
- **Category**: Steganography  
- **Technique**: Hidden data extraction from images  
- **Summary**: Identified and decoded concealed information embedded inside an image file.

---

### 4️⃣ Seeds of Time
- **Category**: Cryptography  
- **Technique**: Time-seeded PRNG brute force  
- **Concept**: Insecure use of `random.seed(time.time())`  
- **Summary**: Brute-forced Unix timestamps to reconstruct the XOR keystream and decrypt the ciphertext.

---

### 5️⃣ Paper Scripts
- **Category**: Digital Forensics  
- **Technique**: PDF JavaScript extraction and deobfuscation  
- **Tools**: Python (`pypdf`)  
- **Summary**: Extracted embedded JavaScript from a PDF and decoded hexadecimal escape sequences to recover the flag.

---

### 6️⃣ Address Abyss
- **Category**: Log Analysis / Forensics  
- **Technique**: Regex-based filtering and index-based reconstruction  
- **Summary**: Parsed IPv4 and IPv6-like log entries, reconstructed the ordered character sequence, and recovered the final flag.

---

## 🧭 MITRE ATT&CK Mapping (Conceptual)

| Challenge        | Technique ID | Technique Name                  |
|------------------|--------------|---------------------------------|
| Area 64          | T1140        | Deobfuscate / Decode Files      |
| SMALL-E          | T1600        | Cryptanalysis                   |
| Hidden Layers    | T1027        | Obfuscated Files or Information |
| Seeds of Time    | T1600        | Weak Cryptography               |
| Paper Scripts    | T1059        | Command and Script Interpretation |
| Address Abyss    | T1005        | Data from Local System          |

> This mapping is **conceptual** and included for learning and defensive analysis only.

---

## 🛠 Tools & Technologies

- **Language**: Python 3.9  
- **Libraries**: `gmpy2`, `pycryptodome`, `pypdf`  
- **Tools**: Visual Studio Code, decoding and analysis utilities  
- **OS**: Windows  

---

## 📖 Methodology

Each challenge followed a structured approach:
1. Artifact extraction and inspection  
2. Identification of encoding, cryptographic weakness, or hidden structure  
3. Script-based or tool-assisted analysis  
4. Validation using known flag formats  
5. Documentation with evidence  

This ensures clarity, reproducibility, and forensic correctness.

---

## ⚠️ Disclaimer

All techniques demonstrated in this repository were used **strictly for educational purposes** within a legitimate cybersecurity competition.  
These methods must not be applied to real-world systems without explicit authorization.

---

## 📬 Author

**Anubhav Pandey**  
Cybersecurity & Ethical Hacking Enthusiast  
HackQuest Season 10 Participant


