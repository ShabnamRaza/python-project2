import tkinter as tk
import time
from PIL import Image ,ImageTk

#Main window

root = tk.Tk()
root.title("photo slideshow album")
root.geometry("900x900")

# List of Image paths

image_paths = [
    r"C:\Users\Asus\OneDrive\Desktop\images\image.jpg",
    r"C:\Users\Asus\OneDrive\Desktop\images\img.jpg",
    r"C:\Users\Asus\OneDrive\Desktop\images\OIP.webp"
   
]
image_size = (600,600)
images = []
for path in image_paths:
    img = Image.open(path)
    img = img.resize(image_size)
    images.append(img)

final_images = []
for img in images:
    photo = ImageTk.PhotoImage(img)
    final_images.append(photo)

#label widget to keep phtot

image_label = tk.Label(root)
image_label.pack(pady = 30)

#
def start_slideshow():
    for photo in final_images:
        image_label.config(image=photo)
        image_label.image= photo
        root.update()
        time.sleep(2)

play_button = tk.Button(
    root,
    text = "play the slideshow",
    font = ("Arial",17),
    command = start_slideshow
)        

play_button.pack(pady=40)

root.mainloop()

