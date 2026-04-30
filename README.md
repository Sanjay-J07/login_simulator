# 🔓 Brute Force Login Simulator

## 📌 Description

A Python-based simulation of a brute force attack on a login system. This project demonstrates how attackers attempt multiple passwords to gain unauthorized access and highlights the importance of strong passwords.

---

## 🚀 Features

* 🔐 Simulated login system
* 🔁 Automated password attempts (wordlist attack)
* ⏱️ Delay between attempts for realism
* 📂 Supports external password list file
* ❌ Detects incorrect attempts
* ✅ Stops when password is found

---

## 🧠 How It Works

1. A correct password is predefined in the system
2. Program loads a list of possible passwords
3. Each password is tried one by one
4. If a match is found → access granted
5. If not found → attack fails

---

## 🛠️ Technologies Used

* Python
* File Handling
* Looping & Conditional Logic

---

## ▶️ How to Run

```bash
python brute_force.py
```

---

## 🧪 Sample Output

```
Trying: 1234
❌ Wrong password

Trying: admin
❌ Wrong password

Trying: admin123
✅ Password found: admin123
```

---

## 📘 What You Learn

* Brute force attack concept
* Wordlist-based password cracking
* Importance of strong passwords
* Basics of authentication systems

---

## ⚠️ Disclaimer

This project is for educational purposes only.
Do not use this tool on real systems without permission.

---

## 🔮 Future Improvements

* Add account lock mechanism
* Implement rate limiting
* Build GUI login system
* Add CAPTCHA simulation

---

## 👨‍💻 Author

Sanjay
