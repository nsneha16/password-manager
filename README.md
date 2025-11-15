# 🔐 Secure Password Manager

A command-line password vault with AES-256 encryption, built to understand and implement data security concepts in practice.

## 💡 Motivation

With increasing data breaches and credential theft, I wanted to understand how password managers work under the hood. This project helped me learn:
- Symmetric encryption (Fernet/AES-256)
- Secure file handling
- Key management concepts
- Data privacy considerations

## ✨ Features

- **🔒 AES-256 Encryption** - Military-grade encryption via Fernet
- **💾 Secure Storage** - Passwords stored as encrypted ciphertext
- **🔑 Key Management** - Automatic encryption key generation
- **📝 CRUD Operations** - Add, view, search, and delete passwords
- **🛡️ Memory-Safe** - Data processed in RAM using StringIO (no plaintext on disk)
- **⚡ Lightweight** - CLI-based for quick access

## 🛠️ Technologies Used

- **Python 3.x** - Core language
- **Cryptography Library** - Fernet (AES-256 + HMAC-SHA256)
- **CSV** - Data storage format
- **io.StringIO** - In-memory data processing

## 🚀 Installation

### Prerequisites
```bash
Python 3.7 or higher
pip (Python package manager)
```

### Setup
```bash
# Clone the repository
git clone https://github.com/nsneha16/password-manager.git
cd password-manager

# Install dependencies
pip install -r requirements.txt

# Run the application
python password_manager.py
```

## 📖 Usage

### First Run
On first execution, the program automatically generates an encryption key (`secret.key`). 
⚠️ **Keep this file safe!** Without it, encrypted data cannot be recovered.

### Menu Options
```
1. ADD New Password     - Store credentials for a website
2. VIEW All Passwords   - Display all saved entries (auto-clears after 2 sec)
3. EXIT                 - Close application
4. SEARCH Password      - Find entry by website name
5. DELETE Password      - Remove an entry
```

### Example
```bash
$ python password_manager.py

====================================
PASSWORD MANAGER MENU
====================================
1. ADD New Password

ENTER THE WEBSITE: github.com
ENTER THE USERNAME: myusername
ENTER THE PASSWORD: ********
PASSWORD ADDED AND SAVED :)
```

## 🔒 Security Features

### Current Implementation
- ✅ **Encryption at Rest** - All passwords stored encrypted
- ✅ **No Plaintext Storage** - CSV data encrypted before disk write
- ✅ **In-Memory Processing** - StringIO prevents plaintext disk exposure
- ✅ **Auto Screen Clear** - Sensitive data auto-clears after viewing

### ⚠️ Security Limitations (Learning Project)
- Key stored in plaintext file (suitable for learning, not production)
- No master password authentication (planned feature)
- Single-user only
- No cloud backup

## 📚 What I Learned

### Technical Concepts
- **Symmetric Encryption**: Understanding Fernet (AES-128 CBC + HMAC SHA256)
- **Key Management**: Challenges in secure key storage
- **Data Serialization**: CSV encryption workflow
- **Memory Safety**: Why in-memory processing matters

### Challenges Faced
1. **Bytes vs Strings**: Learning when to encode/decode data
2. **Initialization Order**: Ensuring cipher exists before decryption
3. **Error Handling**: Managing file operations and encryption failures

### Future Improvements
- [ ] Master password with PBKDF2 key derivation
- [ ] Failed attempt counter (security feature)
- [ ] Password strength meter
- [ ] Password generator
- [ ] Export/import functionality
- [ ] GUI with Tkinter

## 🎓 Learning Resources

- [Cryptography.io Documentation](https://cryptography.io/)
- [Fernet Specification](https://github.com/fernet/spec)
- OWASP Password Storage Guidelines

## ⚠️ Disclaimer

This is a **learning project** to understand encryption concepts. For production use, consider established solutions like:
- [Bitwarden](https://bitwarden.com/) (Open-source)
- [KeePass](https://keepass.info/)
- [1Password](https://1password.com/)

## 👤 Author

**Sneha Namdeo**
- GitHub: [@nsneha16](https://github.com/nsneha16)
