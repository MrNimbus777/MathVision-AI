# MathVision-AI

**University Project** – An application for recognizing and evaluating simple math expressions from images.

---

## Overview

This app allows you to send a grayscale image containing a simple math expression (like `2 + 3 * 4`) to a model. The model then returns:  
1. The recognized string expression  
2. The evaluation result

You can choose between two implementations of the "model API":

- **Desktop Python app** using Tkinter  
- **Web server** with a simple drawing interface

---

## Features

- Recognizes handwritten or printed simple math expressions  
- Evaluates the expression automatically  
- Two modes of use: Desktop (Python) and Web (C++)  
- Easy-to-use interface for both implementations

---

## Installation & Usage

### 1. Python Desktop App

**Requirements:**  
- Python 3.x  
- PyTorch

**Steps:**  
1. Download the repository  
2. Install Python and PyTorch  
3. Launch ```py .\main.py```
4. Draw image of a math expression  
5. Get the recognized expression and evaluation

<img width="1003" height="371" alt="image" src="https://github.com/user-attachments/assets/ccf34a7f-4708-4fb0-8b4c-aeafb69163eb" />


### 2. C++ Web Server

**Requirements:**  
- C++ compiler  
- C++17 standard compatible

**Steps:**  
1. Download the repository
2. Launch the server using web.bat on Windows
3. Open the web interface and draw your expression

<img width="1750" height="742" alt="image" src="https://github.com/user-attachments/assets/8fef35e7-e0f0-4104-8063-0fc854509426" />

> More detailed instructions are available on the [CRouter wiki](https://github.com/MrNimbus777/CRouter/wiki).

---

## How It Works

1. **Input** – A grayscale image of a math expression  
2. **Recognition** – The model detects numbers and operators  
3. **Output** – Returns a string of the expression and the computed result

---

## Technologies Used

- Python 3.x  
- Tkinter (desktop GUI)  
- PyTorch (model inference)  
- C++ (web server implementation)

---

## Future Improvements

- Support for more complex expressions (exponents, math functions)  
- Improved accuracy for handwritten input
