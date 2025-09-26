from PIL import Image
Image.open('Receipt-template-example.jpg')

from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

image_path = 'Receipt-template-example.jpg'
image = Image.open(image_path)
extracted_text = pytesseract.image_to_string(image)
print(extracted_text)