"""Entrada principal: inicializa el controlador MVC y arranca el juego."""

from controller import SnakeController


def main():
    controller = SnakeController()
    controller.run()


if __name__ == "__main__":
    main()