# QR Code Generator 🔳

A simple Python project that generates a QR code from any URL and saves it as a `.png` image.

---

## 📌 Features

- Takes a URL as input from the user
- Asks for a filename to save the QR code
- Automatically appends `.png` if not provided
- Saves the generated QR code image in the project directory

---

## 🛠️ Tech Stack & Libraries

This project is written in **Python** and uses the following libraries:

- [`qrcode`](https://pypi.org/project/qrcode/) – to generate QR codes
- [`Pillow`](https://pypi.org/project/Pillow/) (PIL) – used internally by `qrcode` to handle image creation

You can install everything with:

```bash
pip install "qrcode[pil]" pillow
