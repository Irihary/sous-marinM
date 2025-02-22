from time import sleep
import pyxel # Importation du module pyxel
import random


# JUSQU'À L'AUTOMATISATION COMPLÈTE DE L'ÉCRAN, SUPPOSONS QUE LE NÔTRE FASSE TOUJOURS 213 x 213 PYXELS

class Vaisseau:
    """Classe représentant le vaisseau du joueur."""
    def __init__(self, x: int, y: int):
        """Les attributs du vaisseau
        x, longueur de l'écran selon lequel s'adaptera le vaisseau
        y, hauteur de l'écran sur lequel s'adaptera le vaisseau """
        self.ecran = (x, y)
        self.coordonnees = [x // 2, y * 3 // 4]  # Initialisation de la position du vaisseau
        self.direction = [0, 0]  # Direction actuelle 

        self.munitions = 69  # Nombre de munitions restantes
        self.missiles = 31  # Nombre de missiles disponibles

        self.miltraillettes = [[x + 4, y + 12], [x + 11, y + 12]]  # Positions des mitraillettes
        self.canons = [[x + 2, y + 13], [x + 13, y + 13]]  # Positions des canons

        self.vies = 3  # Nombre de vies du vaisseau PEUT-ÊTRE CHANGER EN SELF.ÉTAT ?
        
        self.essence = 5000 # Réserve d'essence disponible, en litres

    def mouvements_normaux(self):
        """Gère les déplacements dans toutes les directions."""
        # Il y a un bug Gauche + Droite = possible
        # Haut + Bas possible
        #Mais pas l'inverse
        if pyxel.btn(pyxel.KEY_LEFT) and self.coordonnees[0] > 0 :  # Déplacement à gauche
            self.direction[0] = -1
        elif pyxel.btn(pyxel.KEY_RIGHT) and self.coordonnees[0] < self.ecran[0] - 16:  # Déplacement à droite
            self.direction[0] = 1
        elif pyxel.btn(pyxel.KEY_UP) and self.coordonnees[1] > 0:  # Déplacement vers le haut
            self.direction[1] = -1
        if pyxel.btn(pyxel.KEY_DOWN) and self.coordonnees[1] < self.ecran[1] - 16:  # Déplacement vers le bas
            self.direction[1] = 1

        # Met à jour les coordonnées en fonction de la direction et de la vitesse
        self.coordonnees[0] = self.coordonnees[0] + self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.direction[1]

    def draw_vaisseau(self):
        """Dessine le vaisseau."""
        while self.vies != 0 :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 8, 16, 16, 5)  # Affiche l'image normale du vaisseau            
        pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 24, 16, 16, 5)  # Affiche l'image du vaisseau détruit 

    def draw_essence(self) :
        """Affiche le nombre d'aliens d'essence disponible"""
        for i in range(self.essence // 1000) :
            pyxel.blt(i*10, 200, 0, 0, 40, 16, 16, 5)

    def draw_vies(self):
        """Dessine les cœurs représentant les vies restantes."""
        for i in range(self.vies):  # Boucle pour dessiner un cœur par vie
            pyxel.blt(i * 18, 5, 0, 32, 0, 16, 16, 0)  # Affiche un cœur en haut à gauche
        if self.vies == 0:  # Si le joueur n'a plus de vies
            pyxel.text(85, 100, "GAME OVER", pyxel.COLOR_RED)  # Affiche "GAME OVER" au centre de l'écran

    def perdre_vies(self):
        """Réduit le nombre de vies si le vaisseau est touché."""
        if self.vies > 0:  # Vérifie qu'il reste des vies
            self.vies = self.vies - 1  # Réduit le nombre de vies de 1

    def draw_fond(self):
        """Dessine un fond étoilé dynamique."""
        for _ in range(100):  # Génère 100 étoiles
            x = random.randint(0, pyxel.width - 1)  # Position x aléatoire
            y = random.randint(0, pyxel.height - 1)  # Position y aléatoire
            couleur = random.choice([7, 10, 12])  # Couleur aléatoire parmi blanc, bleu clair, gris clair
            pyxel.pset(x, y, couleur)  # Place une étoile à la position (x, y)


class Game_on:
    """Classe principale pour gérer le jeu."""
    def __init__(self, l: int, h: int):
        self.new_game = True 
        self.vaisseau = Vaisseau(l,h)  # Crée un nouveau vaisseau

        pyxel.init(l, h, title="Sous-marin?", fps=30, quit_key=pyxel.KEY_ESCAPE)  # Initialise la fenêtre
        pyxel.load("6.pyxres")  # Charge les ressources graphiques
        pyxel.run(self.update, self.draw)  # Lance la boucle principale du jeu

    def update(self):
        """Mise à jour de la logique du jeu."""
        if self.new_game:  # Si c'est une nouvelle partie            
            self.new_game = False  # Désactive le statut de nouvelle partie
        self.vaisseau.mouvements_normaux()  # Met à jour les déplacements du vaisseau
        self.vaisseau.munitions_miltraillettes()
        if pyxel.btnp(pyxel.KEY_V):# Si le joueur appuie sur la barre d'espace
            self.vaisseau.perdre_vies()  # Simule une collision pour tester la perte de vies

    def draw(self):
        """Dessine les éléments à l'écran."""
        pyxel.cls(0)  # Efface l'écran avec une couleur noire
        self.vaisseau.draw_fond()
        self.vaisseau.draw_essence()
        self.vaisseau.draw_vies()

        self.vaisseau.draw_vaisseau()


Game_on(213, 213)  # Démarre le jeu avec une fenêtre de 213x213 pixels