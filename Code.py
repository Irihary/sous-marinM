from time import sleep
import pyxel 
import random


# JUSQU'À L'AUTOMATISATION COMPLÈTE DE L'ÉCRAN, SUPPOSONS QUE LE NÔTRE FASSE TOUJOURS 213 x 213 PYXELS

class Vaisseau:
    """Classe représentant le vaisseau du joueur."""
    def __init__(self, x: int, y: int):
        """Initialise les attributs du vaisseau
        x, abscisse du vaisseau
        y, ordonnée du vaisseau"""
        self.score = 0

        self.ecran = (x*2, y * 4//3)
        self.coordonnees = [x, y]  # Position du vaisseau
        self.direction = [0, 0]  # Direction actuelle (x, y)
        self.vitesse = 2.69  # Vitesse de déplacement du vaisseau en pixels

        #self.munitions = 69  # Nombre de munitions restantes
        #self.missiles = 31  # Nombre de missiles disponibles

        self.vies = 3  # Nombre de vies du vaisseau

        self.essence = 5000 # Réserve d'essence disponible, en litres

    def mouvements_normaux(self):
        """Gère les déplacements dans toutes les directions."""
        self.direction = [0,0]
        if pyxel.btn(pyxel.KEY_LEFT) and self.coordonnees[0] > 0:  # Déplacement à gauche
            self.direction[0] = -1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.coordonnees[0] < self.ecran[0] - 16:  # Déplacement à droite
            self.direction[0] = 1
        if pyxel.btn(pyxel.KEY_UP) and self.coordonnees[1] > 0:  # Déplacement vers le haut
            self.direction[1] = -1
        if pyxel.btn(pyxel.KEY_DOWN) and self.coordonnees[1] < self.ecran[1] - 16:  # Déplacement vers le bas
            self.direction[1] = 1

        # Met à jour les coordonnées en fonction de la direction et de la vitesse
        self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse * self.direction[1]

    def draw_vaisseau(self):
        """Dessine le vaisseau."""
        pyxel.text(2, self.ecran[1] - 16, f"Score : {self.score}",7)
        if self.vies == 0 : 
            sleep(2.6)
            self.vies = -1
        if self.vies < 0 :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 24, 16, 16, 5)  # Affiche l'image du fantôme du vaisseau
            pyxel.text(85, 100, "GAME OVER", pyxel.COLOR_RED)
        else :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 8, 16, 16, 5)  # Affiche l'image normale du vaisseau

    def draw_essence(self) :
        """Affiche le nombre d'aliens d'essence disponible"""
        for i in range(self.essence //1000) :
            pyxel.blt(i*10, 200, 0, 0, 40, 16, 16, 5)

    def draw_vies(self):
        """Dessine les cœurs représentant les vies restantes."""
        for i in range(self.vies):  # Boucle pour dessiner un cœur par vie
            pyxel.blt(i * 18, 5, 0, 32, 0, 16, 16, 0)  # Affiche un cœur en haut à gauche            

    def perdre_vies(self):
        """Réduit le nombre de vies si le vaisseau est touché."""
        if self.vies > 0:  # Vérifie qu'il reste des vies
            self.vies = self.vies - 1  # Réduit le nombre de vies de 1

class Balles :
    """Gère tout type de balles et munitions"""
    def __init__(self, vaisseau: Vaisseau) :
        self.vaisseau = vaisseau
        self.canons_externes = [[None,None], [None,None]]
        self.canons_doubles = [[None,None], [None,None]]

    def draw_munitions(self) :
        """Dessine les balles et les missiles."""
        # LANCE-FLAMMES (canons externes)
        if pyxel.btn(pyxel.KEY_Q): 
            self.canons_externes = [[self.vaisseau.coordonnees[0] - 6, self.vaisseau.coordonnees[1] - 12], [self.vaisseau.coordonnees[0] + 5, self.vaisseau.coordonnees[1] - 12]]
            pyxel.blt(self.canons_externes[0][0], self.canons_externes[0][1], 0, 0, 104, 16, 16, 5) # Lance-flammes côté gauche
            pyxel.blt(self.canons_externes[1][0], self.canons_externes[1][1], 0, 0, 104, 16, 16, 5) # Lance-flammes côté droit

        # Missiles (Les deux canons)
        if pyxel.btn(pyxel.KEY_A) :
            self.canons_doubles = [[self.vaisseau.coordonnees[0] - 1, self.vaisseau.coordonnees[1] - 10], [self.vaisseau.coordonnees[0] + 9, self.vaisseau.coordonnees[1] - 10]] 
            # Missiles gauche-droite
            
            pyxel.blt(self.canons_doubles[0][0], self.canons_doubles[0][1], 0, 8, 80, 8, 8, 5)
            pyxel.blt(self.canons_doubles[1][0], self.canons_doubles[1][1], 0, 8, 80, 8, 8, 5)
            # Effets de lumière gauche-droite
            pyxel.blt(self.canons_doubles[0][0] + 3, self.canons_doubles[0][1] + 7, 0, 56, 128, 3, 6, 5)
            pyxel.blt(self.canons_doubles[0][0] + 2, self.canons_doubles[0][1] + 7, 0, 56, 128, -3, 8, 5)

            pyxel.blt(self.canons_doubles[1][0] + 2, self.canons_doubles[1][1] + 7, 0, 56, 128, -3, 8, 5)
            pyxel.blt(self.canons_doubles[1][0] + 3, self.canons_doubles[1][1] + 7, 0, 56, 128, 3, 6, 5)
            
            

class Alien :
    """Classe définissant les aliens"""
    def __init__(self, x: int, y: int) : 
        self.in_life = True
        self.ecran = (x,y)
        self.coeurs = 10
        self.direction = [0,0]
        self.vitesse = 0.36
        self.coordonnees = [random.randint(5, x-16), random.randint(0, y) // 3]

    def deplacements(self) :
        """Gère les déplacements verticaux"""
        choix = random.choice([-1, 0, 1])*3
        self.direction = [choix, 1]
        if 0 < (self.coordonnees[0] + self.vitesse * self.direction[0]) < self.ecran[0] - 16 :
            self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        else :
            self.coordonnees[0] = self.coordonnees[0] * (-1) + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse * self.direction[1]
        

    def draw_alien(self) :
        if self.coeurs > 0 :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 16, 40, 16, 16, 5)
        else :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 56, 16, 16, 5)

    def perte_vies(self) :
        self.coeurs = self.coeurs - 1
        if self.coeurs < 0 :
            self.in_life = False
       
