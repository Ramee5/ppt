
import pygame
import random
import sys

WIDTH, HEIGHT = 1000, 650
FPS = 60

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Thumb Clash: Card Arena")
clock = pygame.time.Clock()

def draw_text(surf, text, x, y, size=22, center=False, color=(20,20,20)):
    f = pygame.font.SysFont("arialrounded", size, bold=True)
    t = f.render(text, True, color)
    r = t.get_rect()
    if center:
        r.center = (x, y)
    else:
        r.topleft = (x, y)
    surf.blit(t, r)

def draw_panel(surf, rect, title=None):
    pygame.draw.rect(surf, (245,245,245), rect, border_radius=16)
    pygame.draw.rect(surf, (210,210,210), rect, 3, border_radius=16)
    if title:
        draw_text(surf, title, rect.x + 12, rect.y + 8, 20, False, (60,60,60))

def gradient_bg(surf, top=(90,100,150), bottom=(30,30,60)):
    for i in range(HEIGHT):
        c = (
            int(top[0] + (bottom[0]-top[0]) * i / HEIGHT),
            int(top[1] + (bottom[1]-top[1]) * i / HEIGHT),
            int(top[2] + (bottom[2]-top[2]) * i / HEIGHT),
        )
        pygame.draw.line(surf, c, (0,i), (WIDTH,i))

def draw_ring(surf):
    ring_rect = pygame.Rect(80, 190, WIDTH-160, 190)
    pygame.draw.rect(surf, (70,90,140), ring_rect, border_radius=10)
    for i in range(3):
        y = ring_rect.y + 40 + i*40
        pygame.draw.line(surf, (200,200,255), (ring_rect.x+8,y), (ring_rect.right-8,y), 6)
        pygame.draw.line(surf, (50,70,110), (ring_rect.x+8,y), (ring_rect.right-8,y), 2)

def draw_thumb(surf, x, y, facing="left", mask_color=(230,60,60), eye="round"):
    pygame.draw.ellipse(surf, (250,220,200), (x-40,y-70,80,120))
    pygame.draw.circle(surf, (245,210,185), (x,y), 46)
    if facing == "left":
        poly = [(x-40,y-10),(x-10,y-45),(x+18,y-20),(x-10,y+15)]
    else:
        poly = [(x+40,y-10),(x+10,y-45),(x-18,y-20),(x+10,y+15)]
    pygame.draw.polygon(surf, mask_color, poly)
    if eye == "round":
        pygame.draw.circle(surf, (255,255,255), (x + (-12 if facing=="left" else 12), y-18), 10)
        pygame.draw.circle(surf, (40,40,40), (x + (-12 if facing=="left" else 12), y-18), 5)
    else:
        pygame.draw.rect(surf, (255,255,255), (x + (-22 if facing=="left" else 8), y-24, 18, 12))
        pygame.draw.rect(surf, (40,40,40), (x + (-17 if facing=="left" else 13), y-22, 8, 8))

def draw_healthbar(surf, x, y, hp, maxhp, name):
    w, h = 300, 24
    pygame.draw.rect(surf, (30,30,30), (x-2,y-2,w+4,h+4), border_radius=10)
    pygame.draw.rect(surf, (240,240,240), (x,y,w,h), border_radius=10)
    ratio = max(0, min(1, hp/maxhp))
    pygame.draw.rect(surf, (70,200,120), (x+2,y+2,int((w-4)*ratio), h-4), border_radius=8)
    draw_text(surf, f"{name}  {hp}/{maxhp}", x+8, y+2, 18, False, (30,30,30))

R, P, S = "ROCK", "PAPER", "SCISSORS"
MOVES = [R, P, S]

def rps_result(a, b):
    if a == b: return 0
    if (a,b) in [(R,S),(P,R),(S,P)]: return 1
    return -1

class Card:
    def __init__(self, name, rarity, move=None, effects=None, desc=""):
        self.name = name
        self.rarity = rarity
        self.move = move
        self.effects = effects or {}
        self.desc = desc
        self.rect = pygame.Rect(0,0,150,200)
        self.selected = False
    def render(self, surf):
        colors = {"common":(255,255,255),"uncommon":(210,240,210),"rare":(210,225,250),"legendary":(255,230,170)}
        borders = {"common":(190,190,190),"uncommon":(100,180,120),"rare":(90,120,200),"legendary":(180,140,60)}
        pygame.draw.rect(surf, colors[self.rarity], self.rect, border_radius=16)
        pygame.draw.rect(surf, borders[self.rarity], self.rect, 4, border_radius=16)
        draw_text(surf, self.name, self.rect.centerx, self.rect.y+12, 20, True, (40,40,40))
        if self.move:
            draw_text(surf, self.move[0], self.rect.centerx, self.rect.y+42, 64, True, (60,60,60))
        y = self.rect.y + 110
        eff_txts = []
        for k,v in self.effects.items():
            if k == "crit": eff_txts.append(f"crit {v.title()} +2")
            elif k == "double": eff_txts.append("doble daño")
            elif k == "block": eff_txts.append("bloqueo")
            elif k == "random": eff_txts.append("jugada random")
            elif k == "steal": eff_txts.append("robar 1")
            elif k == "draw": eff_txts.append(f"robar +{v}")
        for t in eff_txts[:4]:
            draw_text(surf, "• "+t, self.rect.x+14, y, 16, False, (50,50,50))
            y += 20
        if self.selected:
            pygame.draw.rect(surf, (255,120,60), self.rect, 6, border_radius=16)

