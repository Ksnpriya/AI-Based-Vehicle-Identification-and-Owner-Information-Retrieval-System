import easyocr
import cv2

reader = easyocr.Reader(['en'])

def extract_text(plate_image):
    gray = cv2.cvtColor(plate_image, cv2.COLOR_BGR2GRAY)

    # Improve contrast
    gray = cv2.bilateralFilter(gray, 11, 17, 17)

    result = reader.readtext(gray)

    if len(result) == 0:
        return ""

    text = result[0][1]

    # Clean text
    text = text.replace(" ", "").upper()

    return text