import random
import math
WIDTH, HEIGHT = 900, 600 # screen width and height respectively

################ COLOURS ################
TEAL = (62, 131, 161)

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

        self.health.draw(self.x, self.y, self.radius)

        pygame.draw.line(screen,"white",(self.x, self.y),
                         (self.x + self.radius * math.cos(self.direction),
                          self.y + self.radius * math.sin(self.direction)), 3)

        # pygame.draw.circle(screen,"orange",
        #                  (self.x + 1.5 * self.radius * math.cos(self.direction),
        #                   self.y + 1.5 * self.radius * math.sin(self.direction)), 5)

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
        self.text = text
        self.off = pygame.image.load("off.png").convert_alpha()
        self.on = pygame.image.load("on.png").convert_alpha()
        self.state = self.off
        self.rect = self.state.get_rect(center = (self.x, self.y))

    def draw(self):
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            self.state = self.on
        else:
            self.state = self.off
        screen.blit(self.state, self.rect)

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

player = Player()