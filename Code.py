from time import sleep
import pyxel # Importation du module pyxel
import random


# JUSQU'À L'AUTOMATISATION COMPLÈTE DE L'ÉCRAN, SUPPOSONS QUE LE NÔTRE FASSE TOUJOURS 213 x 213 PYXELS

class Vaisseau : # Création de la classe Vaisseau
    # ON TRAVAILLERA AVEC LE VAISSEAU 1
    # ON CRÉERA DIFFÉRENTE CLASSE POUR CHAQUE VAISSEAU ?
    def __init__(self, x: int, y: int) : 
        self.coordonnees = [x, y]
        self.direction = [0, 0]
        self.munitions = 69
        self.missiles = 31
        self.miltraillettes = [[x+4, y+12], [x+11, y+12]] # Liste des coordonnées de chaque miltraillette du vaisseau
        self.canons = [[x+2, y+13], [x+13, y+13]]
        self.vies = 3
        self.game_over = False
        self.vitesse = 5 # Le nombre de pyxel dont se déplace le vaisseau

    # Pour les modes à déplacements uniquement latéraux
    def mouvements_latéraux(self) : 
        if pyxel.btn(pyxel.KEY_LEFT) :
            if not (0 < self.coordonnees[0] - self.vitesse) : # CHERCHER UN MOYEN DE LIER GAME_ON ET VAISSEAU POUR CALCULER AUTOMATIQUEMENT LES LIMITES DE L'ÉCRAN
                self.direction = [0, 0]
            elif ((213 - 16) * 4//5 < self.coordonnees[1] - self.vitesse) and pyxel.btn(pyxel.KEY_UP) :
                self.direction = [-1, -1]
            elif (self.coordonnees[1] + self.vitesse < 213 - 16) and pyxel.btn(pyxel.KEY_DOWN) :
                self.direction = [-1, 1]
            else : 
                self.direction = [-1, 0]
        elif pyxel.btn(pyxel.KEY_RIGHT) :
            if not (self.coordonnees[0] - self.vitesse < 213 - (16+8)) : # CHERCHER UN MOYEN DE LIER GAME_ON ET VAISSEAU POUR CALCULER AUTOMATIQUEMENT LES LIMITES DE L'ÉCRAN
                self.direction = [0, 0]
            elif ((213 - 16) * 4//5 < self.coordonnees[1] - self.vitesse) and pyxel.btn(pyxel.KEY_UP) :
                self.direction = [1, -1]
            elif (self.coordonnees[1] + self.vitesse < 213 - 16) and pyxel.btn(pyxel.KEY_DOWN) :
                self.direction = [1, 1]
            else : 
                self.direction = [1, 0]
        # Actualisation des coordonnées
        self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse * self.direction[1] 

    # Modes de déplacements dans toutes les directions
    def mouvements_normaux(self) : 
        if pyxel.btn(pyxel.KEY_LEFT) :
            if not (0 < self.coordonnees[0] - self.vitesse) : # CHERCHER UN MOYEN DE LIER GAME_ON ET VAISSEAU POUR CALCULER AUTOMATIQUEMENT LES LIMITES DE L'ÉCRAN
                self.direction = [0, 0]
            elif ((213 - 16) * 4//5 < self.coordonnees[1] - self.vitesse) and pyxel.btn(pyxel.KEY_UP) :
                self.direction = [-1, -1]
            elif (self.coordonnees[1] + self.vitesse < 213 - 16) and pyxel.btn(pyxel.KEY_DOWN) :
                self.direction = [-1, 1]
            else : 
                self.direction = [-1, 0]
        elif pyxel.btn(pyxel.KEY_RIGHT) :
            if not (self.coordonnees[0] - self.vitesse < 213 - (16+8)) : # CHERCHER UN MOYEN DE LIER GAME_ON ET VAISSEAU POUR CALCULER AUTOMATIQUEMENT LES LIMITES DE L'ÉCRAN
                self.direction = [0, 0]
            elif ((213 - 16) * 4//5 < self.coordonnees[1] - self.vitesse) and pyxel.btn(pyxel.KEY_UP) :
                self.direction = [1, -1]
            elif (self.coordonnees[1] + self.vitesse < 213 - 16) and pyxel.btn(pyxel.KEY_DOWN) :
                self.direction = [1, 1]
            else : 
                self.direction = [1, 0]
        elif pyxel.btn(pyxel.KEY_UP) :
            if not ((213 - 16) * 4//5 < self.coordonnees[1] - self.vitesse) : # CHERCHER UN MOYEN DE LIER GAME_ON ET VAISSEAU POUR CALCULER AUTOMATIQUEMENT LES LIMITES DE L'ÉCRAN
                self.direction = [0, 0]
            else :
                self.direction = [0, -1]
        elif pyxel.btn(pyxel.KEY_DOWN) :
            if not (self.coordonnees[1] + self.vitesse < 213 - 16) : # CHERCHER UN MOYEN DE LIER GAME_ON ET VAISSEAU POUR CALCULER AUTOMATIQUEMENT LES LIMITES DE L'ÉCRAN
                self.direction = [0, 0]
            else :
                self.direction = [0, 1]
        # Actualisation des coordonnées
        self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse * self.direction[1]
        



    def draw_vaisseau(self) : 
        # En cas de game over
        if self.game_over :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 24, 16, 16, 5)
            sleep(13.3)
            pyxel.quit
        pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 8, 16, 16, 5) 
        
        
        
    def draw_vies(self):
    #Dessine les cœurs représentant les vies restantes du vaisseau
        for i in range(self.vies):
            pyxel.blt(5 + i * 18, 5, 0, 32, 0, 16, 16, 0)  # Affiche un cœur pour chaque vie
            if self.vies == 0:  # Vérifie si le joueur n'a plus de vies
                pyxel.text(85, 100, "GAME OVER", pyxel.COLOR_RED)
        
        
    
        
        
        
        
    def perdre_vies(self):
        # Réduit le nombre de vies lorsque le vaisseau est touché
        if self.vies > 0:
             self.vies -= 1
         
         
         
    def draw_fond(self):
        #Dessine un fond étoilé dynamique
        pyxel.cls(0) # fond en noir
        for i in range(100):  # Génère 100 étoiles aléatoires
            x = random.randint(0, pyxel.width - 1)
            y = random.randint(0, pyxel.height - 1)
            couleur = random.choice([7, 10, 12])  # Blanc, bleu clair, ou gris clair
            pyxel.pset(x, y, couleur)  # Place un point (étoile) à la position (x, y)

class Alien :
    def __init__(self):
        self.in_life = True
        self.coeur = 4
        self.coordonnes = [random.randint(0, 213-16), random.randint(0, 213//3)]

class Game_on :
    def __init__(self, l: int, h: int) :
        """Crée l'écran de début de partie
        Prec: _l, largeur de l'écran
            _h hauteur de l'écran"""
        self.new_game = True 
        # Initialisation de la fenêtre l x h  pyxel
        self.ecran = [l, h]
        pyxel.init(l, h, title = "Sous-marin", fps = 13, quit_key = pyxel.KEY_ESCAPE)
        pyxel.load("6.pyxres")  # Chargement du fichier 6.pyxres
        pyxel.run(self.update, self.draw)
        
    # Game loop
    def update(self) : # Update game logic
        if self.new_game : 
            self.vaisseau = Vaisseau(self.ecran[0]//2, self.ecran[1]//4*3) # Initialise le vaisseau au centre et 3/4 bas de l'écran
            self.new_game = False # Empêche la réinitialisation à chaque boucle
        if pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_LEFT) :
            self.vaisseau.mouvements_normaux()
            self.vaisseau.perdre_vies()

    def draw(self):
        pyxel.cls(13)  # Clear the screen and fill it with a colour
        self.vaisseau.draw_vaisseau()
        self.vaisseau.draw_vies()
        self.vaisseau.draw_fond()
        
        
Game_on(213, 213)  # Run the game
