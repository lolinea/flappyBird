import sqlite3

class Settings:

	#GAME SETTINGS
	title = "Flappy Bird"
	conn = sqlite3.connect("players.db")
	CUR = conn.cursor()

	#SCREEN SETTINGS
	base = 40
	ratio = (16, 9)
	screen_width = base*ratio[1]
	screen_height = base*ratio[0]
	bg_screen = "images/bg.png"

	#PLATFORM SETTINGS
	platform_img = "images/land.png"
	platform_speed = 5

	#PIPE SETTINGS
	pipe_width = screen_width//6
	pipe_height = screen_width//2
	pipe_color = (60, 60, 60)
	pipe_speed = 5

	#BIRD SETTINGS
	bird_img = "images/bird.png"
	bird_fly_speed = 6
	bird_fall_speed = 6
	bird_life = 3

	#SCOREBOARD
	font = "fonts/AGOXES_GAME.otf"
	font_size = 25
	font_color = (242, 255, 0)

	#BUTTON SETTINGS
	button_width = 200
	button_height = 50
	button_color = (122, 255, 0)
	button_font = "fonts/AGOXES_GAME.otf"
	button_font_size = 25
	button_font_color = (255, 255, 255)

	#LABEL SETTINGS
	label_font = "fonts/AGOXES_GAME.otf"
	label_font_size = 25
	label_font_color = (255, 255, 255)

	#ENTRY SETTINGS
	entry_height = 50
	entry_color_active = (122, 255, 0)
	entry_color_inactive = (255, 255, 255)
	entry_font = "fonts/28_Days_Later.ttf"
	entry_font_size = 25
	entry_font_color = (255, 255, 255)	
