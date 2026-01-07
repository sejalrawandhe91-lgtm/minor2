from PIL import Image
from tkinter import Tk
from tkinter.filedialog import askopenfilename

ASCII_CHARS = "@%#*+=-:. "

def convert_to_ascii(image_path, width=120):
    image = Image.open(image_path).convert("L")

    w, h = image.size
    aspect_ratio = h / w
    height = int(aspect_ratio * width * 0.55)
    image = image.resize((width, height))

    pixels = image.getdata()
    ascii_str = ""

    for pixel in pixels:
        index = pixel * (len(ASCII_CHARS) - 1) // 255
        ascii_str += ASCII_CHARS[index]

    for i in range(0, len(ascii_str), width):
        print(ascii_str[i:i+width])

# -------- MAIN --------
Tk().withdraw()
file_path = askopenfilename(
    title="Select Image (Ariana Grande)",
    filetypes=[("Images", "*.png *.jpg *.jpeg *.pgm")]
)

if file_path:
    convert_to_ascii(file_path)
else:
    print("No image selected")


