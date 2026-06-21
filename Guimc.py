import tkinter as tk
from tkinter import filedialog, messagebox
import os
from PIL import Image, ImageTk
from mainmc import calculate_from_image_path, load_database

print("[DEBUG] Preview-Mode Script shuru ho gayi hai...")

# --- Common Function: Photo ko UI par dikhane ke liye ---
def show_preview_image(file_path):
    try:
        if os.path.exists(file_path):
            img = Image.open(file_path)
            # Box ke size (240x140) ke mutabik resize karna
            img.thumbnail((240, 140)) 
            img_tk = ImageTk.PhotoImage(img)
            lbl_image.config(image=img_tk, text="")
            lbl_image.image = img_tk
        else:
            lbl_image.config(image="", text="[ No Preview Photo Found ]\n\nMake sure file is in 'contexto' folder\nand named correctly.")
    except Exception as e:
        print(f"[DEBUG] Image load error: {str(e)}")
        lbl_image.config(image="", text="[ Error Loading Photo ]")

# --- Tarika 1: Photo se Calculate karna ---
def upload_image():
    file_path = filedialog.askopenfilename(
        title="Select Minecraft Build Photo",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
    )
    if not file_path:
        return
    
    show_preview_image(file_path)
    result, build_name = calculate_from_image_path(file_path)
    display_results(result, build_name)

# --- Tarika 2: Naam se Calculate karna ---
def calculate_by_name():
    build_name = entry_name.get().strip().lower()
    if not build_name:
        messagebox.showwarning("Warning", "Bhai, pehle kisi build ka naam toh likho!")
        return
        
    RECIPES = load_database()
    total_resources = {}
    
    if build_name in RECIPES:
        for resource, amount in RECIPES[build_name].items():
            total_resources[resource] = amount
            
        possible_extensions = ['.jpg', '.jpeg', '.png', '.bmp']
        photo_found = False
        for ext in possible_extensions:
            potential_path = f"{build_name}{ext}"
            if os.path.exists(potential_path):
                show_preview_image(potential_path)
                photo_found = True
                break
        
        if not photo_found:
            lbl_image.config(image="", text=f"[ No Photo: '{build_name}{ext}' not found ]")
            
    display_results(total_resources, build_name)

# --- Result ko Screen par dikhane ka function ---
def display_results(result, title_name):
    text_result.config(state='normal')
    text_result.delete('1.0', tk.END)
    text_result.insert(tk.END, f"Searching for: '{title_name.upper()}'\n")
    text_result.insert(tk.END, "=================================\n\n")
    
    if not result:
        text_result.insert(tk.END, f"Error: '{title_name}' database mein nahi mila!\n\n")
        text_result.insert(tk.END, "Try: 'gojo', 'iron farm', 'golden playbutton', 'starter house'")
    else:
        text_result.insert(tk.END, "REQUIRED MATERIALS:\n")
        for resource, total in result.items():
            text_result.insert(tk.END, f"-> {resource.upper()}: {total}\n")
    text_result.config(state='disabled')


# --- UI Layout ---
root = tk.Tk()
root.title("MC Ultimate Smart Calculator")
root.geometry("450x680")
root.configure(bg="#2c3e50")

# Title
label_title = tk.Label(root, text="MC Ultimate Calculator", font=("Arial", 18, "bold"), fg="#2ecc71", bg="#2c3e50")
label_title.pack(pady=15)

# --- SECTION 1: NAAM SE SEARCH KARNA ---
frame_name = tk.LabelFrame(root, text=" Tarika 1: Naam se search karein ", font=("Arial", 10, "bold"), fg="#f1c40f", bg="#2c3e50", padx=10, pady=10)
frame_name.pack(pady=10, padx=20, fill="x")

entry_name = tk.Entry(frame_name, font=("Arial", 12), bg="#34495e", fg="white", justify="center")
entry_name.pack(side="left", fill="x", expand=True, padx=5)

btn_name = tk.Button(frame_name, text="Search", font=("Arial", 10, "bold"), bg="#2ecc71", fg="white", command=calculate_by_name)
btn_name.pack(side="right", padx=5)


# --- SECTION 2: PHOTO SE SEARCH KARNA ---
frame_photo = tk.LabelFrame(root, text=" Tarika 2: Photo upload karein ", font=("Arial", 10, "bold"), fg="#f1c40f", bg="#2c3e50", padx=10, pady=10)
frame_photo.pack(pady=10, padx=20, fill="x")

btn_upload = tk.Button(frame_photo, text="Upload Photo", font=("Arial", 11, "bold"), bg="#e67e22", fg="white", command=upload_image)
btn_upload.pack(fill="x", pady=5)


# --- SECTION 3: LIVE PREVIEW BOX (Ab Fixed Size hai!) ---
frame_preview = tk.LabelFrame(root, text=" Build Preview ", font=("Arial", 10, "bold"), fg="#3498db", bg="#2c3e50", padx=5, pady=5, width=410, height=180)
frame_preview.pack(pady=5, padx=20, fill="x")
frame_preview.pack_propagate(False) # Isse box pichkega nahi!

lbl_image = tk.Label(frame_preview, text="[ Photo status will show here ]", font=("Arial", 9), fg="#95a5a6", bg="#34495e", justify="center")
lbl_image.pack(fill="both", expand=True)


# --- SECTION 4: OUTPUT BOX ---
text_result = tk.Text(root, height=8, font=("Arial", 11), bg="#34495e", fg="#ecf0f1", state='disabled', wrap='word')
text_result.pack(pady=10, padx=20, fill='both', expand=True)

print("[DEBUG] Window ab dikhni chahiye!")
root.mainloop()