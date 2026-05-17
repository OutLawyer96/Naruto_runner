import pygame
import random
import sys

pygame.init()

screen_width = 1000
screen_height = 500

score = 0
player_lives = 3
font = pygame.font.Font(None,36)
game_over_font = pygame.font.Font(None,64)

background_image = pygame.image.load("assets/night.jpg")
background_image = pygame.transform.scale(background_image,(screen_width,screen_height))
bg_x=0 #initialization bg x coordinate
speed_increase_rate =0 #moving background screen

#syntax for making screen
screen= pygame.display.set_mode((screen_width,screen_height))
pygame.display.set_caption("Realm Quest") #name of game

#making the character
player_bullets =[]
player_shield=[]
class character:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.img = pygame .image.load("assets/player1.png")#adding the player character image
        self.img = pygame.transform .scale(self.img,(100,100))#dimension of player is 100 100
        self.rect = self.img.get_rect()# rectangle will take dimension of the image
        self.rect.center = (x,y)
        self.run_animation_count=0
        self.img_list=["assets/naruto1.gif","assets/naruto2.gif","assets/naruto3.gif","assets/naruto4.gif","assets/naruto5.gif","assets/naruto6.gif"]
        self.is_jump = False
        self.jump_count = 15
        self.bullet_img= 'assets/bullet.png'
        self.shield_img= 'assets/shield.png'
    def draw(self):
        self.rect.center = (self.x,self.y)
        screen.blit(self.img,self.rect)
    #function for changing animation of the character
    def run_animation_player(self):
        if(not self.is_jump):
            self.img = pygame.image.load(self.img_list[int(self.run_animation_count)])
            self.img = pygame.transform.scale(self.img,(100,100))
            self.run_animation_count+=0.5
            self.run_animation_count=self.run_animation_count % 6 #so it stays less than 4
        
    #mking a function for jump
    def jump(self):
        if(self.jump_count>-15):
            n=1
            if(self.jump_count<0):
                n=-1
            self.y-=((self.jump_count**2)/10)*n
            self.jump_count-=1
        else:
            self.is_jump=False
            self.jump_count = 15
            self.y =386

    def shoot(self):
        bullet = Bullet(self.x+5,self.y-18,self.bullet_img)
        player_bullets.append(bullet)
    
    def shield(self):
        shield = Shield(self.x+10 , self.y,self.shield_img)
        player_shield.append(shield)

enemies =[]
class Enemy:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.img = pygame .image.load("assets/enemy1.png")#adding the enemy character image
        self.img = pygame.transform .scale(self.img,(75,75))#dimension of enemy is 75 75
        self.rect = self.img.get_rect()# rectangle will take dimension of the image
        self.rect.center = (x,y)
        self.run_animation_count=0
        self.img_list=["assets/GHOST5.png","assets/GHOST5.png","assets/GHOST5.png"]
        self.is_jump = False
        self.jump_count = 15
        self.bullet_img= 'assets/BIRD2.png'
    def draw(self):
        self.rect.center = (self.x,self.y)
        screen.blit(self.img,self.rect)

    def run_animation_enemy(self):
            self.img = pygame.image.load(self.img_list[int(self.run_animation_count)])
            self.img = pygame.transform.scale(self.img,(75,75))
            self.run_animation_count+=0.5
            self.run_animation_count=self.run_animation_count % 3 #so it stays less than 3
    def shoot(self):
        bullet = Enemy_Bullet(self.x,self.y-18,self.bullet_img)
        player_bullets.append(bullet)

class Bullet:
    def __init__(self,x,y,img):
        self.x =x
        self.y =y
        self.img = pygame.image.load(img)
        self.img = pygame.transform.scale(self.img,(30,30))
        self.rect = self.img.get_rect()
        self.rect.center = (x,y)
        self.bullet_img= 'assets/bullet.png'
        
    def draw(self):
        self.rect.center = (self.x,self.y)
        screen.blit(self.img,self.rect)

    def move(self,vel):
        self.x +=vel

    def off_screen(self):
        return(self.x<=0 or self.x>=screen_width)




    def off_screen(self):
        return(self.x<=0 or self.x>=screen_width)

