from model.Character import Character

def main():
	users = Character().select(Character.vk_id, Character.status)
	for user in users:
		if user.status == "work":
			user.status = "wait"
			user.save()

main()