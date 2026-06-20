import sys

import pygame

class AlienInvasion:

	def __init__(self):
		"""Initialise the game and create game resources"""
		pygame.init()

		self.screen = pygame.display.set_mode((1200,800))
		pygame.display.set_caption("Alien Invasion")

		self.bg_color = (255, 220, 250)

	def run_game(self):
		"""start the main loop for the game"""
		while True:
			#watch for keyboard amd mouse events
			for event in pygame.event.get():
				if event.type == pygame.QUIT:
					sys.exit()

			self.screen.fill(self.bg_color)

			# make the most recently drawn screen visible
			pygame.display.flip()


if __name__ == '__main__':
	ai = AlienInvasion()
	ai.run_game()
