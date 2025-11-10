import random


class SnakeModel:
    """Modelo: mantiene el estado de la serpiente y la lógica de movimiento."""
    def __init__(self, width: int, height: int, segmento: int):
        self.width = width
        self.height = height
        self.segment = segmento

        inicial_x = width // 2 - segmento // 2
        inicial_y = height // 2 - segmento // 2

        # coordenadas de la serpiente: head first
        self.snake_coords = [
            (inicial_x, inicial_y),
            (inicial_x - segmento, inicial_y),
            (inicial_x - 2 * segmento, inicial_y),
        ]

        # dirección (dx, dy)
        self.dx = segmento
        self.dy = 0

        # punto de comida (no usado para crecer todavía)
        self.food = (random.randint(0, width - segmento), random.randint(0, height - segmento))

    def change_direction(self, keysym: str):
        key = keysym.lower()
        if key in ("left", "a"):
            ndx, ndy = -self.segment, 0
        elif key in ("right", "d"):
            ndx, ndy = self.segment, 0
        elif key in ("up", "w"):
            ndx, ndy = 0, -self.segment
        elif key in ("down", "s"):
            ndx, ndy = 0, self.segment
        else:
            return
        # evitar invertir directamente
        if (ndx, ndy) != (-self.dx, -self.dy):
            self.dx, self.dy = ndx, ndy

    def move(self):
        head_x, head_y = self.snake_coords[0]
        new_x = (head_x + self.dx) % self.width
        new_y = (head_y + self.dy) % self.height

        # insertar nueva cabeza
        self.snake_coords.insert(0, (new_x, new_y))

        # eliminar cola (sin crecimiento por ahora)
        self.snake_coords.pop()

    def get_snake(self):
        return list(self.snake_coords)
