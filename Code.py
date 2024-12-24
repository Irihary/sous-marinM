import pyxel

# Load your resource file
pyxel.init(160, 120)  # Initialize Pyxel window
pyxel.load("6.pyxres")  # Load the resource file

# Your game loop or logic here
def update():
    pass  # Update game logic

def draw():
    pyxel.cls(0)  # Clear the screen
    # Draw your assets here

pyxel.run(update, draw)  # Run the game
