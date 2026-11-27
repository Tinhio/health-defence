import pygame # importation de la librairie pygame
import Classe
import Menu # menu d'accueil
import sys # pour fermer correctement l'application
import math

import Menu_options # ecran d'options (touche Echap)

# lancement des modules inclus dans pygame
pygame.init() 

# création d'une fenêtre de 900 par 600
screen = pygame.display.set_mode((900,600))
pygame.display.set_caption("Space Invaders") # titre de la fenêtre
# chargement de l'image de fond
fond = pygame.image.load('Image/background.png')

liste_ennemis = [] # ennemis a l'ecran ; le premier de la liste est le plus avance
mechant = Classe.Ennemi_1() # premier ennemi de la partie
liste_ennemis.append(mechant)

# creation de la tour posee sur la carte
la_tour1 = Classe.Tour('tour_de_base') # tour de base, pas encore amelioree
coeur = pygame.image.load('Image/coeur.png')
fin_x, fin_y = Classe.coordonnees[-1]  # dernier point du parcours
coeur_rect = coeur.get_rect(center=(fin_x - 70, fin_y + 24))  # centre sur la piste

# petits coeurs de vie : memes proportions que coeur.png
coeur_redimention = pygame.transform.scale(coeur, (24, 20))

image_menu = pygame.image.load('Image/Menu.png') # image du menu d'accueil

liste_balles = []  # lasers en vol

liste_tours = [la_tour1] 

compteur_apparition = 0 # images ecoulees depuis le dernier ennemi cree

angle = 0  # orientation de la tour 

vie = 3 # vies restantes : autant de coeurs affiches en haut

score = 0 # points gagnes

manche = 1 # niveau de difficulte : plus la manche est elevee, plus les ennemis sont rapides

piece = 20 # argent de depart : de quoi payer une tour de base (20 pieces)

# piece de monnaie affichee apres le texte Argent (pygame ne lit pas le .avif : version png)
piece_image = pygame.transform.scale(pygame.image.load('Image/piece.png'), (32, 32))

# police pixel art style arcade (Police Press Start 2P, dossier Font/)
chemin_police = 'Font/PressStart2P-Regular.ttf'
police_gameOver = pygame.font.Font(chemin_police, 64)
police_message = pygame.font.Font(chemin_police, 24)
police_score = pygame.font.Font(chemin_police, 16)
game_over = False

tir_sound = pygame.mixer.Sound('Son/tir.wav')
mort_sound = pygame.mixer.Sound('Son/mort.wav')
ennemis_sound = pygame.mixer.Sound('Son/ennemis.wav')
sons_bruitages = [tir_sound, mort_sound, ennemis_sound]



horloge = pygame.time.Clock() # sert a limiter le jeu a 60 images par seconde

# menu d'accueil : la partie ne demarre qu'apres un clic sur JOUER
Menu.menu_accueil(screen, fond, sons_bruitages)


### BOUCLE DE JEU  ###
running = True # variable pour laisser la fenêtre ouverte


