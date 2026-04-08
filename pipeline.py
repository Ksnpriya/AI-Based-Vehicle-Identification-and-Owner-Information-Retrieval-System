from scripts.detect import detect_plate
from scripts.crop import crop_plate
from scripts.ocr import extract_text
from scripts.database import get_details
import re

def process(image_path):
    try:
        image, box = detect_plate(image_path)

        if image is None:
            return None, None, "Image error", "No details"

        if box is None:
            return image, image, "No plate detected", "No details"

        plate = crop_plate(image, box)

        if plate is None:
            return image, image, "Crop error", "No details"

        text = extract_text(plate)

        if text is None:
            text = ""

        print("OCR RAW TEXT:", text)

        text = text.upper()
        text = re.sub(r'[^A-Z0-9]', '', text)

        print("CLEANED TEXT:", text)

        details = get_details(text)

        return image, plate, text, str(details)

    except Exception as e:
        print("ERROR:", e)
        return None, None, "Error occurred", str(e)