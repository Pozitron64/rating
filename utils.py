from model.Character import Character
from random import choice
def get_character_by_id(user_id):
	try:
		return Character().get(vk_id=user_id)
	except:
		Character(
			vk_id=user_id,
			name = "Крыса"
			).save()			


def card_generation() -> list:
	cards = ["2", "3", "4", "5", "6", "7", "8", "9", "T", "J", "Q", "K", "A"]
	suits = ['&#9824;', '&#9827;', '&#9829;', '&#9830;']
	card = "["
	card += choice(cards)
	if card[1:] in ("2", "3", "4", "5", "6", "7", "8", "9"):
		value = int(card[1:])
	elif card[1:] in ("T", "J", "Q", "K"):
		value = 10
	elif card[1:] == "A":
		value = 1
	card += choice(suits)
	card += "] "
	out = [card, value]
	return out


