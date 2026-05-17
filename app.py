import tkinter as tk
from tkinter import messagebox
import pickle

# Load model and vectorizer
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Function to predict
def predict_message():
    msg = entry.get("1.0", tk.END).strip()

    if msg == "":
        messagebox.showwarning("Warning", "Please enter a message")
        return

    # Transform and predict
    msg_vec = vectorizer.transform([msg])
    prediction = model.predict(msg_vec)

    # Show result
    if prediction[0] == 1:
        result_label.config(text="🚫 SPAM Message", fg="red")
    else:
        result_label.config(text="✅ HAM Message", fg="green")

# Create window
root = tk.Tk()
root.title("Spam Message Detector")
root.geometry("400x300")

# Title
title_label = tk.Label(root, text="Spam Detector", font=("Arial", 16))
title_label.pack(pady=10)

# Text input
entry = tk.Text(root, height=5, width=40)
entry.pack(pady=10)

# Predict button
predict_button = tk.Button(root, text="Predict", command=predict_message)
predict_button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

# Run app
root.mainloop()