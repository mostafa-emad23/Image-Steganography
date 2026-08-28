# 🔐 Image Steganography — Hidden Message

A simple Python project that uses **LSB (Least Significant Bit) steganography** to hide a text message inside an image and extract it later.

## 📌 About the Project

**Steganography** is the technique of hiding information inside another file in a way that does not visibly reveal the presence of the hidden information.

This project hides a text message inside an image by modifying the **least significant bits (LSB)** of the image's RGB color channels.

The resulting image looks almost identical to the original image, while the hidden message can be extracted using the same Python script.

## ⚙️ How It Works

Each pixel in an RGB image contains three color channels:

* **R** → Red
* **G** → Green
* **B** → Blue

Each channel is represented by a numerical value. The program changes only the **least significant bit** of these values to store the message.

For example:

```text
Original:  10110100
Modified:  10110101
                         ↑
                        LSB
```

The change is very small, so it is generally not noticeable when viewing the image.

### Message Storage

The program first stores the message length using **32 bits**, followed by the message itself encoded as UTF-8 bytes.

```text
[ 32-bit message length ][ message data ]
```

## 🛠️ Technologies Used

* Python
* Pillow (PIL)
* UTF-8 Encoding
* Binary / Bit Manipulation
* Command-Line Interface

## 📂 Project Structure

```text
Hidden-message/
│
├── README.md
├── pyyhon_hide_message.py
├── input.png
└── output.png
```

> `input.png` is the original image, while `output.png` contains the hidden message.

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/mostafa-emad23/Hidden-message.git
```

Navigate to the project directory:

```bash
cd Hidden-message
```

Install the required dependency:

```bash
pip install Pillow
```

## 💻 Usage

### Hide a Message

Use the `embed` command:

```bash
python pyyhon_hide_message.py embed input.png output.png "Hello, this is a secret message!"
```

This creates:

```text
output.png
```

containing the hidden message.

### Extract a Message

Use the `extract` command:

```bash
python pyyhon_hide_message.py extract output.png
```

The program will display:

```text
Extracted message:
Hello, this is a secret message!
```

## 🖼️ Example

### Input Image

The original image is used as the input:

```text
input.png
```

### Output Image

The output image contains the hidden message:

```text
output.png
```

The visual difference between the original and stego image should be very small because only the least significant bits of the RGB channels are modified.

## 📊 Image Capacity

The available capacity is calculated as:

```text
Width × Height × 3 bits
```

because the program uses one bit from each of the **R, G, and B** channels.

The program automatically checks whether the message is too large for the selected image.

## ⚠️ Limitations

* The project works with **PNG output** to avoid lossy compression.
* JPEG images should not be used as the final stego image because JPEG compression can modify pixel values and destroy the hidden data.
* The message is hidden sequentially starting from the first pixel.
* This implementation does not encrypt the message; anyone who knows the extraction method can potentially recover it.

## 🎯 Project Purpose

This project was created to demonstrate practical concepts in:

* Image processing
* Computer vision fundamentals
* Binary data representation
* Bitwise operations
* File handling
* Python programming

## 👨‍💻 Author

**Mostafa Emad**

GitHub: [@mostafa-emad23](https://github.com/mostafa-emad23)