def base_deck():
    deck = []
    def add(card, n=1):
        for _ in range(n):
            deck.append(Card(card.name, card.rarity, card.move, dict(card.effects), card.desc))

    add(Card("Piedra", "common", move=R), 6)
    add(Card("Papel", "common", move=P), 6)
    add(Card("Tijera", "common", move=S), 6)

    add(Card("Doble Daño", "uncommon", effects={"double":1}), 3)
    add(Card("Bloqueo", "uncommon", effects={"block":1}), 3)
    add(Card("Random", "uncommon", effects={"random":1}), 3)

    add(Card("Crítico Piedra", "rare", move=R, effects={"crit":R}), 2)
    add(Card("Crítico Papel", "rare", move=P, effects={"crit":P}), 2)
    add(Card("Crítico Tijera", "rare", move=S, effects={"crit":S}), 2)

    add(Card("Robar", "rare", move=random.choice(MOVES), effects={"steal":1}), 2)
    add(Card("Inspiración", "rare", move=random.choice(MOVES), effects={"draw":1}), 2)

    random.shuffle(deck)
    return deck

class Player:
    def __init__(self, name, is_human=True):
        self.name = name
        self.is_human = is_human
        self.deck = base_deck()
        self.discard = []
        self.hand = []
        self.max_hp = 15
        self.hp = self.max_hp
        self.buff = {}

    def draw(self, n=1):
        for _ in range(n):
            if not self.deck:
                self.deck = self.discard
                self.discard = []
                random.shuffle(self.deck)
            if self.deck:
                self.hand.append(self.deck.pop())

    def start_hand(self):
        self.draw(5)

    def play_ai(self):
        candidates = [c for c in self.hand if c.move is not None]
        if not candidates:
            c = random.choice(self.hand)
        else:
            def score(card):
                s = {"common":1,"uncommon":1.2,"rare":1.5,"legendary":2}.get(card.rarity,1)
                if "crit" in card.effects: s += 0.5
                return s + random.random()*0.3
            c = max(candidates, key=score)
        self.hand.remove(c)
        return c

