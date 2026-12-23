import pygame, math, random # imports required libraries

pygame.init()
print("Program Initiated")

################ COLOURS ################
TEAL = (62, 131, 161)
CYAN = (90, 196, 246)

WIDTH, HEIGHT = 900, 600 # sets screen width and height to 900 and 600 respectively
screen = pygame.display.set_mode((WIDTH, HEIGHT)) # creates and opens the game window
pygame.font.init()
pygame.mixer.init()
pygame.mixer.music.load("menu.mp3")


font = pygame.font.Font(None, 36)
pause_state = [pygame.image.load("pause_off.png").convert_alpha,
               pygame.image.load("pause_on.png").convert_alpha]

################ CLASSES ################
class Player:
    def __init__(self, direction = 0):
        self.health = Health(1000)
        self.radius = 20
        self.direction = direction
        self.x = WIDTH//2
        self.y = HEIGHT//2
        self.speed = 6

    def keyBinding(self):
        key = pygame.key.get_pressed()
        if key[pygame.K_w] or key[pygame.K_UP]:
            self.x += self.speed * math.cos(self.direction)
            self.y += self.speed * math.sin(self.direction)
            if collision(self.x, self.y, self.radius):
                self.x -= self.speed * math.cos(self.direction)
                self.y -= self.speed * math.sin(self.direction)
        if key[pygame.K_s] or key[pygame.K_DOWN]:
            self.x -= 0.6 * self.speed * math.cos(self.direction)
            self.y -= 0.6 * self.speed * math.sin(self.direction)
            if collision(self.x, self.y, self.radius):
                self.x += 0.6 * self.speed * math.cos(self.direction)
                self.y += 0.6 * self.speed * math.sin(self.direction)

        if key[pygame.K_a] or key[pygame.K_LEFT]:
            self.direction -= math.radians(5)
        if key[pygame.K_d] or key[pygame.K_RIGHT]:
            self.direction += math.radians(5)

    def draw(self):
        pygame.draw.circle(screen, "cyan", (self.x, self.y), self.radius)

        # pygame.draw.line(screen,"white",(self.x, self.y),
        #                  (self.x + self.radius * math.cos(self.direction),
        #                   self.y + self.radius * math.sin(self.direction)), 3)

        pygame.draw.circle(screen,"orange",
                         (self.x + 1.5 * self.radius * math.cos(self.direction),
                          self.y + 1.5 * self.radius * math.sin(self.direction)), 5)

        self.health.draw(self.x, self.y, self.radius)

class Enemy:
    def __init__(self):
        self.radius = 30
        self.health = Health(50)
        self.x = random.randint(self.radius , WIDTH - self.radius)
        self.y = random.randint(self.radius, HEIGHT - self.radius)
        self.wanders = random.randint(4, 6)
        self.destination = (random.randint(self.radius , WIDTH - self.radius),
                             random.randint(self.radius , HEIGHT - self.radius))
        overlap = 1
     ######## Spawn fix ########   
        while overlap != 0:
            self.x = random.randint(self.radius , WIDTH - self.radius)
            self.y = random.randint(self.radius, HEIGHT - self.radius)
            overlap = 0
            if math.sqrt((self.x - player.x)**2 + (self.y - player.y)**2) < self.radius + player.radius + 10:
                overlap += 1
            for enemy in enemies:
                if math.sqrt((self.x - enemy.x)**2 + (self.y - enemy.y)**2) < self.radius + enemy.radius + 5:
                    overlap += 1

    def move(self):
        dx = self.destination[0] - self.x
        dy = self.destination[1] - self.y

        distance = math.sqrt(dx ** 2 + dy ** 2)


        if math.sqrt((self.x - self.destination[0])**2 + (self.y - self.destination[1])**2) > 5:
            self.x += 1 * dx / distance
            self.y += 1 * dy / distance
        else:
            self.wanders -= 1
            if self.wanders == 0:
                self.destination = (player.x, player.y)
            else:
                self.destination = (random.randint(self.radius , WIDTH - self.radius),
                                    random.randint(self.radius , HEIGHT - self.radius))


    def draw(self):
        pygame.draw.circle(screen, (246, 206, 70), (self.x, self.y), self.radius)

        self.health.draw(self.x, self.y, self.radius)

