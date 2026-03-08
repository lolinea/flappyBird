from configs.settings import Settings
from models.player import Player

def main():
	settings = Settings()
	settings.CUR.execute("""DELETE FROM players""")

if __name__ == '__main__':
	main()