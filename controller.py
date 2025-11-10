import constantes
from model import SnakeModel
from view import SnakeView


class SnakeController:
    """Controlador: enlaza la vista y el modelo, maneja el bucle de juego y la entrada."""
    def __init__(self):
        self.model = SnakeModel(constantes.ancho_ventana, constantes.alto_ventana, constantes.punto)
        self.view = SnakeView(constantes.ancho_ventana, constantes.alto_ventana)
        self.delay = getattr(constantes, "velocidad", 100)

        # enlazar teclado
        self.view.root.bind("<Key>", self.on_key)
        self.view.root.focus_set()

    def on_key(self, event):
        # delegar al modelo
        self.model.change_direction(event.keysym)

    def game_step(self):
        self.model.move()
        self.view.draw_snake(self.model.get_snake(), self.model.segment)
        self.view.root.after(self.delay, self.game_step)

    def run(self):
        # empezar el loop de juego
        self.view.root.after(self.delay, self.game_step)
        self.view.mainloop()
