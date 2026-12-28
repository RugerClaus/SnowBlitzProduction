from core.engine.world.mechanics.environment.daycycle import DayCycle
from core.engine.world.mechanics.environment.temperature import Temperature

from core.engine.world.mechanics.environment.season import Season
class Environment:
    def __init__(self,system,world):
        self.system = system
        self.world = world
        self.day_cycle = DayCycle(system)

        self.season = Season(self.day_cycle,self,world.world_name)
        self.temperature = Temperature(system,self.day_cycle,self.season)
        
    def update(self):
        self.day_cycle.update()
        self.season.update()
        self.temperature.update()

    def draw(self):
        self.day_cycle.draw()
        