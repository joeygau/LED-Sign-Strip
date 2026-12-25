import tkinter as tk
import math
from tkinter import ttk
from colors import COLORS
version = "0.0.1"
root = tk.Tk()
root.attributes("-topmost", True) # Keep the window focused. TODO: Make this optional in settings
root.title(f"LED Interface v" + version)
root.geometry("500x200")
root.configure(bg=COLORS["background"]["app"])
root.update_idletasks()  # Ensure the window is fully rendered before calculating dimensions


# --- Standardized Button Class design ---
class CustomButton(tk.Button):
    def __init__(self, parent, **kwargs):
        super().__init__(
            parent,
            bg="#263A32",
            fg="#FFFFFF",
            font=("Arial", 12),
            relief="solid",
            borderwidth=1,
            activebackground="#3D594B",
            activeforeground="#FFFFFF",
            cursor="hand2",
            **kwargs
        )
# -----------------------------------------


window_size_label = tk.Label(root, text = str(root.winfo_width()) + "x" + str(root.winfo_height()))
window_size_label.place(relx=1.0, rely=1.0, anchor="se")
def on_resize(event):
    if event.widget is root:
        window_size_label.config(text=f"{event.width}x{event.height}")

frame = tk.frame(root,)

root.bind("<Configure>", on_resize)
lbl = tk.Label(root, text = "LED Interface v" + version)
lbl.grid()
btn = CustomButton(root, text = "Button",)
btn.grid()

root.mainloop()