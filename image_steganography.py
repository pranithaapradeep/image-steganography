"""
Image Encryption using Steganography
A Python desktop application that hides encrypted text inside images using LSB technique.
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import base64
import os

class ImageSteganography:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Encryption using Steganography")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        self.image_path = None
        self.delimiter = "###END###"
        
        self.setup_gui()
    
    def setup_gui(self):
        """Setup the main GUI interface"""
        # Title
        title_label = tk.Label(self.root, text="Image Steganography Tool", 
                              font=("Arial", 16, "bold"), fg="darkblue")
        title_label.pack(pady=10)
        
        # Main frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # Image selection section
        img_frame = tk.LabelFrame(main_frame, text="Image Selection", font=("Arial", 10, "bold"))
        img_frame.pack(fill="x", pady=5)
        
        tk.Button(img_frame, text="Select Image", command=self.select_image,
                 bg="lightblue", font=("Arial", 10)).pack(pady=10)
        
        self.img_label = tk.Label(img_frame, text="No image selected", fg="gray")
        self.img_label.pack(pady=5)
        
        # Text input section
        text_frame = tk.LabelFrame(main_frame, text="Secret Message", font=("Arial", 10, "bold"))
        text_frame.pack(fill="both", expand=True, pady=5)
        
        self.text_area = tk.Text(text_frame, height=8, wrap=tk.WORD, font=("Arial", 10))
        scrollbar = tk.Scrollbar(text_frame, orient="vertical", command=self.text_area.yview)
        self.text_area.configure(yscrollcommand=scrollbar.set)
        
        self.text_area.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar.pack(side="right", fill="y")
        
        # Buttons section
        btn_frame = tk.Frame(main_frame)
        btn_frame.pack(fill="x", pady=10)
        
        tk.Button(btn_frame, text="Hide Text in Image", command=self.encode_message,
                 bg="green", fg="white", font=("Arial", 11, "bold")).pack(side="left", padx=5)
        
        tk.Button(btn_frame, text="Extract Text from Image", command=self.decode_message,
                 bg="orange", fg="white", font=("Arial", 11, "bold")).pack(side="right", padx=5)
    
    def select_image(self):
        """Allow user to select an image file"""
        file_types = [("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff")]
        self.image_path = filedialog.askopenfilename(filetypes=file_types)
        
        if self.image_path:
            filename = os.path.basename(self.image_path)
            self.img_label.config(text=f"Selected: {filename}", fg="green")
        else:
            self.img_label.config(text="No image selected", fg="gray")
    
    def text_to_binary(self, text):
        """Convert text to binary representation"""
        return ''.join(format(ord(char), '08b') for char in text)
    
    def binary_to_text(self, binary):
        """Convert binary to text"""
        text = ""
        for i in range(0, len(binary), 8):
            byte = binary[i:i+8]
            if len(byte) == 8:
                text += chr(int(byte, 2))
        return text
    
    def encrypt_text(self, text):
        """Simple encryption using Base64 encoding"""
        encoded_bytes = base64.b64encode(text.encode('utf-8'))
        return encoded_bytes.decode('utf-8')
    
    def decrypt_text(self, encrypted_text):
        """Decrypt Base64 encoded text"""
        try:
            decoded_bytes = base64.b64decode(encrypted_text.encode('utf-8'))
            return decoded_bytes.decode('utf-8')
        except:
            return encrypted_text  # Return as-is if decryption fails
    
    def embed_text_in_image(self, image_path, secret_text, output_path):
        """Embed secret text into image using LSB steganography"""
        try:
            # Open image and convert to RGB
            img = Image.open(image_path).convert('RGB')
            pixels = list(img.getdata())
            
            # Encrypt the text
            encrypted_text = self.encrypt_text(secret_text)
            
            # Add delimiter to detect end of message
            message_with_delimiter = encrypted_text + self.delimiter
            
            # Convert to binary
            binary_message = self.text_to_binary(message_with_delimiter)
            
            # Check if image can hold the message
            if len(binary_message) > len(pixels) * 3:
                raise ValueError("Image too small to hold the message")
            
            # Embed message in LSB of pixels
            data_index = 0
            modified_pixels = []
            
            for pixel in pixels:
                r, g, b = pixel
                
                # Modify red channel
                if data_index < len(binary_message):
                    r = (r & 0xFE) | int(binary_message[data_index])
                    data_index += 1
                
                # Modify green channel
                if data_index < len(binary_message):
                    g = (g & 0xFE) | int(binary_message[data_index])
                    data_index += 1
                
                # Modify blue channel
                if data_index < len(binary_message):
                    b = (b & 0xFE) | int(binary_message[data_index])
                    data_index += 1
                
                modified_pixels.append((r, g, b))
            
            # Create new image with modified pixels
            stego_img = Image.new('RGB', img.size)
            stego_img.putdata(modified_pixels)
            stego_img.save(output_path)
            
            return True
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to embed text: {str(e)}")
            return False
    
    def extract_text_from_image(self, image_path):
        """Extract hidden text from image using LSB steganography"""
        try:
            # Open image
            img = Image.open(image_path).convert('RGB')
            pixels = list(img.getdata())
            
            # Extract binary data from LSB
            binary_message = ""
            
            for pixel in pixels:
                r, g, b = pixel
                
                # Extract LSB from each channel
                binary_message += str(r & 1)
                binary_message += str(g & 1)
                binary_message += str(b & 1)
            
            # Convert binary to text
            extracted_text = self.binary_to_text(binary_message)
            
            # Find delimiter to get actual message
            delimiter_pos = extracted_text.find(self.delimiter)
            if delimiter_pos != -1:
                encrypted_message = extracted_text[:delimiter_pos]
                # Decrypt the message
                decrypted_message = self.decrypt_text(encrypted_message)
                return decrypted_message
            else:
                return "No hidden message found"
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to extract text: {str(e)}")
            return None
    
    def encode_message(self):
        """Hide text in the selected image"""
        if not self.image_path:
            messagebox.showwarning("Warning", "Please select an image first!")
            return
        
        secret_text = self.text_area.get("1.0", tk.END).strip()
        if not secret_text:
            messagebox.showwarning("Warning", "Please enter text to hide!")
            return
        
        # Get output file path
        output_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("All files", "*.*")]
        )
        
        if output_path:
            if self.embed_text_in_image(self.image_path, secret_text, output_path):
                messagebox.showinfo("Success", f"Text hidden successfully!\nSaved as: {os.path.basename(output_path)}")
    
    def decode_message(self):
        """Extract hidden text from an image"""
        file_types = [("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff")]
        image_path = filedialog.askopenfilename(filetypes=file_types)
        
        if image_path:
            extracted_text = self.extract_text_from_image(image_path)
            if extracted_text:
                # Show extracted text in a new window
                self.show_extracted_text(extracted_text)
    
    def show_extracted_text(self, text):
        """Display extracted text in a popup window"""
        popup = tk.Toplevel(self.root)
        popup.title("Extracted Message")
        popup.geometry("400x300")
        popup.resizable(True, True)
        
        tk.Label(popup, text="Hidden Message:", font=("Arial", 12, "bold")).pack(pady=10)
        
        text_widget = tk.Text(popup, wrap=tk.WORD, font=("Arial", 10))
        scrollbar = tk.Scrollbar(popup, orient="vertical", command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        text_widget.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y", pady=10)
        
        text_widget.insert("1.0", text)
        text_widget.config(state="disabled")
        
        tk.Button(popup, text="Close", command=popup.destroy,
                 bg="red", fg="white").pack(pady=10)

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = ImageSteganography(root)
    root.mainloop()

if __name__ == "__main__":
    main()