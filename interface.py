import math
import keyboard
import config

def rat(user,chat_id):
	msg = interface_name(user) + interface_lvl(user) + interface_points(user) + interface_clan_user(user) + interface_premium(user) + interface_money(user) + interface_damage(user) + interface_health(user) + interface_energy(user)
	key = keyboard.user_rat_modify_menu(user) if (chat_id == None) else keyboard.chat_rat_modify_menu(user)
	photo= f'photo-{config.group_id}_{user.photo_id}_eea58abbd82cc85434'

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out


def hole(user,chat_id):
	msg = 'Вы у себя дома, чем займетесь?\n'
	key = keyboard.chat_my_rat_menu() if (chat_id == None) else keyboard.chat_my_rat_menu()
	photo= f'photo-{config.group_id}_{457239028}_eea58abbd82cc85434'

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out


def street(user,chat_id):
	msg = 'Куда пойдем?\n'
	key = keyboard.user_main_menu if (chat_id == None) else keyboard.chat_main_menu()
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out


def food_search(user,chat_id):
	msg = 'Ну, граждане алкоголики, хулиганы, тунеядцы… Кто хочет сегодня поработать? А?!?\n'
	key = keyboard.user_taverna_menu() if (chat_id == None) else keyboard.chat_taverna_menu()
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out




def blackjack(bj):

	dealer_sum =bj.bj.dealer_sum
	dealer_check_A =bj.bj.dealer_check_A if bj.bj.dealer_sum +bj.bj.dealer_check_A else 0

	player_sum =bj.bj.player_sum
	player_check_A =bj.bj.player_check_A if bj.bj.player_sum +bj.bj.player_check_A else 0
	
	st = f"Карты дилера ({dealer_sum+dealer_check_A}): \n"
	st += f"{bj.bj.dealer_card} \n \n "
	st += f"Ваши карты ({player_sum+player_check_A}): \n"
	st += f"{bj.bj.player_card} \n \n"
	
	msg = st
	return msg
	

def blackjack_show(user,chat_id,bj):

	msg = blackjack(bj)
	key = keyboard.black_jack_play() if (chat_id == None) else None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out
	

def name_setup_wrong(user,chat_id):
	msg = 'Для начала заверши смену имени 😕\n'
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out	


def fight_wrong(user,chat_id):
	msg = 'Ты находишься в драке, сосредоточься на битве💪🏻\n'
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out	


def wrong_game_not_started(user,chat_id):
	msg = 'Игра еще не начата\n'
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out


def wrong_game_already_started(user,chat_id):
	msg = 'игра уже идет\n'
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out


def winbj(user,chat_id,bj):
	msg = blackjack(user,chat_id,bj) + f'Блэк Джек &#128526;\n' 
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out	


def win_blackjack(user,chat_id,bj):
	msg = blackjack(bj) + win(user) 
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out	


def loss_blackjeck(user,chat_id,bj):
	msg = blackjack(bj) + loss(user) 
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out	

def draw_blackjack(user,chat_id,bj):
	msg = blackjack(bj) + draw(user) 
	key = None
	photo= None

	out ={
		'msg' : msg,
		'key' : key,
		'photo': photo,
	}
	return out	


def win(user,chat_id=None):
	msg = f'Ты победил! +{user.bet}&#128524; \n ' + interface_money(user)
	return msg


def draw(user,chat_id=None):
	msg = f'Ничья &#128533; \n + {interface_money(user)}'
	return msg


def loss(user,chat_id=None):
	msg = f'Ты проиграл! &#128577;\n + {interface_money(user)}'
	return msg

def interface_name(user):
	return f"🐀 Имя крысы: {user.name}\n"


def interface_lvl(user):
	return f"⭐ Уровень: {user.lvl} ({user.xp}/120) \n" #!!!!!!!


def interface_points(user):
	return f"👌 Очков улучшений: {user.points}\n"


def interface_clan_user(user):
	return f"🕋 Клан: скоро будет 👍\n"


def interface_premium(user):
	return f"{'&#9989; Премиум аккаунт ' if user.premium == 'admin' else '&#10060; Обычный работяга'}\n"


def interface_money(user):
	return f"🧀 Хавчик: {user.user.money}\n"


def interface_damage(user):
	return f"🔪 Урон: {math.ceil(user.damage * (user.evolve_damage * 0.1 + 1))}\n"


def interface_health(user):
	return f"❤ Здоровье: {user.health_max}\n"


def interface_energy(user):
	return f"⚡ Энергия: {user.energy_max}\n"


