import gradio as gr
from scripts.pipeline import process

def run(image):
    img, plate, text, details = process(image)

    return img, plate, text, details


iface = gr.Interface(
    fn=run,
    inputs=gr.Image(type="filepath"),
    outputs=[
        gr.Image(label="Detected Image"),
        gr.Image(label="Cropped Plate"),
        gr.Textbox(label="OCR Text"),
        gr.Textbox(label="Vehicle Details")
    ]
)

iface.launch()   # 🔥 THIS LINE WAS MISSING