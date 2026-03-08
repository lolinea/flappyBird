import pygame

class Screen:

	def __init__(self, FlappyBird):
		self.settings = FlappyBird.my_settings
		self.my_statistics = FlappyBird.my_statistics
		self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
		self.screen_rect = self.screen.get_rect()

		self.bg_color = (112, 90, 30)
		self.bg_screen = pygame.image.load(self.settings.bg_screen)
		self.bg_screen = pygame.transform.scale(self.bg_screen, (self.settings.screen_width, self.settings.screen_height))

	def show(self):
		if self.my_statistics.pre_game:
			self.screen.fill(self.bg_color)
		else:
			self.screen.blit(self.bg_screen, (0, 0))