class Game_on:
    """Classe principale pour gérer le jeu."""
    def __init__(self, l: int, h: int):
        self.lh = (l, h)
        self.new_game = True  # Indique si une nouvelle partie commence
        self.vaisseau = Vaisseau(l// 2, h * 3 // 4)  # Crée un nouveau vaisseau
        self.ennemis = []
        for _ in range(10) :
            self.ennemis.append(Alien(l,h))
        self.balles = Balles(self.vaisseau)

        pyxel.init(l, h, title="Sous-marin?", fps=30, quit_key=pyxel.KEY_ESCAPE)  # Initialise la fenêtre
        pyxel.load("6.pyxres")  # Charge les ressources graphiques
        pyxel.run(self.update, self.draw)  # Lance la boucle principale du jeu

    def draw_fond(self):
        """Dessine un fond étoilé dynamique."""
        for _ in range(100):  # Génère 100 étoiles
            x = random.randint(0, pyxel.width - 1)  # Position x aléatoire
            y = random.randint(0, pyxel.height - 1)  # Position y aléatoire
            couleur = random.choice([7, 10, 12])  # Couleur aléatoire parmi blanc, bleu clair, gris clair
            pyxel.pset(x, y, couleur)  # Place une étoile à la position (x, y)

    def collision(self, vaisseau: Vaisseau, ennemi: Alien):
        if ennemi.in_life == True :
            return (abs(vaisseau.coordonnees[0] - ennemi.coordonnees[0]) < 10) and (abs(vaisseau.coordonnees[1] - ennemi.coordonnees[1]) < 9)

    def update(self):
        """Mise à jour de la logique du jeu."""
        if self.new_game:  # Si c'est une nouvelle partie            
            self.new_game = False  # Désactive le statut de nouvelle partie
            
        if pyxel.btnp(pyxel.KEY_V): 
            self.vaisseau.perdre_vies()  # Simule une collision pour tester la perte de vie
                
        for i in range(len(self.ennemis)):
            self.ennemis[i].deplacements()
            if self.collision(self.vaisseau, self.ennemis[i]):
                self.vaisseau.score = (self.vaisseau.score + 1)
                self.ennemis[i].perte_vies()
                
        self.vaisseau.mouvements_normaux()  # Met à jour les déplacements du vaisseau

    def draw(self):
        """Dessine les éléments à l'écran."""
        pyxel.cls(0)  # Efface l'écran avec une couleur noire
        self.draw_fond()
        self.vaisseau.draw_vies() 
        self.vaisseau.draw_essence()
        self.vaisseau.draw_vaisseau()
        for i in range(len(self.ennemis)) :
            self.ennemis[i].draw_alien()
        self.balles.draw_munitions()
        

Game_on(213, 213)  # Démarre le jeu avec une fenêtre de 213x213 pixels