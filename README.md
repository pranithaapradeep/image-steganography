# Image Encryption using Steganography

A Python desktop application that securely hides encrypted text inside images using the Least Significant Bit (LSB) steganography technique.

## Project Description

This application allows users to:
- Select an image file (PNG, JPG, JPEG, BMP, TIFF)
- Enter secret text to hide
- Embed encrypted text into the image using LSB steganography
- Save the stego-image (visually identical to original)
- Extract and decrypt hidden messages from stego-images

## Algorithm Explanation

### LSB Steganography Process

1. **Text Encryption**: Secret text is encrypted using Base64 encoding
2. **Binary Conversion**: Encrypted text is converted to binary format
3. **Delimiter Addition**: A delimiter (`###END###`) is appended to detect message end
4. **LSB Embedding**: Each bit of the binary message is embedded into the least significant bit of image pixels (R, G, B channels)
5. **Image Saving**: Modified image is saved as a new file

### Extraction Process

1. **LSB Extraction**: Extract least significant bits from each pixel channel
2. **Binary to Text**: Convert extracted binary data back to text
3. **Delimiter Detection**: Find delimiter to identify actual message
4. **Decryption**: Decode Base64 encrypted message to get original text

## Features

- **Simple GUI**: Clean Tkinter interface
- **Image Support**: Multiple image formats (PNG, JPG, JPEG, BMP, TIFF)
- **Text Encryption**: Base64 encoding for basic security
- **Visual Integrity**: Output image looks identical to original
- **Error Handling**: Comprehensive error messages and validation
- **Message Extraction**: Easy extraction with popup display

## File Structure

```
imageencryption/
├── image_steganography.py    # Main application file
├── requirements.txt          # Python dependencies
└── README.md                # Project documentation
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd imageencryption
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python image_steganography.py
   ```

## How to Use

### Hiding Text in Image

1. **Launch Application**: Run `python image_steganography.py`
2. **Select Image**: Click "Select Image" and choose your image file
3. **Enter Text**: Type your secret message in the text area
4. **Hide Text**: Click "Hide Text in Image"
5. **Save**: Choose location to save the stego-image
6. **Success**: Application confirms successful embedding

### Extracting Hidden Text

1. **Extract Text**: Click "Extract Text from Image"
2. **Select Stego-Image**: Choose the image containing hidden text
3. **View Message**: Hidden text appears in a popup window

## Technical Details

### Dependencies
- **Tkinter**: GUI framework (built-in with Python)
- **Pillow (PIL)**: Image processing library
- **Base64**: Text encryption (built-in with Python)

### Key Functions

- `text_to_binary()`: Converts text to binary representation
- `binary_to_text()`: Converts binary back to text
- `encrypt_text()`: Base64 encryption
- `decrypt_text()`: Base64 decryption
- `embed_text_in_image()`: LSB steganography embedding
- `extract_text_from_image()`: LSB steganography extraction

### Security Features

- **Base64 Encryption**: Basic text encryption before embedding
- **Delimiter Detection**: Ensures accurate message extraction
- **Error Handling**: Prevents crashes and provides user feedback

## Limitations

- **Image Size**: Image must be large enough to hold the message
- **Format Support**: Best results with PNG format (lossless)
- **Basic Encryption**: Uses Base64 (not cryptographically secure)
- **Single Message**: One message per image

## Future Enhancements

### Security Improvements
- **Advanced Encryption**: Implement AES or RSA encryption
- **Password Protection**: Add password-based encryption
- **Digital Signatures**: Verify message authenticity

### Feature Additions
- **Multiple Messages**: Support for multiple hidden messages
- **Audio Steganography**: Hide text in audio files
- **Batch Processing**: Process multiple images at once
- **Compression**: Compress text before embedding

### User Interface
- **Image Preview**: Show selected image in GUI
- **Progress Bar**: Display embedding/extraction progress
- **Drag & Drop**: Drag and drop image selection
- **Theme Support**: Dark/light theme options

### Advanced Features
- **LSB Variants**: Implement different LSB techniques
- **Frequency Domain**: Use DCT or DWT for embedding
- **Steganalysis Detection**: Detect if image contains hidden data
- **Mobile App**: Create mobile version using Kivy

## Academic Context

This project is suitable for:
- **Computer Science Projects**: Demonstrates cryptography and image processing
- **Information Security Courses**: Shows practical steganography implementation
- **Digital Image Processing**: Illustrates pixel manipulation techniques
- **Software Engineering**: Showcases GUI development and project structure

## License

This project is created for educational purposes. Feel free to use and modify for academic projects.

## Troubleshooting

### Common Issues

1. **"Image too small" error**: Use a larger image or shorter text
2. **"No hidden message found"**: Ensure you're using the correct stego-image
3. **Import errors**: Install Pillow using `pip install Pillow`
4. **GUI not appearing**: Ensure Tkinter is installed (usually built-in)

### Support

For issues or questions:
1. Check that all dependencies are installed
2. Verify Python version (3.7+)
3. Ensure image files are not corrupted
4. Try with different image formats (PNG recommended)

---

**Note**: This implementation uses basic encryption suitable for educational purposes. For production use, implement stronger encryption methods.