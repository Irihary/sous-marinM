from time import sleep
import pyxel # Importation du module pyxel
import random


# JUSQU'À L'AUTOMATISATION COMPLÈTE DE L'ÉCRAN, SUPPOSONS QUE LE NÔTRE FASSE TOUJOURS 213 x 213 PYXELS

class Vaisseau:
    """Classe représentant le vaisseau du joueur."""
    def __init__(self, x: int, y: int):
        # Initialise les attributs du vaisseau
        self.coordonnees = [x, y]  # Position du vaisseau
        self.direction = [0, 0]  # Direction actuelle (x, y)
        self.munitions = 69  # Nombre de munitions restantes
        self.missiles = 31  # Nombre de missiles disponibles
        self.miltraillettes = [[x + 4, y + 12], [x + 11, y + 12]]  # Positions des mitraillettes
        self.canons = [[x + 2, y + 13], [x + 13, y + 13]]  # Positions des canons
        self.vies = 3  # Nombre de vies du vaisseau
        self.game_over = False  # Indique si le jeu est terminé
        self.vitesse = 5  # Vitesse de déplacement du vaisseau en pixels
        self.essence = 5000 # Réserve d'essence disponible, en litres

    def mouvements_normaux(self):
        """Gère les déplacements dans toutes les directions."""
        self.direction = [0, 0]  # Réinitialise la direction
        if pyxel.btn(pyxel.KEY_LEFT) and self.coordonnees[0] > 0:  # Déplacement à gauche
            self.direction[0] = -1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.coordonnees[0] < 213 - 16:  # Déplacement à droite
            self.direction[0] = 1
        if pyxel.btn(pyxel.KEY_UP) and self.coordonnees[1] > 0:  # Déplacement vers le haut
            self.direction[1] = -1
        if pyxel.btn(pyxel.KEY_DOWN) and self.coordonnees[1] < 213 - 16:  # Déplacement vers le bas
            self.direction[1] = 1

        # Met à jour les coordonnées en fonction de la direction et de la vitesse
        self.coordonnees[0] += self.vitesse * self.direction[0]
        self.coordonnees[1] += self.vitesse * self.direction[1]

    def draw_vaisseau(self):
        """Dessine le vaisseau."""
        if self.game_over:  # Si le jeu est terminé
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 24, 16, 16, 5)  # Affiche l'image du vaisseau détruit
            sleep(3)
        else :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 8, 16, 16, 5)  # Affiche l'image normale du vaisseau

    def draw_munitions(self) :
        """Dessine les balles et les missiles."""
        # Boules de feu, courte portée ?
        if self.essence != 0 and pyxel.btn(pyxel.KEY_Q): 
            self.essence = self.essence - 10
            pyxel.blt(self.coordonnees[0] - 6, self.coordonnees[1] -13, 0, 0, 104, 16, 16, 5) # Lance-flammes côté gauche
        if self.essence != 0 and pyxel.btn(pyxel.KEY_F) :
            self.essence = self.essence - 10
            pyxel.blt(self.coordonnees[0] + 5, self.coordonnees[1] -13, 0, 0, 104, 16, 16, 5) # Lance-flammes côté droit

    def draw_essence(self) :
        """Affiche le nombre d'aliens d'essence disponible"""
        for i in range(self.essence //1000) :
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
            self.vies -= 1  # Réduit le nombre de vies de 1
            if self.vies == 0 :
                self.game_over = True

    def draw_fond(self):
        """Dessine un fond étoilé dynamique."""
        for _ in range(100):  # Génère 100 étoiles
            x = random.randint(0, pyxel.width - 1)  # Position x aléatoire
            y = random.randint(0, pyxel.height - 1)  # Position y aléatoire
            couleur = random.choice([7, 10, 12])  # Couleur aléatoire parmi blanc, bleu clair, gris clair
            pyxel.pset(x, y, couleur)  # Place une étoile à la position (x, y)


class Alien:
    """Classe représentant un alien ennemi."""
    def __init__(self, x: int, y: int):
        # Initialise les attributs de l'alien
        self.in_life = True  # Indique si l'alien est en vie
        self.coeur = 4  # Nombre de points de vie de l'alien
        self.coordonnees = [random.randint(0, x), random.randint(0, y) // 3]

    def draw_alien(self) :
        """Dessine un alien sur le bord supérieur de l'écran"""
        pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 16, 40, 16, 16, 5)



class Game_on:
    """Classe principale pour gérer le jeu."""
    def __init__(self, l: int, h: int):
        self.new_game = True  # Indique si une nouvelle partie commence
        self.vaisseau = Vaisseau(l// 2, h * 3 // 4)  # Crée un nouveau vaisseau
        self.alien = Alien(l, h)
        pyxel.init(l, h, title="Sous-marin", fps=30, quit_key=pyxel.KEY_ESCAPE)  # Initialise la fenêtre
        pyxel.load("6.pyxres")  # Charge les ressources graphiques
        pyxel.run(self.update, self.draw)  # Lance la boucle principale du jeu

    def update(self):
        """Mise à jour de la logique du jeu."""
        if self.new_game:  # Si c'est une nouvelle partie            
            self.new_game = False  # Désactive le statut de nouvelle partie
        self.vaisseau.mouvements_normaux()  # Met à jour les déplacements du vaisseau
        if pyxel.btnp(pyxel.KEY_V):# Si le joueur appuie sur la barre d'espace
            self.vaisseau.perdre_vies()  # Simule une collision pour tester la perte de vies

    def draw(self):
        """Dessine les éléments à l'écran."""
        pyxel.cls(0)  # Efface l'écran avec une couleur noire
        self.vaisseau.draw_fond()  # Dessine le fond étoilé
        self.vaisseau.draw_vaisseau()  # Dessine le vaisseau
        self.vaisseau.draw_vies()  # Dessine les vies restantes
        self.vaisseau.draw_munitions()  # Dessine les balles et les missiles
        self.vaisseau.draw_essence()
        self.alien.draw_alien()


Game_on(213, 213)  # Démarre le jeu avec une fenêtre de 213x213 pixels