# brain_tumor_gui_predictor.py

import tkinter as tk
from tkinter import filedialog, Label, Button, Frame, Canvas
from PIL import Image, ImageTk, ImageStat
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image

# Load the trained model
model = load_model('brain_tumor_detector.h5')

# Preprocess function
def preprocess_image(img_path):
    img = image.load_img(img_path, target_size=(150,150))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0
    return img_array

# Check if image looks like an MRI
def is_valid_mri(img_path):
    img = Image.open(img_path).convert('L')  # convert to grayscale
    stat = ImageStat.Stat(img)
    brightness = stat.mean[0]
    if brightness < 130:  # MRI are usually darker
        return True
    else:
        return False

# Prediction function
def predict():
    if app.selected_image_path:
        if not is_valid_mri(app.selected_image_path):
            app.result_label.config(text="⚠ Enter Valid MRI Image", fg="orange")
            return

        img = preprocess_image(app.selected_image_path)
        prediction = model.predict(img)
        confidence = prediction[0][0]

        if confidence > 0.5:
            result_text = f"Result: Tumor Detected\nConfidence: {confidence:.2%}"
            app.result_label.config(text=result_text, fg="red")
        else:
            result_text = f"Result: No Tumor Detected\nConfidence: {1 - confidence:.2%}"
            app.result_label.config(text=result_text, fg="green")
    else:
        app.result_label.config(text="⚠ No image selected!", fg="orange")

# Image upload function
def upload_image():
    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if file_path:
        app.selected_image_path = file_path
        img = Image.open(file_path)
        img = img.resize((300, 300))
        img = ImageTk.PhotoImage(img)
        app.image_canvas.create_image(150, 150, image=img)
        app.image_canvas.image = img

# Build GUI
app = tk.Tk()
app.title("Brain Tumor Detector 🧠")
app.geometry("600x600")
app.configure(bg="#1e1e1e")

app.selected_image_path = None

title = Label(app, text="Brain Tumor Detector 🧠", font=("Arial", 24, "bold"), bg="#1e1e1e", fg="white")
title.pack(pady=20)

frame = Frame(app, bg="#2c2c2c", width=400, height=350)
frame.pack(pady=10)

app.image_canvas = Canvas(frame, width=300, height=300, bg="#2c2c2c", highlightthickness=0)
app.image_canvas.pack(pady=10)

upload_btn = Button(app, text="Browse Image", command=upload_image, font=("Arial", 14), bg="#6a5acd", fg="white", padx=10, pady=5)
upload_btn.pack(pady=10)

predict_btn = Button(app, text="Predict", command=predict, font=("Arial", 14), bg="#8a2be2", fg="white", padx=10, pady=5)
predict_btn.pack(pady=10)

app.result_label = Label(app, text="Result: ", font=("Arial", 18), bg="#1e1e1e", fg="white")
app.result_label.pack(pady=20)

app.mainloop()