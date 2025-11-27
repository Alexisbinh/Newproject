from ursina import *
from game_objects.terrain import GameEnvironment
from game_objects.plane import Plane

app = Ursina()
window.size = (1280, 720) # Ensure integer window size to avoid warnings

# --- Game State ---
# simple state: 'menu', 'playing'
game_state = 'menu'

# --- Environment ---
terrain = GameEnvironment()

# --- Player ---
player = Plane(position=(0, 2, 0))
player.enabled = False # Hide player until game starts

# --- Camera ---
# We use EditorCamera for free flight look, but we want a Third Person Camera.
# Ursina has SmoothFollow but let's write a custom one for simulation feel.
camera.position = (0, 10, -30)
camera.rotation = (0, 0, 0)

# Mouse Orbit variables
mouse_sensitivity = 40

# --- HUD ---
speed_text = Text(text='SPEED: 0', position=(-0.85, 0.45), scale=1.5, color=color.white, visible=False)
altitude_text = Text(text='ALT: 0', position=(-0.85, 0.40), scale=1.5, color=color.white, visible=False)
instructions = Text(
    text='CONTROLS:\nSHIFT/SPACE: Throttle\nW/S: Pitch\nA/D: Roll\nQ/E: Yaw\nMouse: Look Around',
    position=(-0.85, 0.30),
    scale=1,
    visible=False
)

# --- Menu ---
start_menu = Entity(parent=camera.ui)
start_bg = Entity(parent=start_menu, model='quad', scale=(2, 2), color=color.black66)
start_title = Text(parent=start_menu, text='FLIGHT SIMULATOR', scale=3, origin=(0,0), position=(0, 0.2))
start_btn = Button(parent=start_menu, text='START FLIGHT', color=color.azure, scale=(0.3, 0.1), position=(0, -0.1))

def start_game():
    global game_state
    game_state = 'playing'
    start_menu.enabled = False
    player.enabled = True
    speed_text.visible = True
    altitude_text.visible = True
    instructions.visible = True
    mouse.locked = True # Lock mouse to center for camera control usually, but user asked for "mouse to look around".
    # If we lock it, we can use mouse.velocity to look.

start_btn.on_click = start_game

def update():
    if game_state == 'playing':
        # Camera Logic: Orbit around player
        # We want the camera to follow the player but allow looking around.

        # 1. Follow Position
        target_pos = player.position

        # 2. Orbit Rotation (controlled by mouse)
        # We manually update camera rotation based on mouse movement
        camera.rotation_y += mouse.velocity[0] * mouse_sensitivity * 100 * time.dt
        camera.rotation_x -= mouse.velocity[1] * mouse_sensitivity * 100 * time.dt
        camera.rotation_x = clamp(camera.rotation_x, -80, 80)

        # 3. Position offset relative to rotation
        # Calculate offset vector based on camera rotation
        # We want the camera to be behind the player, but rotated.

        # Actually, a simpler way for Flight Sim 3rd person:
        # Camera is parented to a "CameraPivot" which is at Player Position.
        # But we want smooth follow.

        # Let's stick to simple offset for MVP:
        # Camera stays at a fixed distance, rotated by mouse.

        distance = 30

        # Standard 3rd person orbit math
        # We use the camera's OWN rotation to determine where it sits relative to the target
        # forward * -distance puts it behind.
        camera.position = target_pos + camera.forward * -distance

        # HUD Update
        speed_text.text = f'SPEED: {int(player.speed)}'
        altitude_text.text = f'ALT: {int(player.y)}'

        # Pause / Menu Toggle
        if held_keys['escape']:
            # Quit or Pause
            application.quit()

# Initial Camera Setup for Menu
camera.position = (20, 20, -50)
camera.look_at(player)

app.run()
