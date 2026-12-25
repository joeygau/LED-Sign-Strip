import tkinter as tk
import math
from colors import COLORS # unused import, but might be used later for color theming
version = "0.1.0" # sad...


# dots background. dont touch! i have no idea how this shit works but its cool and ill flesh it out later. wth is a lerp

# --- Configuration ---
WIDTH, HEIGHT = 1000, 600
SPACING = 28           # Distance between dot centers
BASE_RADIUS = 1.0      # Default dot radius
MAX_RADIUS = 4.0      # Max dot radius under cursor
INFLUENCE_RADIUS = 200 # Cursor proximity range in pixels

BG_COLOR = "#222927"
BASE_RGB = (57, 68, 60)      # #39443C
ACTIVE_RGB = (165, 176, 154) # #A5B09A

def lerp_color(c1, c2, t):
    """Interpolate between two RGB tuples and return a hex color string."""
    r = int(c1[0] + (c2[0] - c1[0]) * t)
    g = int(c1[1] + (c2[1] - c1[1]) * t)
    b = int(c1[2] + (c2[2] - c1[2]) * t)
    return f"#{r:02x}{g:02x}{b:02x}"


class DotGridApp:
    def __init__(self, root):
        self.root = root

        self.canvas = tk.Canvas(
            root, width=WIDTH, height=HEIGHT, bg=BG_COLOR, highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.dots = []
        self.create_grid()

        # Bind mouse movement and window leave events
        self.canvas.bind("<Motion>", self.on_mouse_move)
        self.canvas.bind("<Leave>", self.on_mouse_leave)

    def create_grid(self):
        base_hex = lerp_color(BASE_RGB, ACTIVE_RGB, 0.0)
        for y in range(SPACING, HEIGHT, SPACING):
            for x in range(SPACING, WIDTH, SPACING):
                item_id = self.canvas.create_oval(
                    x - BASE_RADIUS,
                    y - BASE_RADIUS,
                    x + BASE_RADIUS,
                    y + BASE_RADIUS,
                    fill=base_hex,
                    outline="",
                )
                # Store item ID, center coordinates, and last state to skip redundant updates
                self.dots.append([item_id, x, y, False])

    def on_mouse_move(self, event):
        mx, my = event.x, event.y
        base_hex = lerp_color(BASE_RGB, ACTIVE_RGB, 0.0)

        for dot in self.dots:
            item_id, x, y, was_active = dot
            dist = math.hypot(mx - x, my - y)

            if dist < INFLUENCE_RADIUS:
                # Normalized proximity (1.0 at center, 0.0 at edge) with smooth quadratic falloff
                t = 1.0 - (dist / INFLUENCE_RADIUS)
                ease = t * t

                r = BASE_RADIUS + (MAX_RADIUS - BASE_RADIUS) * ease
                color = lerp_color(BASE_RGB, ACTIVE_RGB, ease)

                self.canvas.coords(item_id, x - r, y - r, x + r, y + r)
                self.canvas.itemconfig(item_id, fill=color)
                dot[3] = True

            elif was_active:
                # Reset dot once when it exits the influence radius
                self.canvas.coords(
                    item_id,
                    x - BASE_RADIUS,
                    y - BASE_RADIUS,
                    x + BASE_RADIUS,
                    y + BASE_RADIUS,
                )
                self.canvas.itemconfig(item_id, fill=base_hex)
                dot[3] = False

    def on_mouse_leave(self, _event):
        base_hex = lerp_color(BASE_RGB, ACTIVE_RGB, 0.0)
        for dot in self.dots:
            if dot[3]:
                item_id, x, y, _ = dot
                self.canvas.coords(
                    item_id,
                    x - BASE_RADIUS,
                    y - BASE_RADIUS,
                    x + BASE_RADIUS,
                    y + BASE_RADIUS,
                )
                self.canvas.itemconfig(item_id, fill=base_hex)
                dot[3] = False
# end dots -------------------------------------------------------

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

root = tk.Tk()
root.attributes("-topmost", True) # Keep the window focused. TODO: Make this optional in settings
root.title(f"LED Interface v" + version)
root.geometry("1000x600")
root.configure(bg=BG_COLOR)
app = DotGridApp(root)
root.update_idletasks()  # Ensure the window is fully rendered before calculating dimensions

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
lbl.place(x=0, y=0)

root.mainloop()