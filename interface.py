import tkinter as tk
import math
from colors import COLORS # unused import, but might be used later for color theming
version = "0.0.1" # sad...
root = tk.Tk()
root.attributes("-topmost", True) # Keep the window focused. TODO: Make this optional in settings
root.title(f"LED Interface v" + version)
root.geometry("1000x600")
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


bottom_right_frame = tk.Frame(root, bg=COLORS["background"]["app"])
bottom_right_frame.place(relx=1.0, rely=1.0, anchor="se")

window_size_label = tk.Label(bottom_right_frame, text=str(root.winfo_width()) + "x" + str(root.winfo_height()))
window_size_label.pack(side="left", padx=(0, 0), pady=(0, 0))
def on_resize(event):
    if event.widget is root:
        window_size_label.config(text=f"{event.width}x{event.height}")

cbState = tk.BooleanVar(value=True)
def on_checkbutton_toggle():
    root.attributes("-topmost", cbState.get())
cb = tk.Checkbutton(bottom_right_frame, text="Enable Topmost Window Mode", variable=cbState, command=on_checkbutton_toggle)
cb.pack(side="left")
root.bind("<Configure>", on_resize)
lbl = tk.Label(root, text = "LED Interface v" + version)
lbl.grid()

root.mainloop()