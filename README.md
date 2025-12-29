CODTECH Cyber Security Internship – Task 4
Advanced AES-256 File Encryption & Decryption Tool (Python)
This project is developed as part of the CODTECH Cyber Security Internship – Task 4.
The objective of this task is to build an advanced file encryption and decryption tool using AES-256 encryption to securely protect files from unauthorized access.

📌 Task Objective
Implement secure file encryption and decryption
Use AES-256 (Advanced Encryption Standard)
Protect sensitive data at rest
Understand cryptography fundamentals and secure key handling

🛡️ Key Features
Uses AES-256 encryption (industry-grade security)
Secure encrypt & decrypt menu-driven CLI
Automatically generates encrypted files (.enc)
Successfully verifies file integrity during decryption
Beginner-friendly and well-structured code
Prevents unauthorized file access

🛠️ Tools & Technologies Used
Python 3
PyCryptodome library
AES Encryption (EAX Mode)
Command Line Interface (CLI)
Windows / Linux Terminal

⚙️ How the Tool Works
User selects Encrypt or Decrypt
During encryption:
File data is encrypted using AES-256
Output is saved as a .enc encrypted file
During decryption:
Encrypted file is verified and decrypted
Original content is restored securely

🚀 How to Run the Tool
1️⃣ Install Required Library
pip install pycryptodome

2️⃣ Navigate to Project Folder
cd CODTECH_CS_TASK4
3️⃣ Run the Program
python encrypt_decrypt.py

🧪 Example Usage
🔐 Encryption
1. Encrypt File
2. Decrypt File
Enter your choice (1/2): 1
Enter file name to encrypt: sample.txt
Encrypted file saved as: sample.txt.enc

🔓 Decryption
Enter your choice (1/2): 2
Enter encrypted file name (.enc): sample.txt.enc
Decrypted file saved as: decrypted_sample.txt

📂 Project Structure
CODTECH_CS_TASK4/
│
├── encrypt_decrypt.py
├── sample.txt
├── sample.txt.enc
├── decrypted_sample.txt
├── Screenshots/
├── CODTECH INTERNSHIP – TASK 4 REPORT.docx
├── README.md
└── LICENSE

📸 Proof of Execution
Screenshots showing successful encryption and decryption are included in the repository for verification.

🎓 Learning Outcomes
Practical understanding of AES-256 encryption
Hands-on cryptography implementation
Secure file handling concepts
CLI-based security tool development
Importance of integrity verification (MAC)

⚠️ Disclaimer
This tool is created only for educational purposes as part of a cybersecurity internship.
Do not use it for illegal or unauthorized activities.

👩‍💻 Author
Priyadharshini L
Cyber Security Intern – CODTECH
