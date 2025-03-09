#!/usr/bin/env python3
from time import sleep
import pyxel 
import random


# JUSQU'À L'AUTOMATISATION COMPLÈTE DE L'ÉCRAN, SUPPOSONS QUE LE NÔTRE FASSE TOUJOURS 213 x 213 PYXELS

class Vaisseau:
    """Cree le vaisseau d'un joueur."""
    def __init__(self, x: int, y: int) -> None :
        """Initialise les attributs du vaisseau.
        x, abscisse du vaisseau
        y, ordonnée du vaisseau"""
        # Attributs lies au jeu
        self.score = 0
        self.ecran = (x*2, y * 4//3) # Screen playing size

        # Attributs lies aux mouvements du vaisseau
        self.coordonnees = [x, y] 
        self.direction = [0, 0] 
        self.vitesse = 2.69 
        self.justtouched = False

        #self.munitions = 69  # Nombre de munitions restantes
        #self.missiles = 31  # Nombre de missiles disponibles

        # Attributs lies a l'etat du vaisseau
        self.vies = 5
        self.in_life = True

    def mouvements_normaux(self) -> None :
        """Gère les déplacements d'un vaisseau dans toutes les directions."""
        # Initialise une direction neutre a chaque frame
        self.direction = [0,0]

        # Deplacements
        if pyxel.btn(pyxel.KEY_LEFT) and self.coordonnees[0] > 0:  # à gauche
            self.direction[0] = -1
        if pyxel.btn(pyxel.KEY_RIGHT) and self.coordonnees[0] < self.ecran[0] - 16:  # à droite
            self.direction[0] = 1
        if pyxel.btn(pyxel.KEY_UP) and self.coordonnees[1] > 0:  # vers le haut
            self.direction[1] = -1
        if pyxel.btn(pyxel.KEY_DOWN) and self.coordonnees[1] < self.ecran[1] - 16:  # vers le bas
            self.direction[1] = 1

        # Met à jour les coordonnées en fonction de la direction et de la vitesse
        self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse * self.direction[1]

    def draw_vaisseau(self) -> None :
        """Dessine le vaisseau et ses attributs."""
        # Indique le score a l'ecran
        pyxel.text(2, self.ecran[1] - 16, f"Score : {self.score}",7)

        # Instant ou le vaisseau se fait tuer
        if self.vies == 0 : 
            sleep(2.6)
            self.vies = -1 # Evite de repeter sleep(2.6)
            self.in_life = False
        # Etat du vaisseau : mort, fantome
        if self.vies < 0 :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 24, 16, 16, 5)  # image du fantôme du vaisseau
            pyxel.text(85, 100, "GAME OVER", pyxel.COLOR_RED)
        # Etat du vaisseau : en vie
        else :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 8, 16, 16, 5)  # l'image du vaisseau fonctionel

        # Dessine les cœurs représentant les vies restantes
        for i in range(self.vies) :
            pyxel.blt(i * 18, 5, 0, 32, 0, 16, 16, 0) 

    def perte_vies(self):
        """Réduit le nombre de vies d'un vaisseau encore en etat."""
        if self.vies > 0 : 
            self.vies = self.vies - 1 

class File :
    """Crée des files, structures en FIFO."""
    def __init__(self) -> None :
        """Crée une file vide"""
        self.content = []

    def is_empty(self) -> bool :
        """Teste si une file est vide"""
        return len(self.content) == 0
    
    def enqueue(self, elt: any) :
        """Ajoute un élément dans une file"""
        self.content.append(elt)

    def defile(self) -> any :
        """Défile le premier élément de la file"""
        if not self.is_empty() :
            valeur = self.content[0]
            del self.content[0]
            return valeur
        else :
            raise ValueError("La pile est vide")
        
    def tete(self) -> any :
        """Renvoie le premier élément de la file"""
        if not self.is_empty() :
            return self.content[0]
        else :
            return ValueError("La pile est vide")
        
    def fin(self) -> any :
        """Renvoie le dernier élément de la file"""
        if not self.is_empty() :
            return self.content[-1]
        else : 
            return ValueError("La pile est vide")

