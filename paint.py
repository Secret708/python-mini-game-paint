import pygame

pygame.init()

screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption('Paint')

player_speed = 30
color_counter = 0

torch_position = []
colors = [(0, 0, 255), (0, 255, 0), (255, 0, 0), (128, 128, 128), (255, 255, 255), (0, 0, 0), (255, 255, 0), (255, 128, 64), (0, 255, 255), (128, 64, 0)]

player_x = 390
player_y = 390

class Player():
    def __init__(self):
        pass
    
    def draw_player(self, player_color):
        pygame.draw.rect(screen, player_color, (player_x, player_y, 30, 30))

class DrawText():
    def __init__(self):
        self.font = pygame.font.SysFont(None, 30) 
        self.text_torch_position = (10, 50)   
    
    def draw_block(self, screen, torches):
        for block in torches:
            tx = block['position_x']
            ty = block['position_y']
            pygame.draw.rect(screen, block['color'], (tx, ty, 30, 30))
    
    def draw_color_block(self):
        global color_counter
        if color_counter == 0:
            text = 'BLUE'
        elif color_counter == 1:
            text = 'GREEN'
        elif color_counter == 2:
            text = 'RED'
        elif color_counter == 3:
            text = 'GRAY'
        elif color_counter == 4:
            text = 'WHITE'   
        elif color_counter == 5:
            text = 'BLACK'
        elif color_counter == 6:
            text = 'YELLOW'
        elif color_counter == 6:
            text = 'ORANGE'
        elif color_counter == 7:
            text = 'AQUA'
        elif color_counter == 8:
            text = 'BROWN'
        else:
            text = 'BLUE'
            color_counter = 0
            
        draw_text_color = self.font.render(f'Цвет: {text}', True, (0, 0, 0))
        screen.blit(draw_text_color, self.text_torch_position)

class Music():
    def __init__(self):
        self.music_path = 'assets/music/cave_sound.mp3'
        self.volume = 0.8
        
    def music(self):
        pass
        
    def run_game(self):
        global color_counter, colors, player_x, player_y
        cube = Player()
        cube.__init__()
        running  = True
        while running:
            screen.fill((255,255,255))
            text.draw_color_block()
            cube.draw_player(colors[color_counter])
            text.draw_block(screen=screen, torches=torch_position)
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                keys = pygame.key.get_pressed()
                if keys[pygame.K_w] and keys[pygame.K_t]:
                    if player_y < 40:
                        pass
                    else:
                        player_y -= player_speed
                        torch_position.append({'position_x': player_x, 'position_y': player_y, 'color': colors[color_counter]})
                elif keys[pygame.K_s] and keys[pygame.K_t]:
                    if  player_y > 740:
                        pass
                    else:
                        player_y += player_speed
                        torch_position.append({'position_x': player_x, 'position_y': player_y, 'color': colors[color_counter]})
                elif keys[pygame.K_a] and keys[pygame.K_t]:
                    if player_x < 40:
                        pass
                    else:
                        player_x -= player_speed
                        torch_position.append({'position_x': player_x, 'position_y': player_y, 'color': colors[color_counter]})
                elif keys[pygame.K_d] and keys[pygame.K_t]:
                    if player_x > 740:
                        pass
                    else:
                        player_x += player_speed
                        torch_position.append({'position_x': player_x, 'position_y': player_y, 'color': colors[color_counter]})
                elif keys[pygame.K_w]:
                    if player_y < 40:
                        pass
                    else:
                        player_y -= player_speed
                elif keys[pygame.K_s]:
                    if player_y > 740:
                        pass
                    else:
                        player_y += player_speed
                elif keys[pygame.K_a]:
                    if  player_x < 40:
                        pass
                    else:
                        player_x -= player_speed
                elif keys[pygame.K_d]:
                    if player_x > 740:
                        pass
                    else:
                        player_x += player_speed
                        
                elif keys[pygame.K_t]:
                    torch_position.append({'position_x': player_x, 'position_y': player_y, 'color': colors[color_counter]})
                        
                elif keys[pygame.K_q]:
                    running = False
                        
                elif keys[pygame.K_g]:
                    color_counter += 1
                    
if __name__ == '__main__':
    text = DrawText()
    game = Music()
    game.music()
    game.run_game()