class Game:
    def __init__(self):
        self.player = Player("Vos", True)
        self.cpu = Player("CPU", False)
        self.player.start_hand()
        self.cpu.start_hand()
        self.message = "¡Elegí una carta!"
        self.round_log = []
        self.selected_card = None
        self.end_button = pygame.Rect(WIDTH-180, HEIGHT-70, 160, 50)

    def reset_selection(self):
        for c in self.player.hand:
            c.selected = False
        self.selected_card = None

    def layout_hand(self):
        gap, w = 20, 150
        total = len(self.player.hand)*w + (len(self.player.hand)-1)*gap
        start_x = (WIDTH - total)//2
        y = HEIGHT - 230
        for i, card in enumerate(self.player.hand):
            card.rect = pygame.Rect(start_x + i*(w+gap), y, w, 200)

    def apply_effects(self, base_move, card, owner):
        move = base_move
        eff = dict(card.effects)
        for k,v in owner.buff.items():
            if k not in eff:
                eff[k] = v
        owner.buff = {}
        if "random" in eff:
            move = random.choice(MOVES)
        return move, eff

    def resolve_turn(self, p_card, c_card):
        p_move, p_eff = self.apply_effects(p_card.move, p_card, self.player)
        c_move, c_eff = self.apply_effects(c_card.move, c_card, self.cpu)
        if p_move is None: p_move = random.choice(MOVES)
        if c_move is None: c_move = random.choice(MOVES)

        def result(a,b):
            if a==b: return 0
            if (a,b) in [(R,S),(P,R),(S,P)]: return 1
            return -1

        res = result(p_move, c_move)
        base = 1
        p_dmg = 0
        c_dmg = 0
        if res == 1:
            p_dmg = base
            if p_eff.get("double"): p_dmg *= 2
            if p_eff.get("crit") == p_move: p_dmg += 2
            if c_eff.get("block"): p_dmg = 0
        elif res == -1:
            c_dmg = base
            if c_eff.get("double"): c_dmg *= 2
            if c_eff.get("crit") == c_move: c_dmg += 2
            if p_eff.get("block"): c_dmg = 0

        self.cpu.hp -= p_dmg
        self.player.hp -= c_dmg

        if p_eff.get("draw"):
            self.player.draw(p_eff["draw"])
        if p_eff.get("steal") and self.cpu.hand:
            stolen = random.choice(self.cpu.hand)
            self.cpu.hand.remove(stolen)
            self.player.hand.append(stolen)

        if c_eff.get("draw"):
            self.cpu.draw(c_eff["draw"])
        if c_eff.get("steal") and self.player.hand:
            stolen = random.choice(self.player.hand)
            self.player.hand.remove(stolen)
            self.cpu.hand.append(stolen)

        self.player.discard.append(p_card)
        self.cpu.discard.append(c_card)
        self.player.draw(max(0, 5 - len(self.player.hand)))
        self.cpu.draw(max(0, 5 - len(self.cpu.hand)))

        outcome = {1:"¡Ganaste el intercambio!",0:"Empate.",-1:"Perdiste el intercambio."}[res]
        msg = f"Vos: {p_move}  |  CPU: {c_move}  →  {outcome}  (Daño: +{p_dmg}/+{c_dmg})"
        self.round_log.append(msg)
        self.message = msg

    def draw_all(self):
        gradient_bg(screen)
        draw_ring(screen)
        draw_thumb(screen, WIDTH//2-160, 360, "right", (230,80,70), "round")
        draw_thumb(screen, WIDTH//2+160, 360, "left", (70,120,230), "square")

        draw_healthbar(screen, 60, 40, self.player.hp, self.player.max_hp, self.player.name)
        draw_healthbar(screen, WIDTH-360, 40, self.cpu.hp, self.cpu.max_hp, self.cpu.name)

        draw_panel(screen, pygame.Rect(60, 90, WIDTH-120, 80))
        draw_text(screen, self.message, WIDTH//2, 130, 22, True, (50,50,50))

        log_rect = pygame.Rect(20, 90, 360, 370)
        draw_panel(screen, log_rect, "Registro")
        y = log_rect.y + 36
        for line in self.round_log[-8:]:
            draw_text(screen, line, log_rect.x+14, y, 16, False, (30,30,30))
            y += 22

        self.layout_hand()
        hand_rect = pygame.Rect(0, HEIGHT-250, WIDTH, 250)
        pygame.draw.rect(screen, (245,245,245), hand_rect)
        pygame.draw.line(screen, (200,200,200), (0, HEIGHT-250), (WIDTH, HEIGHT-250), 3)
        for c in self.player.hand:
            c.render(screen)

        pygame.draw.rect(screen, (255,130,70), self.end_button, border_radius=12)
        pygame.draw.rect(screen, (180,70,30), self.end_button, 4, border_radius=12)
        draw_text(screen, "Jugar carta", self.end_button.centerx, self.end_button.centery, 22, True, (255,255,255))

    def click(self, pos):
        for c in self.player.hand:
            if c.rect.collidepoint(pos):
                self.reset_selection()
                c.selected = True
                self.selected_card = c
                self.message = f"Elegida: {c.name}"
                return
        if self.end_button.collidepoint(pos):
            if not self.selected_card:
                self.message = "Primero elegí una carta."
                return
            p_card = self.selected_card
            self.player.hand.remove(p_card)
            c_card = self.cpu.play_ai()
            self.resolve_turn(p_card, c_card)
            self.reset_selection()

    def is_over(self):
        return self.player.hp <= 0 or self.cpu.hp <= 0

    def winner_text(self):
        if self.player.hp <= 0 and self.cpu.hp <= 0: return "Empate"
        if self.cpu.hp <= 0: return "¡Ganaste la pelea!"
        return "Perdiste la pelea"

def main():
    game = Game()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                game.click(event.pos)

        screen.fill((20,20,30))
        game.draw_all()

        if game.is_over():
            overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            overlay.fill((0,0,0,160))
            screen.blit(overlay, (0,0))
            draw_text(screen, game.winner_text(), 500, 320, 42, True, (255,255,255))
            draw_text(screen, "ESC: salir  |  R: reiniciar", 500, 360, 22, True, (240,240,240))
            pygame.display.flip()
            waiting = True
            while waiting:
                for e in pygame.event.get():
                    if e.type == pygame.QUIT:
                        pygame.quit(); sys.exit(0)
                    if e.type == pygame.KEYDOWN:
                        if e.key == pygame.K_ESCAPE:
                            pygame.quit(); sys.exit(0)
                        if e.key == pygame.K_r:
                            main(); return

        pygame.display.flip()
        pygame.time.Clock().tick(FPS)
    pygame.quit()

if __name__ == "__main__":
    main()
