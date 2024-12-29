import pyxel # Importation du module pyxel

pyxel.init(256, 256)  # Initialisation de la fenêtre 256 x 256  pyxel
pyxel.load("6.pyxres")  # Chargement du fichier 6.pyxres


class Vaisseau : # Création de la classe Vaisseau
    def __init__(self, x, y): 
        self.x = x
        self.y = y
        self.vitesse = 1
        self.munitions = 0

    def deplacer(self) : # Méthode de déplacement du vaisseau
        if pyxel.btn(pyxel.KEY_UP) : 
            self.y -= self.vitesse 
        if pyxel.btn(pyxel.KEY_DOWN) :
            self.y += self.vitesse 
        if pyxel.btn(pyxel.KEY_LEFT) :
            self.x -= self.vitesse 
        if pyxel.btn(pyxel.KEY_RIGHT) :
            self.x += self.vitesse 


# Game loop
def update():
    pass  # Update game logic

def draw():
    pyxel.cls(0)  # Clear the screen

pyxel.run(update, draw)  # Run the game