class Balles:
    """Gère les balles d'un vaisseau."""
    def __init__(self, vaisseau: Vaisseau) -> None :
        self.vaisseau = vaisseau
        # Projectiles des canonss 
        self.canons_externes = File()
        self.canons_doubles = File()
        # Attribut des canons
        self.vitesse = 3

    def tirer(self) -> None :
        """Ajoute de nouveaux projectiles à la file pour les canons externes et doubles."""
        if pyxel.btnp(pyxel.KEY_Q):
            self.canons_externes.enqueue([self.vaisseau.coordonnees[0] - 6, self.vaisseau.coordonnees[1] - 12])
            self.canons_externes.enqueue([self.vaisseau.coordonnees[0] + 5, self.vaisseau.coordonnees[1] - 12])
        if pyxel.btnp(pyxel.KEY_A):
            self.canons_doubles.enqueue([self.vaisseau.coordonnees[0] - 1, self.vaisseau.coordonnees[1] - 10])
            self.canons_doubles.enqueue([self.vaisseau.coordonnees[0] + 9, self.vaisseau.coordonnees[1] - 10])

    def update(self):
        """Met à jour la position de tous les projectiles dans la file pour les canons externes et doubles."""
        # Met à jour les positions des projectiles dans canons_externes
        temp_externes = File()
        while not self.canons_externes.is_empty():
            projectile = self.canons_externes.defile()
            projectile[1] = projectile[1] - self.vitesse  # Ajuse les coordonnees des projectiles en ajoutant la vitesse a l axe des ordonnees
            if projectile[1] > 0:  # Vérifie si le projectile est toujours dans l'écran
                temp_externes.enqueue(projectile)
        self.canons_externes = temp_externes

        # Met à jour les positions des projectiles dans canons_doubles
        temp_doubles = File()
        while not self.canons_doubles.is_empty():
            projectile = self.canons_doubles.defile()
            projectile[1] -= self.vitesse  # Déplace les projectiles vers le haut
            if projectile[1] > 0:  # Vérifie si le projectile est toujours dans l'écran
                temp_doubles.enqueue(projectile)
        self.canons_doubles = temp_doubles

    def draw_munitions(self):
        """Dessine les balles pour les canons externes et doubles."""
        # Dessine les projectiles dans canons_externes
        temp_externes = File()
        while not self.canons_externes.is_empty():
            projectile = self.canons_externes.defile()
            pyxel.blt(projectile[0], projectile[1], 0, 0, 104, 16, 16, 5) # Boules de feu
            temp_externes.enqueue(projectile)
        self.canons_externes = temp_externes

        # Dessine les projectiles dans canons_doubles
        temp_doubles = File()
        while not self.canons_doubles.is_empty():
            projectile = self.canons_doubles.defile()
            # Missiles 
            pyxel.blt(projectile[0], projectile[1], 0, 8, 80, 8, 8, 5)
            pyxel.blt(projectile[0] + 3, projectile[1] + 7, 0, 56, 128, 3, 6, 5) 
            pyxel.blt(projectile[0] + 2, projectile[1] + 7, 0, 56, 128, -3, 8, 5)
            temp_doubles.enqueue(projectile)
        self.canons_doubles = temp_doubles


class Alien :
    """Cree des aliens."""
    def __init__(self, x: int, y: int) -> None:
        # Attributs lies au jeu 
        self.ecran = (x,y)

        # Attributs lies a l'etat de l'alien
        self.in_life = True        
        self.coeurs = 2
        self.in_touch = False

        # Attributs lies aux mouvments de l'alien
        self.direction = [0,0]
        self.vitesse = 0.3
        self.coordonnees = [random.randint(5, x-16), random.randint(0, y) // 3]

    def deplacements(self) -> None:
        """Deplacer les aliens du haut vers le bas de l'ecran et aleatoirement de gauche a droite."""
        choix = random.choice([-1, 0, 1])*3
        self.direction = [choix, 1]
        if 0 < (self.coordonnees[0] + self.vitesse * self.direction[0]) < self.ecran[0] - 16 : # Verifie que l'alien se deplace dams l'ecran
            self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
            self.coordonnees[0] = self.coordonnees[0] + self.vitesse * self.direction[0]
        else :
            self.coordonnees[0] = self.coordonnees[0] * (-1) + self.vitesse * self.direction[0]
        self.coordonnees[1] = self.coordonnees[1] + self.vitesse
        
    def draw_alien(self) :
        if self.coeurs > 0 :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 16, 40, 16, 16, 5)
        else :
            pyxel.blt(self.coordonnees[0], self.coordonnees[1], 0, 0, 56, 16, 16, 5)

    def perte_vies(self) :
        self.coeurs = self.coeurs - 1
        if self.coeurs < 0 :
            self.in_life = False
       
