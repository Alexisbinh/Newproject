from ursina import *
import random

class GameEnvironment(Entity):
    def __init__(self):
        super().__init__()
        self.create_ground()
        self.create_hills()

        # Sky
        Sky()

    def create_ground(self):
        # A large flat plane for the base
        self.ground = Entity(
            model='plane',
            scale=(10000, 1, 10000),
            color=color.rgb(34, 139, 34), # Forest Green
            texture='white_cube',
            texture_scale=(1000, 1000),
            collider='box',
            parent=self
        )

    def create_hills(self):
        # Create some random hills using spheres
        # This is a simple placeholder for complex terrain generation
        for _ in range(50):
            x = random.uniform(-1000, 1000)
            z = random.uniform(-1000, 1000)

            # Don't put hills too close to center (runway area)
            if -100 < x < 100 and -100 < z < 100:
                continue

            scale_x = random.uniform(50, 200)
            scale_y = random.uniform(20, 100)
            scale_z = random.uniform(50, 200)

            Entity(
                model='sphere',
                position=(x, -10, z), # Slightly underground
                scale=(scale_x, scale_y, scale_z),
                color=color.rgb(85, 107, 47), # Dark Olive Green
                collider='sphere',
                parent=self
            )
