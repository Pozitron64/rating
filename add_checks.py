from model.Character import Character
from model.Checks import Checks

def main():
	users = Character().select()
	for user in users:
		Checks().create(
			vk_id=user.vk_id,
			count_evolve_stone =0
		)

main()