class Vague :
    """Cree differentres vagues d'ennemis"""
    def __init__(self, level: int) :
        self.niveau = level

class Game_on:
    """Classe principale pour gérer le jeu."""
    def __init__(self, l: int, h: int):
        self.lh = (l, h)
        self.new_game = True 

        self.vaisseau = Vaisseau(l // 2, h * 3 // 4)  # Crée un nouveau vaisseau
        self.ennemis = []
        for _ in range(10):
            self.ennemis.append(Alien(l, h))

        self.balles = Balles(self.vaisseau)

        pyxel.init(l, h, title="Sous-marin?", fps=30, quit_key=pyxel.KEY_ESCAPE)  # Initialise la fenêtre
        pyxel.load("6.pyxres")  # Charge les ressources graphiques
        pyxel.run(self.update, self.draw)  # Lance la boucle principale du jeu

    def draw_fond(self) -> None :
        """Dessine un fond étoilé dynamique."""
        for _ in range(100):  # Génère 100 étoiles
            x = random.randint(0, pyxel.width - 1)  # Position x aléatoire
            y = random.randint(0, pyxel.height - 1)  # Position y aléatoire
            couleur = random.choice([7, 10, 12])  # Couleur aléatoire parmi blanc, bleu clair, gris clair
            pyxel.pset(x, y, couleur)  # Place une étoile à la position (x, y)

    def collision(self, vaisseau: Vaisseau, ennemi: Alien) -> bool :
        """Vérifie les collisions possibles entre un alien et un vaisseau."""
        # Verifie la collision physique entre un alien et le vaisseau
        if not ennemi.in_touch and (ennemi.in_life and vaisseau.in_life) :
            if (abs(vaisseau.coordonnees[0] - ennemi.coordonnees[0]) < 10) and (abs(vaisseau.coordonnees[1] - ennemi.coordonnees[1]) < 9) :
                ennemi.in_touch = True
                vaisseau.justtouched = True
                return True
                
        # Vérifie la collision entre les balles et l'alien
        temp_externes = File()
        while not self.balles.canons_externes.is_empty():
            projectile = self.balles.canons_externes.defile()
            if (abs(projectile[0] - ennemi.coordonnees[0]) < 10) and (abs(projectile[1] - ennemi.coordonnees[1]) < 9):
                ennemi.perte_vies()
            else:
                temp_externes.enqueue(projectile)
        self.balles.canons_externes = temp_externes

        temp_doubles = File()
        while not self.balles.canons_doubles.is_empty():
            projectile = self.balles.canons_doubles.defile()
            if (abs(projectile[0] - ennemi.coordonnees[0]) < 10) and (abs(projectile[1] - ennemi.coordonnees[1]) < 9):
                ennemi.perte_vies()
            else:
                temp_doubles.enqueue(projectile)
        self.balles.canons_doubles = temp_doubles

        return False

    def update(self):
        """Mise à jour de la logique du jeu."""
        if self.new_game:  # Si c'est une nouvelle partie
            self.new_game = False  # Désactive le statut de nouvelle partie

        self.balles.tirer()
        self.balles.update()

        if pyxel.btnp(pyxel.KEY_V):
            self.vaisseau.perte_vies()  # Simule une collision pour tester la perte de vie

        for ennemi in self.ennemis:
            ennemi.deplacements()
            if self.collision(self.vaisseau, ennemi):
                self.vaisseau.vies -= 1
            if ennemi.coeurs == 0 and ennemi.in_life:
                self.vaisseau.score += 1
                ennemi.in_life = False

        self.vaisseau.mouvements_normaux()  # Met à jour les déplacements du vaisseau

    def draw(self):
        """Dessine les éléments à l'écran."""
        pyxel.cls(0)  # Efface l'écran avec une couleur noire
        self.draw_fond()
        self.vaisseau.draw_vaisseau()
        for ennemi in self.ennemis:
            ennemi.draw_alien()
        self.balles.draw_munitions()

Game_on(213, 213)