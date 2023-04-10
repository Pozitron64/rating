from model.Character import Character
from model.Appearance_model import Appearance_model
from random import choice
from foto import config_foto

def main():
	users = Character().select()
	for user in users:
		Appearance_model().create(
			vk_id=user.vk_id,
			fone=f"1",
			body=f"{choice(config_foto.list_body)}",
			ears=f"{choice(config_foto.list_ears)}",
			mouth=f"{choice(config_foto.list_mouth)}",
			legs=f"{choice(config_foto.list_legs)}",
			weapons=f"{choice(config_foto.list_weapons)}",
			musket=f"{choice(config_foto.list_musket)}",
			tale=f"{choice(config_foto.list_tale)}",
			eyes=f"{choice(config_foto.list_eyes)}",
			medal=f"None"
		)

main()