enemy_bullets=[]   
class Enemy_Bullet:
    def __init__(self,x,y,img):
        self.x =x
        self.y =y
        self.img = pygame.image.load(img)
        self.img = pygame.transform.scale(self.img,(70,70))
        self.rect = self.img.get_rect()
        self.rect.center = (x,y)
        self.bullet_img= 'assets/BIRD2.png'

    def draw(self):
        self.rect.center = (self.x,self.y)
        screen.blit(self.img,self.rect)

    def move(self,vel):
        self.x -=vel

    def off_screen(self):
        return(self.x<=0 or self.x>=screen_width)
    

player=character(100,386)
#assigning a variable running which will control starting and exiting game
running = True
clock = pygame.time.Clock()
last_enemy_spawn_time = pygame.time.get_ticks()
last_bullet_spawn_time= pygame.time.get_ticks()

#loop for running game
while running:
    score +=1
    for event in pygame.event.get():

        #for quitting
        if event.type == pygame.QUIT:
            running = False

        #for jump 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE: #pressing space bar
                player.is_jump=True
            if event.key == pygame.K_RIGHT:
                player.shoot()
            if event.key == pygame.K_LEFT:
                player.shield()
    speed_increase_rate+=0.006 #increasing speed
    bg_x-=(10+ speed_increase_rate) #setting speed of background
    if bg_x<=-screen_width:
        bg_x = 0

    #blit is for printing the screen... 0,0 are coordinates
    #screen.blit(background_image,(0,0))
    #to make background move
    screen.blit(background_image,(bg_x,0))
    screen.blit(background_image,(screen_width + bg_x ,0))
    current_time = pygame.time.get_ticks()
    current_bullet_time = pygame.time.get_ticks()
    if current_time - last_enemy_spawn_time>=3000:
        if random.randint(0,100)<3:
            enemy_x=screen_width + 900
            enemy_y= 396
            enemy = Enemy(enemy_x,enemy_y)
            enemies.append(enemy)
            last_enemy_spawn_time = current_time
            if current_bullet_time - last_bullet_spawn_time>=0:
                 if random.randint(0,100)<100:
                    enemy_bullet_x=enemy_x
                    enemy_bullet_y=360
                    enemy_bullet_img= 'assets/BIRD2.png'
                    enemy_bullet = Enemy_Bullet(enemy_bullet_x,enemy_bullet_y,enemy_bullet_img)
                    enemy_bullets.append(enemy_bullet)
                    last_bullet_spawn_time = current_bullet_time

                
    for enemy_bullet in enemy_bullets:
            enemy_bullet.draw()
            enemy_bullet.move(20)
            if enemy_bullet.rect.colliderect(player.rect):
                speed_increasing_rate=0
                player_lives-=1
                enemy_bullets.remove(enemy_bullet)


    for enemy in enemies:
        enemy.x-=(15+speed_increase_rate)
        enemy.draw()
        enemy.run_animation_enemy()

        #collision 1
        if enemy.rect.colliderect(player.rect):
            speed_increasing_rate=0
            player_lives-=1
            enemies.remove(enemy)
        
        #collision 2
        for bullet in player_bullets:
            if pygame.Rect.colliderect(enemy.rect,bullet.rect):
                player_bullets.remove(bullet)
                enemies.remove(enemy)
                score+=20
            

        #collision 4
        for bullet in player_bullets:
            if pygame.Rect.colliderect(enemy_bullet.rect,bullet.rect):
                player_bullets.remove(bullet)
                enemy_bullets.remove(enemy_bullet)
                score+=20

    for bullet in player_bullets:
        if(bullet.off_screen()):
            player_bullets.remove(bullet)
        else:
            bullet.draw()
            bullet.move(10)
    if player_lives<=0:
        game_over_text = game_over_font.render("GAME OVER",True,(225,225,225))
        screen.blit(game_over_text,(screen_width//2 - 120 , screen_height//2))
        pygame.display.update()
        pygame.time.wait(2000)
        pygame.quit
        sys.exit()

    #display text
    live_text = font.render(f"Lives:{player_lives}",True,(0,0,0))
    screen.blit(live_text,(screen_width-120,10))
    score_text = font.render(f"Score:{score}",True,(0,0,0))
    screen.blit(score_text,(20,10))
    if(player.is_jump):
        player.jump()
    player.draw()
    player.run_animation_player()
    pygame.display.update()
    #setting fps 30
    clock.tick(30)

pygame.quit()