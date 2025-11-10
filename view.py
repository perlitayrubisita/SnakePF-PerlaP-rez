import tkinter as tk


class SnakeView:
    """Vista: crea la ventana y dibuja la serpiente (no contiene lógica de juego)."""
    def __init__(self, width: int, height: int):
        self.width = width
        self.height = height

        self.root = tk.Tk()
        self.root.title("Mi Ventana")
        self.root.geometry(f"{width}x{height}")
        self.root.resizable(False, False)

        # Mantener una pequeña separación para los bordes, como en la versión original
        canvas_w = max(10, width - 20)
        canvas_h = max(10, height - 20)

        self.canvas = tk.Canvas(self.root, width=canvas_w, height=canvas_h, background="black")
        self.canvas.pack_configure(expand=True, anchor="center")
        self.canvas.pack()

    def draw_snake(self, snake_coords, segment):
        # simple: borrar y redibujar todo (adecuado para este tamaño de juego)
        self.canvas.delete("all")
        for (sx, sy) in snake_coords:
            self.canvas.create_rectangle(sx, sy, sx + segment, sy + segment, fill="green")

    def mainloop(self):
        self.root.mainloop()
