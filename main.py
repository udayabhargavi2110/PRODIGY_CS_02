from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image

# Global variables
image_path = ""
key = 50

# Select Image
def select_image():
    global image_path

    image_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if image_path:
        path_label.config(text="Image Selected")


# Encrypt Image
def encrypt_image():

    if image_path == "":
        messagebox.showerror("Error", "Please select an image first")
        return

    img = Image.open(image_path)

    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):

            r, g, b = pixels[i, j]

            r = (r + key) % 256
            g = (g + key) % 256
            b = (b + key) % 256

            pixels[i, j] = (r, g, b)

    save_path = filedialog.asksaveasfilename(
        defaultextension=".png"
    )

    img.save(save_path)

    messagebox.showinfo("Success", "Image Encrypted Successfully")


# Decrypt Image
def decrypt_image():

    if image_path == "":
        messagebox.showerror("Error", "Please select an image first")
        return

    img = Image.open(image_path)

    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):

            r, g, b = pixels[i, j]

            r = (r - key) % 256
            g = (g - key) % 256
            b = (b - key) % 256

            pixels[i, j] = (r, g, b)

    save_path = filedialog.asksaveasfilename(
        defaultextension=".png"
    )

    img.save(save_path)

    messagebox.showinfo("Success", "Image Decrypted Successfully")


# GUI Window
root = Tk()

root.title("Image Encryption Tool")
root.geometry("400x300")


# Title
title = Label(
    root,
    text="Image Encryption Tool",
    font=("Arial", 16, "bold")
)

title.pack(pady=20)


# Select Button
select_btn = Button(
    root,
    text="Select Image",
    command=select_image,
    width=20
)

select_btn.pack(pady=10)


# Path Label
path_label = Label(
    root,
    text="No Image Selected"
)

path_label.pack(pady=5)


# Encrypt Button
encrypt_btn = Button(
    root,
    text="Encrypt Image",
    command=encrypt_image,
    width=20
)

encrypt_btn.pack(pady=10)


# Decrypt Button
decrypt_btn = Button(
    root,
    text="Decrypt Image",
    command=decrypt_image,
    width=20
)

decrypt_btn.pack(pady=10)


# Run App
root.mainloop()