class Button:
    def __init__(self, x, y, text):
        self.x = x
        self.y = y
        self.text = font.render(text, True, (255, 255, 255))
        self.off = pygame.transform.smoothscale_by(pygame.image.load("off.png").convert_alpha(), 1.1)
        self.on = pygame.transform.smoothscale_by(pygame.image.load("on.png").convert_alpha(), 1.1)
        self.state = self.off
        self.rect = self.state.get_rect(center = (self.x, self.y))

    def draw(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            self.state = self.on
            screen.blit(self.state, self.rect)
            return True
        elif self.rect.collidepoint(pygame.mouse.get_pos()):
            self.state = self.on
            screen.blit(self.state, self.rect)
        else:
            self.state = self.off
            screen.blit(self.state, self.rect)
        screen.blit(self.text, self.text.get_rect(center = self.rect.center))
            # return False

class Projectile:
    def __init__(self):
        self.dir = player.direction + math.pi * random.randint(-5, 5) / 180
        self.x = player.x + 10 * math.cos(self.dir)
        self.y = player.y + 10 * math.sin(self.dir)
        self.radius = 5
        self.acceleration = 0.5
        self.speed = 8
        self.max_speed = 18

    def shoot(self):
        if self.speed + self.acceleration < self.max_speed:
            self.speed += self.acceleration
        self.x += self.speed * math.cos(self.dir)
        self.y += self.speed * math.sin(self.dir)
        pygame.draw.circle(screen, "purple", (self.x, self.y), self.radius)

class Health:
    def __init__(self, MAX, fill = "green", border = "red"):
        self.max = MAX
        self.current = MAX
        self.fill = fill
        self.border = border

    def change_health(self, change):
        self.current += change
        if self.current < 0:
            self.current = 0
        elif self.current > self.max:
            self.current = self.max

    def percent(self):
        return self.current / self.max

    def draw(self, x, y, r):
        pygame.draw.rect(screen, self.border, (x - 30, y - 1.5 * r, 60, 5))
        pygame.draw.rect(screen, self.fill, (x - 30, y - 1.5 * r, 60 * self.percent(), 5))

class Bar:
    def __init__(self, MAX, rect, fill = "green", border = "red"):
        self.max = MAX
        self.current = MAX
        self.fill = fill
        self.border = border
        self.rect = rect
        self.x = WIDTH//2
        self.y = HEIGHT//2
## 0 = x, 1 = y, 2 = width, 3 = height
    def clicked(self):
        if pygame.mouse.get_pos()[0] < self.rect[0]:
            self.x = self.rect[0]
        elif pygame.mouse.get_pos()[0] > self.rect[0] + self.rect[2]:
            self.x = self.rect[0] + self.rect[2]
        else:
            self.x = (pygame.mouse.get_pos()[0] + self.rect[3] / 20) // self.rect[3] / 10 * self.rect[3] / 10
        pygame.draw.rect(screen, TEAL, (self.rect[0] - self.rect[3] // 20, self.y - 5, 710, 60))
        pygame.draw.rect(screen, "white", (100, self.y, self.x - 100, 50))

class Pause:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.off = pygame.transform.scale_by(pygame.image.load("pause_off.png").convert_alpha(), 0.1)
        self.on = pygame.transform.scale_by(pygame.image.load("pause_on.png").convert_alpha(), 0.1)
        self.state = self.off
        self.rect = self.state.get_rect(midtop = (self.x, self.y))

    def draw(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()) and pygame.mouse.get_pressed()[0]:
            self.state = self.on
            screen.blit(self.state, self.rect)
            return True
        elif self.rect.collidepoint(pygame.mouse.get_pos()):
            self.state = self.on
            screen.blit(self.state, self.rect)
            return False
        else:
            self.state = self.off
            screen.blit(self.state, self.rect)
            return False

    
################ Functions ################
def collision(x, y, radius):
    return (
        0 > x - radius or # far left
        x + radius > WIDTH or # far right
        0 > y - radius or # above top
        y + radius > HEIGHT) # below bottom

def menu():
    running = True
    
    play_button = Button(WIDTH//2, HEIGHT//2 - 100, "PLAY")
    settings_button = Button(WIDTH//2, HEIGHT//2, "SETTINGS")
    leaderboard_button = Button(WIDTH//2, HEIGHT//2 + 100, "LEADERBOARD")
    quit_button = Button(WIDTH//2, HEIGHT//2 + 100, "QUIT")

    while running:
        clock.tick(60)
        screen.fill(TEAL)
        pygame.draw.polygon(screen, "black", [(0,0), (0, HEIGHT), (WIDTH, HEIGHT)])

        if play_button.draw(): # has
            return game()
        
        if settings_button.draw():
            pass

        # if leaderboard_button.draw():
        #     return leaderboard()

        if quit_button.draw():
            running = False
            return

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if pygame.key.get_pressed()[pygame.K_0]:
                return
        pygame.display.flip()

def settings():
    pygame.mixer.music.play(loops = 4)

    global volume
    volume = Health(12, "white", TEAL)
    bar = Bar(500, (100, 800, 50, 50))
    volume.health = int(pygame.mixer.music.get_volume() * 12)
    print(volume.current)
    running = True
    while running:
        clock.tick(60)
        screen.fill("BLACK")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if pygame.key.get_pressed()[pygame.K_0]:
                return menu()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    volume.change_health(-1)
                if event.key == pygame.K_RIGHT:
                    volume.change_health(1)
        bar.clicked()
        volume.draw(WIDTH//2, HEIGHT//2, 0)
        pygame.mixer.music.set_volume(volume.percent())
        pygame.display.flip()

def leaderboard():
    running = True
    leaderboard_button = Button(WIDTH//2, 50, "LEADERBOARD")
    top5 = []
    for pos in range (1, 6):
        top5.append(Button(WIDTH//2, 100 * pos + 50, f"Name: {pos}"))
    leaderboard_button.on = leaderboard_button.off
    while running:
        clock.tick(60)
        screen.fill("black")
        pygame.draw.rect(screen, TEAL, (0, 400, WIDTH, 200))
        pygame.draw.rect(screen, TEAL, (WIDTH//2, 200, WIDTH, 400))
        leaderboard_rect = pygame.Rect(0, 0, WIDTH // 2, HEIGHT)
        leaderboard_rect.centerx = WIDTH // 2
        pygame.draw.rect(screen, CYAN, leaderboard_rect)
        leaderboard_button.draw()
        for button in top5:
            button.draw()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if pygame.key.get_pressed()[pygame.K_0]:
                return menu()
        pygame.display.flip()
def game():
    # Game Setup
    # pygame.display.toggle_fullscreen()
    # print(pygame.display.get_window_size())
    running = True
    global player
    global enemies
    player = Player()
    pause = Pause(WIDTH//2, 0)
    enemies = []
    projectiles = []
    pause_button = Button(WIDTH//2, HEIGHT//2, "")
    pause_button.off = "pause_button.png"
    pause_button.on = pause_button.off
    last_shot_time = 0
    COOLDOWN = 150 # shot cooldown in milliseconds

    # Main Game Loop
    while running:
        clock.tick(60)
        screen.fill("black")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return False
            
        if len(enemies) == 0:
            for i in range (10):
                enemies.append(Enemy())

        ####  PROJECTILE INTERACTIONS ####
        for projectile in projectiles:
            projectile.shoot()
            if collision(projectile.x, projectile.y, projectile.radius): # Touching edges?
                projectiles.remove(projectile)
            else:
                for enemy in enemies: # Touching an enemy?
                    if math.sqrt((projectile.x - enemy.x)**2 + (projectile.y - enemy.y)**2) < enemy.radius + projectile.radius:
                        enemy.health.change_health(-2)
                        projectiles.remove(projectile)
                        break # Exit loop
        ##############################

        #### ENEMY METHODS LOOPTHROUGH ####
        for enemy in enemies:
            enemy.move()
            enemy.draw()
            if enemy.health.current <= 0:
                enemies.remove(enemy)
            if math.sqrt((player.x - enemy.x)**2 + (player.y - enemy.y)**2) < enemy.radius + player.radius:
                player.health.change_health(-2)
                if player.health.current <= 0:
                    return menu()
        ##############################

        #### PROJECTILE FIRING ####
        current_time = pygame.time.get_ticks()

        if current_time - last_shot_time > COOLDOWN:
            projectiles.append(Projectile())
            last_shot_time = current_time
        ##############################
        
        if pause.draw():
            if paused():
                pass
            else:
                running = False
                return menu()

        player.draw()
        player.keyBinding()
        pygame.display.flip()


def paused():
    running = True
    resume_button = Button(WIDTH//2, HEIGHT//2, "Resume")
    exit_button = Button(WIDTH//2, HEIGHT//2 + 100, "Exit")

    while running:
        clock.tick(60)
        screen.fill(CYAN)
        pygame.draw.polygon(screen, "black", [(0,0), (0, HEIGHT), (WIDTH, HEIGHT)])

        if resume_button.draw():
            return True
        
        if exit_button.draw():
            return False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        pygame.display.flip()
 
clock = pygame.time.Clock()

menu()

pygame.quit() # closes pygame window once loop ends
print("Program Terminated")