import pygame
import time
import random
import sys

snake_speed = 12

window_x = 720
window_y = 480

black = pygame.Color("#282828")
white = pygame.Color("#ebdbb2")
red = pygame.Color("#fb4934")
green = pygame.Color("#b8bb26")
dark_green = pygame.Color("#81831b")
blue = pygame.Color("#458588")

pygame.init()
pygame.display.set_caption('LSC Snake')
game_window = pygame.display.set_mode((window_x, window_y))

# FPS (frames per second) controller
clock = pygame.time.Clock()

#ez adja meg hogy hova kerul majd az uj fej elem
snake_position = [100, 50]

snake_body = [[100, 50],
			  [90, 50],
			  [80, 50],
			  [70, 50]
			  ]

fruit_position = [random.randrange(1, (window_x // 10)) * 10,
				  random.randrange(1, (window_y // 10)) * 10]

direction = 'RIGHT'
change_to = direction

score = 0

def game_over():
	global snake_position
	global snake_body
	global fruit_position
	global direction
	global change_to
	global score
	my_font_big = pygame.font.SysFont('arial', 40)
	my_font_small = pygame.font.SysFont('arial', 20)
	for i in range(3, 0, -1):
		game_window.fill(black)
		# az antialias: True azert kell mert kulonben nem simitja ki a betuk szelet
		game_over_surface = my_font_big.render(
			f"A játéknak vége. Pontjaid: {score}", True, red)
		game_over_rect = game_over_surface.get_rect()
		# a felso kozep pont pozicioja
		game_over_rect.midtop = (window_x / 2, window_y / 4)
		game_window.blit(game_over_surface, game_over_rect)

		restart_surface = my_font_small.render(f"A játék újra indul: {i}...", True, white)
		restart_rect = restart_surface.get_rect()
		restart_rect.midbottom = (window_x / 2, window_y / 8 * 7)
		game_window.blit(restart_surface, restart_rect)
		pygame.display.update()
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				pygame.quit()
				sys.exit()
		time.sleep(1)

	snake_position = [100, 50]
	snake_body = [[100, 50],
				  [90, 50],
				  [80, 50],
				  [70, 50]
				  ]
	fruit_position = [random.randrange(1, (window_x // 10)) * 10,
					  random.randrange(1, (window_y // 10)) * 10]
	direction = 'RIGHT'
	change_to = direction
	score = 0

while True:
	for event in pygame.event.get():
		if event.type == pygame.KEYDOWN:
			if event.key == pygame.K_UP:
				change_to = 'UP'
			if event.key == pygame.K_DOWN:
				change_to = 'DOWN'
			if event.key == pygame.K_LEFT:
				change_to = 'LEFT'
			if event.key == pygame.K_RIGHT:
				change_to = 'RIGHT'
		#kulon figyelni kell erre, mert nem csinal alapvetoen semmit
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()

	if change_to == 'UP' and direction != 'DOWN':
		direction = 'UP'
	if change_to == 'DOWN' and direction != 'UP':
		direction = 'DOWN'
	if change_to == 'LEFT' and direction != 'RIGHT':
		direction = 'LEFT'
	if change_to == 'RIGHT' and direction != 'LEFT':
		direction = 'RIGHT'

	if direction == 'UP':
		snake_position[1] -= 10
	if direction == 'DOWN':
		snake_position[1] += 10
	if direction == 'LEFT':
		snake_position[0] -= 10
	if direction == 'RIGHT':
		snake_position[0] += 10

	snake_body.insert(0, list(snake_position))
	if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
		score += 1
		fruit_position = [random.randrange(1, (window_x // 10)) * 10,
						  random.randrange(1, (window_y // 10)) * 10]
	else:
		snake_body.pop()

	game_window.fill(black)

	if snake_position[0] < 0 or snake_position[0] > window_x - 10:
		game_over()
	if snake_position[1] < 0 or snake_position[1] > window_y - 10:
		game_over()
	for block in snake_body[1:]:
		if snake_position[0] == block[0] and snake_position[1] == block[1]:
			game_over()

	for i in range(len(snake_body)):
		color = dark_green if i == 0 else green
		pygame.draw.rect(game_window, color, pygame.Rect(snake_body[i][0], snake_body[i][1], 10, 10))
	pygame.draw.rect(game_window, red, pygame.Rect(fruit_position[0], fruit_position[1], 10, 10))

	score_font = pygame.font.SysFont('arial', 20)
	score_surface = score_font.render(f"Pont: {score}", True, white)
	game_window.blit(score_surface, [0, 0])

	pygame.display.update()
	#ezzel lehet limitalni az FPS-t es igy meg lehet adni hogy hany ms telt el 2 frame kozott
	clock.tick(snake_speed)