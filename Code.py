import pyxel # Importation du module pyxel

pyxel.init(256, 256)  # Initialisation de la fenêtre 256 x 256  pyxel
pyxel.load("6.pyxres")  # Chargement du fichier 6.pyxres

# Game loop
def update():
    pass  # Update game logic

def draw():
    pyxel.cls(0)  # Clear the screen

pyxel.run(update, draw)  # Run the game
