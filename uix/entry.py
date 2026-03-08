import pygame

from uix.button import Button

class Entry(Button):

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)

		self.text = ""
		self.active = False

		self.font_file = self.my_settings.entry_font
		self.color = self.my_settings.entry_color_inactive

	def update(self):
		self.text_to_image(self.text)