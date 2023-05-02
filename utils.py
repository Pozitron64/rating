from vk_api.keyboard import VkKeyboard
from random import choice
from PIL import Image
import interface


def send_some_msg(vk_session, user_id, inter, chat_id=None):
	if (chat_id == None):
		post = {"user_id": user_id, "random_id": 0}
	else:
		post = {"chat_id": chat_id, "random_id": 0}

	post["message"] = inter.get('msg')

	if inter.get('key') == "cls_keyboard":
		post["keyboard"] = VkKeyboard.get_empty_keyboard()
	elif inter.get('key'):
		post["keyboard"] = inter.get('key').get_keyboard()

	if (inter.get('photo') is not None):
		post["attachment"] = inter.get('photo')
	post["disable_mentions"] = 1

	return vk_session.method("messages.send", post)


def edit_some_msg(vk_session, id, some_text, message_id, is_chat, keyboard=None):
	if (is_chat):
		post = {"peer_id": id + 2000000000}
	else:
		post = {"peer_id": id}

	if some_text:
		post["message"] = some_text
	else:
		post["message"] = ""

	if keyboard:
		post["keyboard"] = keyboard

	post["conversation_message_id"] = message_id

	return vk_session.method("messages.edit", post)


def doing_foto(user):
	fon = Image.open(f"foto/Фон/1.png")
	s = f"foto/Тело/{user.appearance.body}.png"
	body = Image.open(s)
	ears = Image.open(f"foto/Уши/{user.appearance.ears}.png")
	mouth = Image.open(f"foto/Рот/{user.appearance.mouth}.png")
	musket = Image.open(f"foto/Усы/{user.appearance.musket}.png")
	tale = Image.open(f"foto/Хвост/{user.appearance.tale}.png")
	eyes = Image.open(f"foto/Глаза/{user.appearance.eyes}.png")
	if user.user.premium in ('admin', "prime"):
		crown = Image.open(f"foto/Головной_убор/Корона.png")
		clothes_1 = Image.open(f"foto/Одежда/Красный_плащ/Красный_плащ_1.png")
		clothes_2 = Image.open(f"foto/Одежда/Красный_плащ/Красный_плащ_2.png")
	# if user.appearance.medal != "None":
	# 	medal = Image.open(f"foto/Медали/{user.appearance.medal}.png")

	res = fon.copy()
	# if user.appearance.medal != "None":
	# 	res.paste(medal, mask=medal)
	# res.paste(weapons, mask=weapons)
	res.paste(tale, mask=tale)
	res.paste(body, mask=body)
	res.paste(ears, mask=ears)
	res.paste(mouth, mask=mouth)
	res.paste(musket, mask=musket)
	res.paste(eyes, mask=eyes)
	if user.user.premium in ('admin', "prime"):
		res.paste(crown, mask=crown)
		res.paste(clothes_1, mask=clothes_1)
		res.paste(clothes_2, mask=clothes_2)
	res.save("res.jpg")
	res.close()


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
	out = [card, int(value)]
	return out


def is_int(s):
	try:
		int(s)
		return True
	except ValueError:
		return False


def indecators_view(first_get, second_get):
	first = first_get
	second = second_get
	if first_get < 0:
		first = 0
	if second_get < 0:
		second = 0
	n = (first * 100 // second) // 10
	s = ""
	if first != 0 and n == 0:
		n += 1
	for i in range(n):
		s += f"■"
	for i in range(10 - n):
		s += f"□"
	s += '\n'
	return s


def msg_len_check(msg, len):
	if msg != len:
		raise Exception('неверная длина сообщения')


def exceptions(vk_session, user, chat_id, exception, dungeon =0):
	if ('мало здоровья') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("У тебя мало здоровья, чтобы начать бой нужно иметь больше половины"), chat_id)
	if ('мало здоровья данж') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("У тебя мало здоровья, нельзя отправиться в подземелье с 0 хп"), chat_id)
	if ('крыса дерется') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.fight_wrong(user, chat_id), chat_id)
	if ('крыса меняет имя') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.name_setup_wrong(user, chat_id), chat_id)
	if ('крыса работает') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_working_now(user, chat_id), chat_id)
	if ('игра уже идет') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_game_already_started(user, chat_id), chat_id)
	if ('игра еще не начата') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_game_not_started(user, chat_id), chat_id)
	if ('попытка вернуть крысу с работы, когда она не на работе') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_work_not_started(user, chat_id), chat_id)
	if ('отправка уже работающей крысы на работу') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_work_already_started(user, chat_id), chat_id)
	if ('попытка вернуться с работы раньше времнени') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_work_not_end(user, chat_id), chat_id)
	if ('нет камня эволюции') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_no_evolve_stone(user, chat_id), chat_id)
	if ('нет аптечки') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_no_kit(user, chat_id), chat_id)
	if ('нет энергетика') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_no_energetics(user, chat_id), chat_id)
	if ('у крысы недостаточно денег') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_no_many(user, chat_id), chat_id)
	if ('у крысы недостаточно энергии') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_no_energy(user, chat_id), chat_id)
	if ('имя с пробелами') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_name_with_spase(user, chat_id), chat_id)
	if ('слишком длинное имя') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_long_name(user, chat_id), chat_id)
	if ('крыса еще не зарегистрирована') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_not_register(user, chat_id), chat_id)
	if ('крыса уже заригестрирована') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_already_register(user, chat_id), chat_id)
	if ('такая крыса уже есть') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_name_already_exists(user, chat_id), chat_id)
	if ('неверная ставка') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_bet(user, chat_id), chat_id)
	if ('крысы с таким именем нет') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.fight_start_friend_wrong(user, chat_id), chat_id)
	if ('крыса уже сражается') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.fight_wrong_start(user, chat_id), chat_id)
	if ('пока никто не принял вызов') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Пока никто не принял вызов"), chat_id)
	if ('крыса в подземелье') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.wrong_msg("Ты находишься в канализации и не можешь использовать эту функцию прямо сейчас"))
	if ('Крыса не в подземелье') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Ты не в канализации"), chat_id)
	if ('Нет хп для продолжения') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.no_hp_to_continue_wrong(user,dungeon,chat_id), chat_id)
	if ('Комната уже исследована') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Ты уже исследовал эту комнату"), chat_id)
	if ('Нет лестницы') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Изменить уровень канализации можно только в предназначенной для этого комнате"), chat_id)
	if ('Вы не можете подняться выше') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Ты уже на самом верхнем уровне"), chat_id)
	if ('нет аптечки данж') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("В сумке больше нет аптечек"), chat_id)
	if ('нет энергетика данж') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("В сумке больше нет энергетиков"), chat_id)
	if ('у крысы недостаточно денег данж') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("В сумке больше нет хавчика"), chat_id)
	if ('товара нет в наличии') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Вы уже преобрели этот товар"), chat_id)
	if ('слишком много аптечек') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Вы можете взять с собой только 5 аптечек"), chat_id)
	if ('слишком много энергетиков') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Вы можете взять с собой только 5 энергетиков"), chat_id)
	if ('ты еще не бывал на уровнях ниже') in exception.args:
		send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Ты еще не бывал на уровнях ниже"), chat_id)

