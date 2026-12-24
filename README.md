# QR Code Generator

A simple Python GUI application that generates QR codes from user-provided text or URLs.

## About the Project

This project allows users to enter text or a URL and generate a corresponding QR code. The generated QR code can be previewed in the application and saved as a PNG image.

The application is built using Python's Tkinter library for the graphical interface and PyQRCode for QR code generation.

## Features

- Generate QR codes from text or URLs.
- Preview the generated QR code.
- Save QR codes as PNG images.
- Clear the input and generated QR code.
- Display messages for user actions and empty input.

## Technologies Used

- Python
- Tkinter – GUI development
- PyQRCode – QR code generation
- PyPNG – PNG image rendering

## How to Run

1. Clone or download this repository.
2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:

   ```bash
   python qr_generator.py
   ```

## Requirements
1. PyQRCode
2. pypng

## How It Works

1. The user enters text or a URL.
2. PyQRCode converts the input into a QR code.
3. The generated QR code is displayed in the application.
4. The user can save it as a PNG image.

## What I Learned

- Basics of QR code generation.
- Difference between static and dynamic QR codes.
- Creating graphical interfaces using Tkinter.
- Handling user input and button events.
- Generating and saving PNG images.
- Using Python libraries in a practical application.

## Future Improvements

- Add customization options for QR code size and colors.
- Support different QR code formats.
- Improve the user interface.
- Explore dynamic QR code generation.

## Acknowledgement

This project was developed as a learning exercise with AI assistance. I used AI to help with implementation and am working on understanding the concepts and code behind it.
