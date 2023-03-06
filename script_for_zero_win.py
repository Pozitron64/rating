from model.Character import Character

def main():
	users = Character().select(Character.vk_id, Character.number_win)
	for user in users:
		user.number_win = 0
		user.save()

main()