while running : # boucle infinie pour laisser la fenêtre ouverte
    ### Gestion des événements  ###
    for event in pygame.event.get(): # parcours de tous les event pygame dans cette fenêtre
        if event.type == pygame.QUIT : # si l'événement est le clic sur la fermeture de la fenêtre
            running = False # running est sur False
            sys.exit() # pour fermer correctement

    # recommence une partie, seulement si la precedente est perdue
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over :
            liste_ennemis.clear()
            liste_balles.clear()
            la_tour = Classe.Tour('tour_de_base')
            liste_tours = [la_tour]
            vie = 3
            game_over = False
            compteur_apparition = 0
            angle = 0
            mechant = Classe.Ennemi_1()
            liste_ennemis.append(mechant)
            score = 0
            manche = 1
            piece = 20 # l'argent repart au montant de depart
            prix = 20 # le prix de l'amelioration repart de zero

        x_souris, y_souris = pygame.mouse.get_pos() # position de la souris
        if (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE) or (0 < x_souris < 64 and 50 < y_souris < 114 and event.type == pygame.MOUSEBUTTONDOWN and event.button == 1): # touche Echap ou sur le bouton menu
            Menu_options.menu_options(screen, fond, sons_bruitages) # options en pause

        # achat de l'amelioration : le clic est traite ici, dans la boucle des evenements
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 :
            tour_cliquee = None
            for la_tour in liste_tours : # on cherche la tour sous le clic
                if la_tour.position < x_souris < la_tour.position + 64 and la_tour.hauteur < y_souris < la_tour.hauteur + 64 :
                    tour_cliquee = la_tour
                    break # une seule tour sous le clic
            if tour_cliquee is not None : # clic sur une tour : on l'ameliore si on a l'argent
                if piece >= tour_cliquee.prix_amelioration :
                    tour_cliquee.cadence = max(1, tour_cliquee.cadence - 2) # cadence de tir plus rapide, jamais sous 1
                    piece -= tour_cliquee.prix_amelioration # chaque clic coute le prix affiche
                    tour_cliquee.prix_amelioration = (tour_cliquee.prix_amelioration * 3)//2 # le prix augmente a chaque amelioration
            else: # clic dans le vide : on achete une tour de base
                prix_tour = Classe.Types_tours['tour_de_base']['prix']  # Récupère le prix (20 pièces)
                if piece >= prix_tour:
                    piece -= prix_tour  # On retire l'argent
                    prix_tour += (prix_tour * 2)  # Le prix de la prochaine tour augmente
                    nouvelle_tour = Classe.Tour('tour_de_base')
                    nouvelle_tour.position = x_souris - 32  # Centre l'image sur le curseur
                    nouvelle_tour.hauteur = y_souris - 32
                    liste_tours.append(nouvelle_tour)

    # partie perdue : on affiche l'ecran de fin et on arrete la simulation
    if game_over :
        voile = pygame.Surface((900, 600), pygame.SRCALPHA)
        voile.fill((0, 0, 0, 200))
        screen.blit(fond, (0, 0))
        screen.blit(voile, (0, 0))
        texte = police_gameOver.render("GAME OVER", True, (255, 0, 0))
        screen.blit(texte, texte.get_rect(center=(450, 200)))  # centré dans la fenêtre 900x600
        texte = police_message.render(f"Score : {score}", True, (255, 0, 0))
        screen.blit(texte, texte.get_rect(center=(450, 280)))
        texte = police_message.render("Appuie sur R pour recommencer", True, (255, 0, 0))
        screen.blit(texte, texte.get_rect(center=(450, 450)))
        pygame.display.update()
        horloge.tick(60)
        continue  # on repart au debut de la boucle : rien n'avance pendant le game over    

    # dessin du fond
    screen.blit(fond,(0,0))

    # infos du joueur alignees a gauche sur x=640 : coeurs, score, argent
    for i in range(vie) :  # un coeur par vie restante
        screen.blit(coeur_redimention, (640 + i * 30, 43))
    # texte Argent suivi de l'image de la piece
    texte = police_score.render(f'Score :{score}', True, (0, 0, 0))
    screen.blit(texte, (640, 75))
    texte = police_score.render(f'Argent :{piece}', True, (0, 0, 0))
    screen.blit(texte, (640, 105))
    screen.blit(piece_image, (640 + texte.get_width() + 2, 96)) # la piece vient juste apres le texte


    x_mouse , y_mouse = pygame.mouse.get_pos()
    for la_tour in liste_tours :
        if x_mouse < la_tour.position + 64 and x_mouse > la_tour.position and y_mouse < la_tour.hauteur + 64 and y_mouse > la_tour.hauteur :
            pygame.draw.circle(screen, (255, 255, 255), (la_tour.position + 32, la_tour.hauteur + 32), la_tour.portee, 1) # cercle de la portée de la tour
            texte = police_score.render(f"{la_tour.prix_amelioration}", True, (0, 0, 0))
            screen.blit(texte, (la_tour.position, la_tour.hauteur - 20))
            screen.blit(piece_image, (la_tour.position + texte.get_width() + 2, la_tour.hauteur - 28)) # la piece vient juste apres le texte

    # le coeur est dessine avant les ennemis pour qu'ils passent devant
    screen.blit(coeur, coeur_rect)

    screen.blit(image_menu, (0, 50)) # bouton menu en bas a droite

    # tir continu : un laser toutes les la_tour.cadence images, vers l'ennemi
    for x in liste_tours :
        cible = None
        for y in liste_ennemis : # on cherche le premier ennemi dans la portée de la tour
            dx, dy = y.position - x.position - 8, y.hauteur - x.hauteur - 8
            distance = math.sqrt(dx**2 + dy**2)  # distance entre la tour et l'ennemi
            if distance < x.portee :
                cible = y
                break # on ne tire que sur le premier ennemi dans la portée
            else:
                x.compteur = 0 # on ne tire pas si aucun ennemi n'est dans la portée
        if cible is not None:
            # angle en degres ; -90 car les canons de tour.png pointent vers le haut
            x.angle = -math.degrees(math.atan2(dy, dx)) - 90
            x.compteur += 1
            if x.compteur >= x.cadence :
                x.compteur = 0
                # le laser part du centre de la tour, vers l'ennemi
                liste_balles.append(Classe.Balle(x.position + 32, x.hauteur + 32, dx, dy,x.degats))
                tir_sound.play() # lecture du son de tir

    
    for la_tour in liste_tours :
        img = pygame.transform.rotate(la_tour.image, la_tour.angle)
        # recentrage obligatoire : rotate() agrandit l'image, +32 = demi-taille de la tour
        screen.blit(img, img.get_rect(center=(la_tour.position + 32, la_tour.hauteur + 32)))


    # apparition d'un nouvel ennemi toutes les INTERVALLE_APPARITION images
    compteur_apparition += 1
    if compteur_apparition >= 180 :
        compteur_apparition = 0
        liste_ennemis.append(Classe.Ennemi_1())

    for mechant in liste_ennemis[:] :  # copie : on retire des ennemis pendant le parcours
        mechant.deplacer()
        screen.blit(mechant.image, (mechant.position, mechant.hauteur))
        # contact avec le coeur : l'ennemi est detruit et fait perdre une vie
        if mechant.position > 780 :
            liste_ennemis.remove(mechant) # suppression de l'ennemi qui touche le coeur
            vie -= 1
            

    if vie <= 0 : # plus de coeur : la partie est perdue
        game_over = True
        mort_sound.play() # lecture du son de mort

    # deplacement et dessin des lasers
    for balle in liste_balles[:] : # copie : on retire des balles pendant le parcours
        balle.deplacer()
        img = pygame.transform.rotate(balle.image, balle.angle)
        screen.blit(img, img.get_rect(center=(balle.position, balle.hauteur)))
        if balle.position < 0 or balle.position > 900 or balle.hauteur < 0 or balle.hauteur > 600 :
            liste_balles.remove(balle) # suppression de la balle si elle sort de l'écran
        
        for ennemi in liste_ennemis[:] :  # copie : on retire des ennemis pendant le parcours
            if balle.position < ennemi.position + 64 and balle.position > ennemi.position - 64 and balle.hauteur < ennemi.hauteur + 64 and balle.hauteur > ennemi.hauteur - 64 :
                ennemi.prendre_degats(balle.degats) # l'ennemi prend les degats de la balle
                if ennemi.vivant == False : # si l'ennemi est mort
                    liste_ennemis.remove(ennemi) # suppression de l'ennemi si il est touché
                    score += 120 # gain par ennemi detruit
                    piece += 6 # pieces gagnees par ennemi detruit
                    ennemis_sound.play() # lecture du son d'ennemi touché
                liste_balles.remove(balle) # suppression de la balle si elle touche l'ennemi
                break  # on ne peut toucher qu'un seul ennemi par balle     

    pygame.display.update() # affiche tout ce qui vient d'etre dessine
    horloge.tick(60) # 60 images par seconde au maximum
