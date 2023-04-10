from model.Character import Character
from model.Appearance_model import Appearance_model
from objects.User import User
from random import choice
from foto import config_foto

def main():
	users = Character().select(Character.vk_id, Character.lvl)
	for user in users:
		if user.lvl > 2:
			her = User(user.vk_id)
			her.appearance.medal = "первопроходец"
			her.appearance.save()

main()