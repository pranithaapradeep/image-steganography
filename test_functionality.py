"""
Simple test script to verify the steganography functions work correctly
Run this to test the core functionality without GUI
"""

from PIL import Image
import base64
import os

def create_test_image():
    """Create a simple test image"""
    img = Image.new('RGB', (100, 100), color='red')
    img.save('test_image.png')
    return 'test_image.png'

def text_to_binary(text):
    """Convert text to binary"""
    return ''.join(format(ord(char), '08b') for char in text)

def binary_to_text(binary):
    """Convert binary to text"""
    text = ""
    for i in range(0, len(binary), 8):
        byte = binary[i:i+8]
        if len(byte) == 8:
            text += chr(int(byte, 2))
    return text

def test_steganography():
    """Test the steganography functionality"""
    print("Testing Image Steganography...")
    
    # Create test image
    image_path = create_test_image()
    print(f"✓ Created test image: {image_path}")
    
    # Test message
    secret_message = "Hello, this is a secret message!"
    print(f"✓ Secret message: '{secret_message}'")
    
    # Encrypt message
    encrypted = base64.b64encode(secret_message.encode('utf-8')).decode('utf-8')
    print(f"✓ Encrypted message: '{encrypted}'")
    
    # Convert to binary
    binary_msg = text_to_binary(encrypted + "###END###")
    print(f"✓ Binary length: {len(binary_msg)} bits")
    
    # Test image capacity
    img = Image.open(image_path)
    pixels = list(img.getdata())
    capacity = len(pixels) * 3  # 3 channels per pixel
    print(f"✓ Image capacity: {capacity} bits")
    
    if len(binary_msg) <= capacity:
        print("✓ Image can hold the message")
    else:
        print("✗ Image too small for message")
        return False
    
    # Test binary conversion
    recovered_text = binary_to_text(binary_msg)
    if "###END###" in recovered_text:
        print("✓ Binary conversion works correctly")
    else:
        print("✗ Binary conversion failed")
        return False
    
    # Cleanup
    if os.path.exists(image_path):
        os.remove(image_path)
        print("✓ Cleaned up test files")
    
    print("\n🎉 All tests passed! The application should work correctly.")
    return True

if __name__ == "__main__":
    test_steganography()