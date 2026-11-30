import model
import pyray as pr

class Simulation:
    def __init__(self) -> None:
        pr.set_config_flags(pr.ConfigFlags.FLAG_WINDOW_HIGHDPI)
        pr.init_window(800, 450, "Interactable SNN")
        pr.set_target_fps(60)

        self.network = model.Network()

    def update(self) -> None:
        pass 

    def draw(self) -> None:
        pr.begin_drawing()
        pr.clear_background(pr.RAYWHITE)
        
        pr.end_drawing()

    def run(self) -> None:
        while not pr.window_should_close():
            self.update()
            self.draw()

        pr.close_window()

if __name__ == "__main__":
    sim = Simulation()
    sim.run()