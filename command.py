import random
from random import randint
from handler import all, increace, bd_function, mini_game, shop, black_jeck
import keyboard
import config
from datetime import datetime
import sqlite3
import math
import re


def start(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'начать':
		if all.is_registration(user_id):
			return all.send_some_msg(vk_session, user_id, f"У вас уже есть крысюк", None, chat_id)
		else:
			all.registration(user_id)
			return all.send_some_msg(vk_session, user_id,
									 f"Введите имя персонажа, состоящее из букв русского и английского алфавита, цифр и нижнего подчеркивания длинной от 3 до 19 символов",
									 None, chat_id)


# else:
#     all.send_some_msg(vk_session, user_id, f"Если хотите завести своего крысюка введите \"Начать\"", keyboard.user_start() if (chat_id == None) else keyboard.chat_start(), chat_id)


def back(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'назад':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				return all.send_some_msg(vk_session, user_id, "Вы у себя дома", keyboard.user_my_rat_menu() if (
						chat_id == None) else keyboard.chat_my_rat_menu(), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


# def lvl_up(vk_session, user_id, event_message, chat_id=None):
#     if all.is_registration(user_id):
#         if event_message.lower() == 'получить уровень':
#             lvl = bd_function.select("lvl","vk_id",user_id,"Character")[0]+1
#             if increace.lvl_up(user_id, config.points_per_lvl,lvl*100):
#                 increace.points(user_id,config.points_per_lvl)
#                 all.send_some_msg(vk_session, user_id, f"Получен уровень!", None, chat_id)
#             else :
#                 all.send_some_msg(vk_session, user_id, f"Нужно большо золота", None, chat_id)
#     else:
#         all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None, chat_id)


def increase_hp(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() in ('увеличить хп', "+3 хп"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if increace.health_max(user_id, config.hp_per_point):
					all.send_some_msg(vk_session, user_id, f"Хп повышено", None, chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас нет очков улучшения", None, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def increace_damage(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() in ('увеличить атаку', "+1 атака"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if increace.damage(user_id, config.damage_per_point):
					all.send_some_msg(vk_session, user_id, f"Урон повышен", None, chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас нет очков улучшения", None, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def increace_energy(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() in ('увеличить энергию', "+2 энергии"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if increace.energy_max(user_id, config.energy_per_point):
					all.send_some_msg(vk_session, user_id, f"Энергия повышена", None, chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас нет очков улучшения", None, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def increace_points(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'дай поинты':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if all.admin_check(user_id):
					increace.points(user_id, 3)
					all.send_some_msg(vk_session, user_id, "Читак вонючй!",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def increace_money(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'дай деняг':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if all.admin_check(user_id):
					increace.money(user_id, 1000)
					all.send_some_msg(vk_session, user_id, "Читак вонючй!",
									  keyboard.user_main_menu() if (chat_id == None) else None, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def name_change(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'сменить имя':
		if all.is_registration(user_id):
			status = all.status_check(user_id)
			if all.status_check(user_id) in ("wait"):
				all.name_change(user_id, event_message)
				all.send_some_msg(vk_session, user_id, f"Введите имя персонажа", "cls_keyboard", chat_id)
				all.status_setup(user_id, "name_setup")
			else:
				all.send_some_msg(vk_session, user_id, f"Ты не можешь менять имя во время работы или боя",
								  None,
								  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def my_hole(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'моя нора':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id, "Вы у себя дома, чем займетесь?",
								  keyboard.user_my_rat_menu() if (chat_id == None) else keyboard.chat_my_rat_menu(),
								  chat_id, f'photo-{config.group_id}_{457239028}_eea58abbd82cc85434')
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def clan_menu(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'кланы':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id, "Сообщение про кланы",
													keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu(),
													chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
												chat_id)


def clan_info(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'мой клан':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if not all.in_clan_check(user_id):
					clan = bd_function.select("*","id",bd_function.select("id_clan","vk_id",user_id,"Character")[0],"Clan")
					players =all.player_in_clan(user_id)
					player_list=""
					for i in players:
						player_list+=f"&#128001;{str(i)[2:-3]}\n"
					all.send_some_msg(vk_session, user_id, f"&#128331;Клан: {clan[1]}: \n \
						{player_list} ",
													keyboard.user_clan_menu() if (chat_id == None) else None,
													chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"Вы не состоите не в одном из кланов.", None,
														chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
												chat_id)


def clan_create(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'создать клан':
		cost = 1000
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if all.in_clan_check(user_id):
					if bd_function.select("money", "vk_id", user_id, "Character")[0] >= cost:
						all.clan_registration(user_id, 'Clan')
						all.send_some_msg(vk_session,user_id, f"Введите название клана","cls_keyboard")
						all.status_setup(user_id, "clan_name_setup")
					else:
						all.send_some_msg(vk_session,user_id, f"Создание клана обойдеться вам в {cost}&#129472;",None,chat_id)
				else:
					all.send_some_msg(vk_session,user_id, f"Вы уже состоите в клане",None,chat_id)
		else:
			all.send_some_msg(vk_session,user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None, chat_id)





def clan_join(vk_session, user_id, event_message, chat_id=None):
	msg = event_message
	msg = msg.split(" ")
	try:
		if (msg[0]+msg[1]+msg[2]).lower() in ('вступитьвклан'):
			cost = 100
			if all.is_registration(user_id):
				if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
					if all.in_clan_check(user_id):
						if bd_function.select("money", "vk_id", user_id, "Character")[0] >= cost:
								if all.join_clan(user_id, msg[3]):
									all.send_some_msg(vk_session,user_id, f"Теперь ты часть клана {msg[3]}",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
														,chat_id)
								else:
									all.send_some_msg(vk_session,user_id, f"Такого клана не существует",None,chat_id)
						else:
							all.send_some_msg(vk_session,user_id, f"Вход в клан обойдеться вам в {cost}&#129472;",None,chat_id)
					else:
						all.send_some_msg(vk_session,user_id, f"Вы уже состоите в клане",None,chat_id)
			else:
				all.send_some_msg(vk_session,user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None, chat_id)
	except:
		pass

def clan_exit(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'выйти из клана':
		cost = 0
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if not all.in_clan_check(user_id):
					if bd_function.select("money", "vk_id", user_id, "Character")[0] >= cost:
						if not all.clan_leader_check(user_id):
							all.send_some_msg(vk_session,user_id, f"Теперь ты снова одиночная крыса",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
								,chat_id)
							bd_function.update("id_clan", 0, "vk_id", user_id, "Character")
						elif len(all.player_in_clan(user_id))<2:
							all.send_some_msg(vk_session,user_id, f"Теперь ты снова одиночная крыса",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
							,chat_id)
							all.clan_delete(user_id)
							bd_function.update("id_clan", 0, "vk_id", user_id, "Character")
						else:
							# all.clan_delete(user_id)
							# all.send_some_msg(vk_session,user_id, f"Теперь ты снова одиночная крыса",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
							# ,chat_id)
							# bd_function.update("id_clan", 0, "vk_id", user_id, "Character")
							all.send_some_msg(vk_session,user_id, f"перед тем как выйти из клана, передайте права лидера другой крысе;",None,chat_id)
					else:
						all.send_some_msg(vk_session,user_id, f"Выход из клана обойдеться вам в {cost}&#129472;",None,chat_id)
				else:
					all.send_some_msg(vk_session,user_id, f"Вы уже состоите в клане",None,chat_id)
		else:
			all.send_some_msg(vk_session,user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None, chat_id)


# def clan_delete(vk_session, user_id, event_message, chat_id=None):
# 	if event_message.lower() == 'распустить клан':
# 		cost = 0
# 		if all.is_registration(user_id):
# 			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
# 				if not all.in_clan_check(user_id):
# 					if bd_function.select("money", "vk_id", user_id, "Character")[0] >= cost:
# 						if all.clan_leader_check(user_id):
# 							all.send_some_msg(vk_session,user_id, f"Теперь ты снова одиночная крыса",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
# 								,chat_id)
# 							bd_function.update("id_clan", 0, "vk_id", user_id, "Character")
# 						elif len(all.player_in_clan(user_id))<2:
# 							all.send_some_msg(vk_session,user_id, f"Теперь ты снова одиночная крыса",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
# 							,chat_id)
# 							all.clan_delete(user_id)
# 							bd_function.update("id_clan", 0, "vk_id", user_id, "Character")
# 						else:
# 							# all.clan_delete(user_id)
# 							# all.send_some_msg(vk_session,user_id, f"Теперь ты снова одиночная крыса",keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu()
# 							# ,chat_id)
# 							# bd_function.update("id_clan", 0, "vk_id", user_id, "Character")
# 							all.send_some_msg(vk_session,user_id, f"перед тем как выйти из клана, передайте права лидера другой крысе;",None,chat_id)
# 					else:
# 						all.send_some_msg(vk_session,user_id, f"Выход из клана обойдеться вам в {cost}&#129472;",None,chat_id)
# 				else:
# 					all.send_some_msg(vk_session,user_id, f"Вы уже состоите в клане",None,chat_id)
# 		else:
# 			all.send_some_msg(vk_session,user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None, chat_id)


def clan_name_change(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'сменить имя клана':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.name_change(user_id, event_message)
				all.send_some_msg(vk_session, user_id, f"Введите имя персонажа", "cls_keyboard", chat_id)
				all.status_setup(user_id, "clan_name_setup")
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
												chat_id)


def clan_menu(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'кланы':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id,
													"Сообзение про кланы",
													keyboard.user_clan_menu() if (chat_id == None) else keyboard.chat_clan_menu(),
													chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
												chat_id)


def exit(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() in ('выйти', 'на улицу'):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id, "Куда пойдем?",
								  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
								  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def work(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'поиск еды':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id,
								  " Ну, граждане алкоголики, хулиганы, тунеядцы… Кто хочет сегодня поработать? А?!?",
								  keyboard.user_taverna_menu() if (chat_id == None) else keyboard.chat_taverna_menu(),
								  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def work_start(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'пошарить по мусоркам':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait"):
				energy = bd_function.select("energy_now", "vk_id", user_id, "Character")[0]
				if energy > 0:
					bd_function.update("energy_now", energy - 1, "vk_id", user_id, "Character")
					all.send_some_msg(vk_session, user_id,
									  "Крыс ушел на поиски еды, не забудь отозвать его командой 'завершить поиски', через 15 минуты",
									  keyboard.user_work_menu() if (chat_id == None) else keyboard.chat_work_menu(),
									  chat_id)
					bd_function.update("work_start", datetime.now(), "vk_id", user_id, "Character")
					bd_function.update("status", "work1", "vk_id", user_id, "Character")
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Твой крысюк слишком сильно устал для работы, дай ему чуть-чуть отдохнуть",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.user_main_menu(),
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)

	elif event_message.lower() == 'трудоустройство по специальности':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait"):
				energy = bd_function.select("energy_now", "vk_id", user_id, "Character")[0]
				if energy > 0:
					bd_function.update("energy_now", energy - 1, "vk_id", user_id, "Character")
					all.send_some_msg(vk_session, user_id,
									  "Крыс ушел на поиски еды, не забудь отозвать его командой 'завершить поиски', через 2 часа",
									  keyboard.user_work_menu() if (chat_id == None) else keyboard.chat_work_menu(),
									  chat_id)
					bd_function.update("work_start", datetime.now(), "vk_id", user_id, "Character")
					bd_function.update("status", "work2", "vk_id", user_id, "Character")
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Твой крысюк слишком сильно устал для работы, дай ему чуть-чуть отдохнуть",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.user_main_menu(),
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)

	elif event_message.lower() == 'кража еды из ресторана':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait"):
				energy = bd_function.select("energy_now", "vk_id", user_id, "Character")[0]
				if energy > 0:
					bd_function.update("energy_now", energy - 1, "vk_id", user_id, "Character")
					all.send_some_msg(vk_session, user_id,
									  "Крыс ушел на поиски еды, не забудь отозвать его командой 'завершить поиски', через 8 часов",
									  keyboard.user_work_menu() if (chat_id == None) else keyboard.chat_work_menu(),
									  chat_id)
					bd_function.update("work_start", datetime.now(), "vk_id", user_id, "Character")
					bd_function.update("status", "work3", "vk_id", user_id, "Character")
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Твой крысюк слишком сильно устал для работы, дай ему чуть-чуть отдохнуть",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.user_main_menu(),
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def work_end(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'завершить поиски':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("work1"):
				work_time = all.work_comleate_check(user_id, config.work_time_in_min1)
				if work_time == "True":
					payment = randint(20, 50)
					all.send_some_msg(vk_session, user_id,
									  f"Поздравляю вы успешно справились \n +{payment}&#129472;",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
									  chat_id)
					bd_function.update("status", "wait", "vk_id", user_id, "Character")
					increace.money(user_id, payment)
					increace.xp(user_id, 5)
					if all.lvl_check(user_id)[0]:
						all.send_some_msg(vk_session, user_id, f"Поздравляю, вы получили уровень!!!", None, chat_id)
				# bd_function.update("work_start",None,"vk_id",user_id,"Character")
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Еще слишком рано, ты сможешь вернуться через {config.work_time_in_min1 - work_time} минут",
									  keyboard.user_work_menu() if (chat_id == None) else keyboard.chat_work_menu(),
									  chat_id)

			elif all.status_check(user_id) in ("work2"):
				work_time = all.work_comleate_check(user_id, config.work_time_in_min2)
				if work_time == "True":
					payment = randint(80, 139)
					all.send_some_msg(vk_session, user_id,
									  f"Поздравляю вы успешно справились \n +{payment}&#129472;",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
									  chat_id)
					bd_function.update("status", "wait", "vk_id", user_id, "Character")
					increace.money(user_id, payment)
					increace.xp(user_id, 12)
					if all.lvl_check(user_id)[0]:
						all.send_some_msg(vk_session, user_id, f"Поздравляю, вы получили уровень!!!", None, chat_id)
				# bd_function.update("work_start",None,"vk_id",user_id,"Character")
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Еще слишком рано, ты сможешь вернуться через {config.work_time_in_min2 - work_time} минут",
									  keyboard.user_work_menu() if (chat_id == None) else keyboard.chat_work_menu(),
									  chat_id)
			elif all.status_check(user_id) in ("work3"):
				work_time = all.work_comleate_check(user_id, config.work_time_in_min3)
				if work_time == "True":
					payment = randint(170, 240)
					all.send_some_msg(vk_session, user_id,
									  f"Поздравляю вы успешно справились \n +{payment}&#129472;",
									  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
									  chat_id)
					bd_function.update("status", "wait", "vk_id", user_id, "Character")
					increace.money(user_id, payment)
					increace.xp(user_id, 30)
					if all.lvl_check(user_id)[0]:
						all.send_some_msg(vk_session, user_id, f"Поздравляю, вы получили уровень!!!", None, chat_id)
				# bd_function.update("work_start",None,"vk_id",user_id,"Character")
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Еще слишком рано, ты сможешь вернуться через {config.work_time_in_min3 - work_time} минут",
									  keyboard.user_work_menu() if (chat_id == None) else keyboard.chat_work_menu(),
									  chat_id)
			else:
				all.send_some_msg(vk_session, user_id, f"Ты сейчас не на работе",
								  None,
								  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def my_rat(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() in ('мой крысюк', "моя крыса"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3", "fight"):
				info = all.info(user_id)
				all.send_some_msg(vk_session, user_id, f"&#128000; Имя крысы: {info[2]} \n \
&#11088; Уровень: {info[3]} ({info[19]}/{all.lvl_check(user_id)[1]}) \n \
&#128076; Очков улучшений: {info[14]} \n \
&#128331; Клан: скоро будет &#128077;\n \
{'&#9989; Премиум аккаунт ' if all.premium_check(user_id) else '&#10060; Обычный работяга'} \n \
&#129472; Хавчик: {info[7]} \n \
&#128298; Урон: {math.ceil(info[10] * info[22])} \n \
&#10084; Здоровье: {info[8]} / {math.ceil(info[9] * info[23])} \n\
{all.indecators_view(info[8], math.ceil(info[9] * info[23]))}\n\
&#9889; Энергия: {info[11]} / {math.ceil(info[12] * info[24])} \n \
{all.indecators_view(info[11], math.ceil(info[12] * info[24]))} \n", keyboard.user_rat_modify_menu(user_id) if (
						chat_id == None) else keyboard.chat_rat_modify_menu(user_id), chat_id,
								  f'photo-{config.group_id}_{info[21]}_eea58abbd82cc85434')
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def accept_name(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'принять':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("confirm_name"):
				all.send_some_msg(vk_session, user_id, f"Изменение принято",
								  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
								  chat_id)
				all.name_change(user_id, (bd_function.select("required", "vk_id", user_id, "Character")[0]))
				all.status_setup(user_id, "wait")
			elif all.status_check(user_id) in ("clan_confirm_name"):
				all.send_some_msg(vk_session, user_id, f"Изменение принято",
								  keyboard.user_main_menu() if (chat_id == None) else keyboard.chat_main_menu(),
								  chat_id)
				all.clan_name_change(user_id, (bd_function.select("required", "vk_id", user_id, "Character")[0]))
				all.status_setup(user_id, "wait")
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def deny_name(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == 'отменить':
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("confirm_name"):
				all.send_some_msg(vk_session, user_id, f"Изменение отклонено", "cls_keyboard", chat_id)
				all.status_setup(user_id, "name_setup")
				all.send_some_msg(vk_session, user_id,
								  f"Введите ваше имя, состоящее из букв русского и английского алфавита, цифр и нижнего подчеркивания длинной от 3 до 19 символов",
								  "cls_keyboard", chat_id)
			elif all.status_check(user_id) in ("clan_confirm_name"):
				all.send_some_msg(vk_session, user_id, f"Изменение отклонено", "cls_keyboard", chat_id)
				all.status_setup(user_id, "clan_name_setup")
				all.send_some_msg(vk_session, user_id,
								  f"Введите имя вашего клана, состоящее из букв русского и английского алфавита, цифр и нижнего подчеркивания длинной от 3 до 19 символов",
								  "cls_keyboard", chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def post_name(vk_session, user_id, event_message, chat_id=None):
	if (event_message.lower() != "начать") and (event_message.lower() != "отменить") and (
			event_message.lower() != "сменить имя"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("name_setup"):
				if re.fullmatch(r'\w{3,19}', event_message):
					name = bd_function.select("name", "name", event_message, "Character")
					if not name:
						all.status_setup(user_id, "confirm_name")
						bd_function.update("required", event_message, "vk_id", user_id, "Character")
						all.send_some_msg(vk_session, user_id,
										  f"Изменить имя на: {event_message}. Все верно?",
										  keyboard.user_confirm_meny() if (
												  chat_id == None) else keyboard.chat_confirm_meny(),
										  chat_id)
					else:
						all.send_some_msg(vk_session, user_id,
										  f"Неккоректный ввод, имя должно состоять из букв русского и английского алфавита, цифр и нижнего подчеркивания длинной от 3 до 19 символов",
										  None,
										  chat_id)
			elif all.status_check(user_id) in ("clan_name_setup"):
				if re.fullmatch(r'\w{3,19}', event_message):
					name = bd_function.select("name", "name", event_message, "Clan")
					if not name:
						all.status_setup(user_id, "clan_confirm_name")
						bd_function.update("required", event_message, "vk_id", user_id, "Character")
						all.send_some_msg(vk_session, user_id,
										  f"Изменить имя клана на: {event_message}. Все верно?",
										  keyboard.user_confirm_meny() if (
												  chat_id == None) else keyboard.chat_confirm_meny(),
										  chat_id)
					else:
						all.send_some_msg(vk_session, user_id, f"Такой клан уже существует. Будь оригинальней)",
										  None,
										  chat_id)
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Неккоректный ввод, имя клана должно состоять из букв русского и английского алфавита, цифр и нижнего подчеркивания длинной от 3 до 19 символов",
									  None,
									  chat_id)



def evolve_menu(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == "пройти эволюцию":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id,
								  f'Выбирите вид эволюции: \n \n &#128170;Путь урона&#128170; \n"Я не боюсь того, кто изучает 10 000 различных ударов. Я боюсь того, кто изучает один удар 10 000 раз." \n \n &#10084;Путь здоровья&#10084; \n "Здоровье — не всё, но всё без здоровья ничто." \n \n &#9889;Путь энергии&#9889; \n "Он был полон энергии, видимо, вставил себе клизму из кофе."',
								  keyboard.user_evolve_menu() if (
										  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def evolve(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == "урон":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if increace.evolve(user_id, "damage"):
					all.send_some_msg(vk_session, user_id, f"Ваш крысюк эволюционировал",
									  keyboard.user_evolve_menu() if (
											  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас нет камня эволюции",
									  keyboard.user_evolve_menu() if (
											  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)
	elif event_message.lower() == "здоровье":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if increace.evolve(user_id, "hp"):
					all.send_some_msg(vk_session, user_id, f"Ваш крысюк эволюционировал",
									  keyboard.user_evolve_menu() if (
											  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас нет камня эволюции",
									  keyboard.user_evolve_menu() if (
											  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)
	elif event_message.lower() == "энергия":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if increace.evolve(user_id, "energy"):
					all.send_some_msg(vk_session, user_id, f"Ваш крысюк эволюционировал",
									  keyboard.user_evolve_menu() if (
											  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас нет камня эволюции",
									  keyboard.user_evolve_menu() if (
											  chat_id == None) else keyboard.chat_evolve_menu(), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def roullete(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("рулетка"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				try:
					if int(msg[1]) >= 10 and int(msg[1]) < +10000:
						if int(msg[1]) <= bd_function.select("money", "vk_id", user_id, "Character")[0]:
							if msg[2] in ("черное", "красное", "зеленое", "четное", "нечетное"):
								res = mini_game.roullere(user_id, msg[1], msg[2])
								if res[1] and msg[2] == "зеленое":
									all.send_some_msg(vk_session, user_id,
													  f"Выпало {res[0]}\n Вы выйграли {int(msg[1]) * 35} &#129472;",
													  keyboard.roulette(
														  bd_function.select("bet", "vk_id", user_id, "Character")[
															  0]) if (chat_id == None) else None, chat_id)
								else:
									if res[1]:
										all.send_some_msg(vk_session, user_id,
														  f"Выпало {res[0]}\n Вы выйграли {int(msg[1])} &#129472;",
														  keyboard.roulette(
															  bd_function.select("bet", "vk_id", user_id, "Character")[
																  0]) if (chat_id == None) else None, chat_id)
									else:
										all.send_some_msg(vk_session, user_id, f"Выпало {res[0]}\n Мууу, вы проиграли",
														  keyboard.roulette(
															  bd_function.select("bet", "vk_id", user_id, "Character")[
																  0]) if (chat_id == None) else None, chat_id)
							else:
								all.send_some_msg(vk_session, user_id,
												  f"У нас такого нет. Список исходов, на которые мы принимаем ставки: [черное, красное, зеленое, четное, нечетное]",
												  None, chat_id)
						else:
							all.send_some_msg(vk_session, user_id, f"У вас нет столько хавчика", None, chat_id)
							all.send_some_msg(vk_session, user_id, f"{all.show_money(user_id)}",
											  keyboard.roulette() if (chat_id == None) else None, chat_id)
					else:
						all.send_some_msg(vk_session, user_id, f"Ставка должна быть от 10 до 10000 хавчика",
										  keyboard.roulette(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None, chat_id)
				except:
					all.send_some_msg(vk_session, user_id,
									  f"чтобы сыграть в рулетку импользуйе команду [Рулетка ставка исход ]", None,
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def bj(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	try:
		if msg[0] + msg[1] in ("блэкджек", "блекджек"):
			if all.is_registration(user_id):
				if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
					if not black_jeck.in_game_check(user_id):
						if int(msg[2]) <= bd_function.select("money", "vk_id", user_id, "Character")[0]:
							try:
								black_jeck.start_game(user_id, msg[2])
								all.send_some_msg(vk_session, user_id, f"Начнем игру", None, chat_id)
								all.send_some_msg(vk_session, user_id, f"{black_jeck.show(user_id)}",
												  keyboard.black_jack_play(
													  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
														  chat_id == None) else None, chat_id)
								if black_jeck.bust_check(user_id) == "BJ":
									all.send_some_msg(vk_session, user_id,
													  f"Блэк Джек &#128526;\n +{bd_function.select('bet', 'vk_id', user_id, 'BJ')[0] * 2 + bd_function.select('bet', 'vk_id', user_id, 'BJ')[0] // 2}&#129472; \n {all.show_money(user_id)}",
													  keyboard.black_jack_start(
														  bd_function.select("bet", "vk_id", user_id, "Character")[
															  0]) if (
															  chat_id == None) else None, chat_id)
									bd_function.delete("vk_id", user_id, "BJ")
							except:
								all.send_some_msg(vk_session, user_id,
												  f"Чтобы начать игру в Блэк Джек введите команду[Блек джек ставка]",
												  None,
												  chat_id)
						else:
							all.send_some_msg(vk_session, user_id, f"У вас нет столько хавчика", None, chat_id)
							all.send_some_msg(vk_session, user_id, f"{all.show_money(user_id)}",
											  keyboard.black_jack_start(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None,
											  chat_id)
			else:
				all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его",
								  None,
								  chat_id)
	except:
		pass

	if msg[0] in ("еще", "ещё"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if black_jeck.in_game_check(user_id):
					black_jeck.take_card(user_id, "player")
					if black_jeck.bust_check(user_id):
						all.send_some_msg(vk_session, user_id, f"{black_jeck.show(user_id)}", keyboard.black_jack_play(
							bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (chat_id == None) else None,
										  chat_id)
					else:
						all.send_some_msg(vk_session, user_id, f"{black_jeck.show(user_id)}", None, chat_id)
						all.send_some_msg(vk_session, user_id, f"Перебор, вы проиграли \n {all.show_money(user_id)}",
										  keyboard.black_jack_start(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None, chat_id)
						bd_function.delete("vk_id", user_id, "BJ")

	if msg[0] == "пас":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if black_jeck.in_game_check(user_id):
					if black_jeck.win_chek(user_id) == "win":
						bet = bd_function.select("bet", "vk_id", user_id, "BJ")[0]
						money_now = bd_function.select("money", "vk_id", user_id, "Character")[0]
						bd_function.update("money", money_now + int(bet) * 2, "vk_id", user_id, "Character")
						all.send_some_msg(vk_session, user_id, f"{black_jeck.show(user_id)}", None, chat_id)
						all.send_some_msg(vk_session, user_id,
										  f"Ты победил! &#128524; \n +{bd_function.select('bet', 'vk_id', user_id, 'BJ')[0] * 2}&#129472; \n {all.show_money(user_id)}",
										  keyboard.black_jack_start(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None, chat_id)
						bd_function.delete("vk_id", user_id, "BJ")
					elif black_jeck.win_chek(user_id) == "loss":
						all.send_some_msg(vk_session, user_id, f"{black_jeck.show(user_id)}", None, chat_id)
						all.send_some_msg(vk_session, user_id, f"Ты проиграл! &#128577; \n {all.show_money(user_id)}",
										  keyboard.black_jack_start(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None, chat_id)
						bd_function.delete("vk_id", user_id, "BJ")
					elif black_jeck.win_chek(user_id) == "draw":
						bet = bd_function.select("bet", "vk_id", user_id, "BJ")[0]
						money_now = bd_function.select("money", "vk_id", user_id, "Character")[0]
						bd_function.update("money", money_now + int(bet), "vk_id", user_id, "Character")
						all.send_some_msg(vk_session, user_id, f"{black_jeck.show(user_id)}", None, chat_id)
						all.send_some_msg(vk_session, user_id,
										  f"Ничья &#128533;\n +{bd_function.select('bet', 'vk_id', user_id, 'BJ')[0]}&#129472; \n {all.show_money(user_id)}",
										  keyboard.black_jack_start(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None, chat_id)
						bd_function.delete("vk_id", user_id, "BJ")
			# else:


#     all.send_some_msg(vk_session, user_id, f"Вы уже заняты другими вещами", None, chat_id )


def slot(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("однорукий"):
		# try:
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if int(msg[1]) >= 10 and int(msg[1]) <= 10000:
					if int(msg[1]) <= bd_function.select("money", "vk_id", user_id, "Character")[0]:
						res = mini_game.slot(user_id, msg[1])
						with sqlite3.connect("database.db") as db:
							cursor = db.cursor()
							cursor.execute(f"SELECT jekpot FROM Const")
							result = cursor.fetchone()[0]
						all.send_some_msg(vk_session, user_id, f"Джекпот: {result}&#129472;",
										  keyboard.onehand(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None,
										  chat_id)
						if res[1] == "яблоки":
							all.send_some_msg(vk_session, user_id,
											  f"Вы выйграли(х3) \n {res[0]} \n +{int(msg[1]) * 3}&#129472;  \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
						elif res[1] == "вишни":
							all.send_some_msg(vk_session, user_id,
											  f"Вы вернули ставку \n {res[0]} \n +{int(msg[1])}&#129472; \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
						elif res[1] == "лимоны":
							all.send_some_msg(vk_session, user_id,
											  f"Вы выйграли(х5) \n {res[0]} \n +{int(msg[1]) * 5}&#129472; \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
						elif res[1] == "бриллианты":
							all.send_some_msg(vk_session, user_id,
											  f"Вы выйграли(х10) \n {res[0]} \n +{int(msg[1]) * 10}&#129472; \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
						elif res[1] == "деньги":
							all.send_some_msg(vk_session, user_id,
											  f"Вы выйграли(х100) \n {res[0]} \n +{int(msg[1]) * 50}&#129472; \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
						elif res[1] == "джекпот":
							all.send_some_msg(vk_session, user_id,
											  f"&#129297;!!!ДЖЕКПОТ!!!&#129297; \n {res[0]} \n +джекпот&#129472; \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
						elif res[1] == "loss":
							all.send_some_msg(vk_session, user_id,
											  f"ничего не сыграло&#128577; \n {res[0]} \n\n {all.show_money(user_id)}",
											  keyboard.onehand(
												  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
													  chat_id == None) else None, chat_id)
					else:
						all.send_some_msg(vk_session, user_id, f"У вас нет столько хавчика",
										  keyboard.onehand(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None,
										  chat_id)
						all.send_some_msg(vk_session, user_id, f"{all.show_money(user_id)}",
										  keyboard.onehand(
											  bd_function.select("bet", "vk_id", user_id, "Character")[0]) if (
												  chat_id == None) else None,
										  chat_id)
				else:
					all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его",
									  None,
									  chat_id)


def show_inventory(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == "инвентарь":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if chat_id is None:
					keyboar = keyboard.user_inventory_menu()
				else:
					keyboar = keyboard.chat_inventory_menu()
				inventory = bd_function.select("*", "vk_id", user_id, "Inventory")
				all.send_some_msg(vk_session, user_id, f"Ваш инвентарь:\n \
								&#128138;Аптечки: {inventory[2]}\n\
								&#9981;Энергетики: {inventory[3]}\n\
								&#128511;Камни эволюции: {inventory[4]}\n\
								&#127866;Пиво: {inventory[5]}",
								  keyboar, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def show_shop(vk_session, user_id, event_message, chat_id=None):
	if event_message.lower() == "в магазин":
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				if chat_id is None:
					keyboar = keyboard.user_shop_menu()
				else:
					keyboar = keyboard.chat_shop_menu()
				inventory = bd_function.select("*", "vk_id", user_id, "Inventory")
				all.send_some_msg(vk_session, user_id, f"Ваш инвентарь:\n \
								&#128138;Аптечки: {inventory[2]}\n\
								&#9981;Энергетики: {inventory[3]}\n\
								&#128511;Камни эволюции: {inventory[4]}\n\
								&#127866;Пиво: {inventory[5]}",
								  keyboar, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def buy(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("купить"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				try:
					if msg[1] in ('аптечку', 'энергетик', 'пиво', 'камень'):
						if shop.buy(user_id, msg[1]):
							all.send_some_msg(vk_session, user_id, f"Вы приобрели 1 {msg[1]}",
											  keyboard.user_shop_menu() if (
													  chat_id == None) else keyboard.chat_shop_menu(), chat_id)
							show_shop(vk_session, user_id, "инвентарь", chat_id)
						else:
							all.send_some_msg(vk_session, user_id, f"Вот бы еще бабки на покупку были, эх...",
											  keyboard.user_shop_menu() if (
													  chat_id == None) else keyboard.chat_shop_menu(),
											  chat_id)
							show_shop(vk_session, user_id, event_message, chat_id)
					else:
						all.send_some_msg(vk_session, user_id,
										  f"У нас такого нет. Вы можете купить что-то из: [аптечка, энергетик, пиво, камень эволюции]",
										  keyboard.user_shop_menu() if (
												  chat_id == None) else keyboard.chat_shop_menu(), chat_id)
				except:
					all.send_some_msg(vk_session, user_id,
									  f"чтобы купить что-то используйте команду [Купить название_товара]",
									  keyboard.user_shop_menu() if (
											  chat_id == None) else keyboard.chat_shop_menu(),
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def sell(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("продать"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				try:
					if msg[1] in ('аптечку', 'энергетик', 'пиво'):
						if shop.sell(user_id, msg[1]):
							all.send_some_msg(vk_session, user_id, f"Вы продали 1 {msg[1]}", None, chat_id)
						else:
							all.send_some_msg(vk_session, user_id,
											  f"Чтобы продать что-нибудь ненужное, надо сначала купить что-нибудь ненужное",
											  None, chat_id)
					else:
						all.send_some_msg(vk_session, user_id,
										  f"Мы не принимаем такой товар. Вы можете продать что-то из: [аптечка, энергетик, пиво]",
										  None, chat_id)
				except:
					all.send_some_msg(vk_session, user_id,
									  f"чтобы купить что-то используйте команду [Купить название_товара]", None,
									  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def use(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("использовать"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				try:
					if msg[1] in ('аптечку', 'энергетик', 'пиво'):
						if all.use(user_id, msg[1]):
							all.send_some_msg(vk_session, user_id, f"Вы использовали {msg[1]}", None, chat_id)
						else:
							all.send_some_msg(vk_session, user_id,
											  f"У вас нет этого предмета, преобретите его в магазине, используя команду [купить название_предмета]",
											  None, chat_id)
					else:
						all.send_some_msg(vk_session, user_id,
										  f"Такого предмета не существует. Вы можете использовать что-то из: [аптечку, энергетик, пиво]",
										  None, chat_id)
				except:
					all.send_some_msg(vk_session, user_id,
									  f"чтобы ипользовать предмет пропишите команду [Использовать название_предмета]",
									  None, chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)

def arena(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("арена"):
		if all.is_registration(user_id):
			all.send_some_msg(vk_session, user_id, f"На данный момент сражение происходит через вызов на бой другого крысюка,\n вот правила - https://vk.com/@theratbot-gaid?anchor=boy", None, chat_id)

def help(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("помощь") or msg == ("гайд"):
		if all.is_registration(user_id):
			all.send_some_msg(vk_session, user_id, f"Гайд - https://vk.com/@theratbot-gaid", None, chat_id)

def top(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("топ"):
		if msg[1] == ("хавчик"):
			otvet = f"Самые богатые крысы:\n"
			with sqlite3.connect("database.db") as db:
				cursor = db.cursor()
				cursor.execute(f"SELECT * FROM Character ORDER BY money DESC LIMIT 5")
				result = cursor.fetchall()
				for i in result:
					otvet += f"{result.index(i) + 1}. [id{i[1]}|{i[2]}], {i[7]} &#129472;\n"
			all.send_some_msg(vk_session, user_id, otvet, None, chat_id)
		elif msg[1] == ("победы"):
			otvet = f"Топ по победам:\n"
			with sqlite3.connect("database.db") as db:
				cursor = db.cursor()
				cursor.execute(f"SELECT * FROM Character ORDER BY number_win DESC LIMIT 5")
				result = cursor.fetchall()
				for i in result:
					otvet += f"{result.index(i) + 1}. [id{i[1]}|{i[2]}], {i[26]} &#9996;\n"
			all.send_some_msg(vk_session, user_id, otvet, None, chat_id)
		elif msg[1] == ("уровень"):
			otvet = f"Топ по уровню:\n"
			with sqlite3.connect("database.db") as db:
				cursor = db.cursor()
				cursor.execute(f"SELECT * FROM Character ORDER BY lvl DESC LIMIT 5")
				result = cursor.fetchall()
				for i in result:
					otvet += f"{result.index(i) + 1}. [id{i[1]}|{i[2]}], {i[3]} &#11088;\n"
			all.send_some_msg(vk_session, user_id, otvet, None, chat_id)
		elif (msg[1] == ("уебищ")) or (msg[1] == ("уёбищ")):
			otvet = f"Топ уёбищ:\n"
			with sqlite3.connect("database.db") as db:
				cursor = db.cursor()
				cursor.execute(f"SELECT * FROM Character")
				result = cursor.fetchall()
				rec = random.sample(result, 5)
				for i in rec:
					otvet += f"{rec.index(i) + 1}. [id{i[1]}|{i[2]}] &#129313;\n"
			all.send_some_msg(vk_session, user_id, otvet, None, chat_id)



def balance(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("баланс"):
		if all.is_registration(user_id):
			money = bd_function.select("money", "vk_id", user_id, "Character")
			all.send_some_msg(vk_session, user_id, f"У тебя {money[0]} хавчика", None, chat_id)

def black_jack_menu(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("блэк джек"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				bd_function.update("required", "blackjak", "vk_id", user_id, "character")
				all.send_some_msg(vk_session, user_id, f"Сыграем?", keyboard.black_jack_start(
					bd_function.select("bet", "vk_id", user_id, "Character")[0]), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def roulette_menu(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("рулеточка"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				bd_function.update("required", "roulette", "vk_id", user_id, "character")
				all.send_some_msg(vk_session, user_id, f"Сыграем?",
								  keyboard.roulette(bd_function.select("bet", "vk_id", user_id, "Character")[0]),
								  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def slot_menu(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("слоты"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				bd_function.update("required", "onehand", "vk_id", user_id, "character")
				all.send_some_msg(vk_session, user_id, f"Сыграем?",
								  keyboard.onehand(bd_function.select("bet", "vk_id", user_id, "Character")[0]),
								  chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def casino_menu(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	if msg == ("казино"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				all.send_some_msg(vk_session, user_id, f"Сыграем?", keyboard.casino(), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


def bet_change(vk_session, user_id, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split(" ")
	if msg[0] == ("ставка"):
		if all.is_registration(user_id):
			if all.status_check(user_id) in ("wait", "work1", "work2", "work3"):
				back = bd_function.select("required", "vk_id", user_id, "Character")[0]
				if msg[1] == ("x2"):
					bet = bd_function.select("bet", "vk_id", user_id, "Character")[0]
					bd_function.update("bet", bet * 2, "vk_id", user_id, "Character")
					if back == "blackjak":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.black_jack_start(bet * 2),
										  chat_id)
					elif back == "roulette":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.roulette(bet * 2), chat_id)
					elif back == "onehand":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.onehand(bet * 2), chat_id)
				if msg[1] == ("x0.5"):
					bet = bd_function.select("bet", "vk_id", user_id, "Character")[0]
					if bet > 1:
						bd_function.update("bet", bet // 2, "vk_id", user_id, "Character")
					if back == "blackjak":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.black_jack_start(bet // 2),
										  chat_id)
					elif back == "roulette":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.roulette(bet // 2), chat_id)
					elif back == "onehand":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.onehand(bet // 2), chat_id)
				if msg[1] == ("+1"):
					bet = bd_function.select("bet", "vk_id", user_id, "Character")[0]
					if bet >= 1:
						bd_function.update("bet", bet + 1, "vk_id", user_id, "Character")
					if back == "blackjak":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.black_jack_start(bet + 1),
										  chat_id)
					elif back == "roulette":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.roulette(bet + 1), chat_id)
					elif back == "onehand":
						all.send_some_msg(vk_session, user_id, f"Ставка изменена", keyboard.onehand(bet + 1), chat_id)
		else:
			all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его", None,
							  chat_id)


class Fighter:
	coef_low_attack = 0.25
	time_for_turn_minute = 3
	price_fight = 50

	def go_fight(vk_session, user_id, event_message, chat_id=None):
		if event_message.lower().startswith('бой '):
			if all.is_registration(user_id):
				if all.status_check(user_id) == "wait":
					rat1 = bd_function.select("*", "vk_id", user_id, "Character")
					if rat1[7] >= Fighter.price_fight:
						rat2 = bd_function.select("*", "name", event_message[4:], "Character")
						if rat2 is not None:
							if rat2[1] != rat1[1]:
								if rat2[13] == "wait":
									if rat2[7] >= Fighter.price_fight:
										bd_function.update("money", rat1[7] - Fighter.price_fight, "vk_id", rat1[1],
														   "Character")
										all.status_setup(user_id, "fight")
										Fighter.start_fight(user_id, rat2[1])
										if (chat_id is not None):
											bd_function.update("chat_id", chat_id, "vk_id1", user_id, "Fights")
										try:
											all.send_some_msg(vk_session, rat2[1], f"{rat1[2]} бросил вам вызов",
															  keyboard.user_check_fight_menu())
											all.send_some_msg(vk_session, rat1[1], f"Ты бросил вызов {rat2[2]}",)
										except Exception as e:
											if e.code == 901:
												all.send_some_msg(vk_session, user_id,
																  f"Для сражения, обоим соперникам необходимо сначала написать любое сообщение крысоботу, либо разблокировать его",
																  None,
																  chat_id)
												all.status_setup(user_id, "wait")
												bd_function.delete("vk_id1", user_id, "Fights")
												bd_function.update("money", rat1[7], "vk_id", rat1[1], "Character")
									else:
										all.send_some_msg(vk_session, user_id,
														  f"У твоего соперника не хватает хавчика для боя, нужно {Fighter.price_fight}",
														  None, chat_id)
								else:
									all.send_some_msg(vk_session, user_id,
													  f"К сожалению {event_message[4:]} сейчас не может сражаться", None,
													  chat_id)
							else:
								all.send_some_msg(vk_session, user_id,
												  f"Чел ты... Нельзя драться с самим с собой", None,
												  chat_id)
						else:
							all.send_some_msg(vk_session, user_id, f"Крысюка с таким именем ещё нет", None, chat_id)
					else:
						all.send_some_msg(vk_session, user_id,
										  f"У тебя не хватает хавчика для боя, нужно {Fighter.price_fight}", None,
										  chat_id)
				else:
					all.send_some_msg(vk_session, user_id,
									  f"Ты сейчас на работе, закончи и приходи сражаться", None, chat_id)
			else:
				all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его",
								  None, chat_id)

	def cancel_fight(vk_session, user_id, event_message, chat_id=None):
		if event_message.lower() == 'отменить бой':
			if all.is_registration(user_id):
				if all.status_check(user_id) == "fight":
					duel = Fighter.get_duel(user_id)
					rat1 = all.info(user_id)
					if duel is not None:
						if duel[10] == "False":
							all.status_setup(user_id, "wait")
							bd_function.delete("id", duel[0], "Fights")
							all.send_some_msg(vk_session, duel[2], f"Соперник отменил вызов", keyboard.user_main_menu(),
											  chat_id)
							all.send_some_msg(vk_session, user_id, f"Вы отменили бой", keyboard.user_main_menu(),
											  chat_id)
							bd_function.update("money", rat1[7] + Fighter.price_fight, "vk_id", rat1[1], "Character")
						else:
							all.send_some_msg(vk_session, user_id, f"Соперник уже принял вызов",
											  keyboard.user_main_menu(), chat_id)

	def reject_fight(vk_session, user_id, event_message, chat_id=None):
		if event_message.lower() == 'отказаться':
			if all.is_registration(user_id):
				if all.status_check(user_id) == "wait":
					duel = Fighter.get_duel(user_id)
					if duel is not None:
						bd_function.delete("id", duel[0], "Fights")
						all.status_setup(duel[1], "wait")
						rat1 = all.info(duel[1])
						rat2 = all.info(user_id)
						bd_function.update("money", rat1[7] + Fighter.price_fight, "vk_id", rat1[1], "Character")
						all.send_some_msg(vk_session, duel[2], f"Ты отказался от боя", keyboard.user_main_menu(), )
						all.send_some_msg(vk_session, duel[1], f"Соперник отказался от боя",
										  keyboard.user_main_menu(), )
						if duel[11] is not None:
							all.send_some_msg(vk_session, duel[1], f"{rat2[2]} отказался от боя", None, duel[11])
					else:
						all.send_some_msg(vk_session, duel[2], f"Тебе не приходило предложение боя",
										  keyboard.user_main_menu(), )

	def agree_fight(vk_session, user_id, event_message, chat_id=None):
		if event_message.lower() == 'согласен':
			if all.is_registration(user_id):
				duel = bd_function.select("*", "vk_id2", user_id, "Fights")
				if duel is not None:
					if all.status_check(user_id) == "wait":
						user2 = bd_function.select("*", "vk_id", user_id, "Character")
						if user2[7] >= Fighter.price_fight:
							agree = duel[10]
							if agree == None:
								all.send_some_msg(vk_session, user_id, "Вам не предлагали сражаться", None, chat_id)
							if agree.lower() == "false":
								all.status_setup(user_id, "fight")
								bd_function.update("money", user2[7] - Fighter.price_fight, "vk_id", user2[1],
												   "Character")
								chat_id = duel[11]
								user1 = bd_function.select("*", "vk_id", duel[1], "Character")
								name1 = user1[2]
								name2 = user2[2]
								try:
									all.send_some_msg(vk_session,
													  user1[1],
													  f"Бой между {name1} и {name2} начался\n"
													  f"==========================\n"
													  f"Характеристики {name1}\n"
													  f"&#128298; Урон: {math.ceil(user1[10] * user1[22])} / {math.ceil(user1[10] * user1[22])} \n "
													  f"&#10084; Здоровье: {user1[8]} / {math.ceil(user1[9] * user1[23])} \n"
													  f"&#9889; Энергия: {user1[11]} / {math.ceil(user1[12] * user1[24])} \n"
													  f"==========================\n"
													  f"Характеристики {name2}\n"
													  f"&#128298; Урон: {math.ceil(user2[10] * user2[22])} / {math.ceil(user2[10] * user2[22])} \n"
													  f"&#10084; Здоровье: {user2[8]} / {math.ceil(user2[9] * user2[23])} \n"
													  f"&#9889; Энергия: {user2[11]} / {math.ceil(user2[12] * user2[24])} \n")
									all.send_some_msg(vk_session,
													  user2[1],
													  f"Бой между {name1} и {name2} начался\n"
													  f"==========================\n"
													  f"Характеристики {name1}\n"
													  f"&#128298; Урон: {math.ceil(user1[10] * user1[22])} / {math.ceil(user1[10] * user1[22])} \n "
													  f"&#10084; Здоровье: {user1[8]} / {math.ceil(user1[9] * user1[23])} \n"
													  f"&#9889; Энергия: {user1[11]} / {math.ceil(user1[12] * user1[24])} \n"
													  f"==========================\n"
													  f"Характеристики {name2}\n"
													  f"&#128298; Урон: {math.ceil(user2[10] * user2[22])} / {math.ceil(user2[10] * user2[22])} \n"
													  f"&#10084; Здоровье: {user2[8]} / {math.ceil(user2[9] * user2[23])} \n"
													  f"&#9889; Энергия: {user2[11]} / {math.ceil(user2[12] * user2[24])} \n")
								except Exception as e:
									if e.code == 901:
										all.status_setup(user1[1], "wait")
										all.status_setup(user2[1], "wait")
										all.send_some_msg(vk_session, user_id,
														  f"Для сражения, обоим соперникам необходимо сначала написать любое сообщение крысоботу, либо разблокировать его",
														  None,
														  chat_id)
										bd_function.delete("id", duel[0], "Fights")
										return
								if (chat_id is not None):
									message_id = vk_session.method('messages.send',
																   {'peer_ids': [chat_id + 2000000000],
																	'message': f"Бой между {name1} и {name2} начался\n"
																			   f"==========================\n"
																			   f"Характеристики {name1}\n"
																			   f"&#128298; Урон: {math.ceil(user1[10] * user1[22])} / {math.ceil(user1[10] * user1[22])} \n "
																			   f"&#10084; Здоровье: {user1[8]} / {math.ceil(user1[9] * user1[23])} \n"
																			   f"&#9889; Энергия: {user1[11]} / {math.ceil(user1[12] * user1[24])} \n"
																			   f"==========================\n"
																			   f"Характеристики {name2}\n"
																			   f"&#128298; Урон: {math.ceil(user2[10] * user2[22])} / {math.ceil(user2[10] * user2[22])} \n"
																			   f"&#10084; Здоровье: {user2[8]} / {math.ceil(user2[9] * user2[23])} \n"
																			   f"&#9889; Энергия: {user2[11]} / {math.ceil(user2[12] * user2[24])} \n",
																	'random_id': 0})[0].get("conversation_message_id")
									bd_function.update("message_id", message_id, "vk_id2", user_id, "Fights")
								bd_function.update("agree2", True, "vk_id2", user_id, "Fights")
								bd_function.update("number_round", 0, "vk_id2", user_id, "Fights")
								bd_function.update("last_ection_time_1", datetime.now(), "vk_id1", duel[1], "Fights")
								bd_function.update("last_ection_time_2", datetime.now(), "vk_id2", user_id, "Fights")
								bd_function.update("damage_now", math.ceil(user1[10] * user1[22]), "vk_id", user1[1],
												   "Character")
								bd_function.update("damage_now", math.ceil(user2[10] * user2[22]), "vk_id", user2[1],
												   "Character")
								all.send_some_msg(vk_session, user2[1], "Куда атакуешь",
												  keyboard.user_fight_attack_menu())
								all.send_some_msg(vk_session, user1[1], "Куда атакуешь",
												  keyboard.user_fight_attack_menu())
							if agree.lower() == "true":
								all.send_some_msg(vk_session, user_id, "Ты уже сражаешься")
						else:
							all.send_some_msg(vk_session, user2[1],
											  f"У тебя не хватает хавчика для боя, нужно {Fighter.price_fight}", None,
											  chat_id)
							user1 = bd_function.select("*", "vk_id", duel[1], "Character")
							all.status_setup(duel[1], "wait")
							bd_function.delete("vk_id1", duel[1], "Fights")
							bd_function.update("money", user1[7], "vk_id", user1[1], "Character")
					else:
						all.send_some_msg(vk_session, user_id, f"Вы не можете согласится так как заняты чем то другим",
										  None, chat_id)

						user1 = bd_function.select("*", "vk_id", duel[1], "Character")
						all.status_setup(duel[1], "wait")
						bd_function.delete("vk_id1", duel[1], "Fights")
						bd_function.update("money", user1[7], "vk_id", user1[1], "Character")
				else:
					all.send_some_msg(vk_session, user_id, f"Вам не предлагали сражаться", None, chat_id)
			else:
				all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его",
								  None, chat_id)

	def start_fight(vk_id1, vk_id2, chat_id=None):
		with sqlite3.connect("database.db") as db:
			cursor = db.cursor()
			cursor.execute(
				f"INSERT INTO Fights (vk_id1, vk_id2, its_all, agree1, agree2) "
				f"VALUES ('{vk_id1}','{vk_id2}','{False}','{True}','{False}')")

	def get_duel(user_id):
		with sqlite3.connect("database.db") as db:
			cursor = db.cursor()
			cursor.execute(f"SELECT {'*'} FROM {'Fights'} WHERE {'vk_id1'} ='{user_id}' OR {'vk_id2'} ='{user_id}'")
			result = cursor.fetchone()
			return result

	def head_kick_fight(vk_session, user_id, event_message):
		if event_message.lower() == 'голова':
			if all.is_registration(user_id):
				if all.status_check(user_id) == "fight":
					duel = Fighter.get_duel(user_id)
					if (duel is not None) and (duel[9].lower() == "true") and (duel[10].lower() == "true"):
						if duel[1] == user_id:
							if (duel[4] == None):
								bd_function.update("last_ection_time_1", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("attack1", "голову", "id", duel[0], "Fights")
								user1 = bd_function.select("*", "vk_id", user_id, "Character")
								if (user1[11] <= 0):
									all.send_some_msg(vk_session, user_id,
													  "Твоя энергия на нуле, тебе не хватило сил выставить щит")
									bd_function.update("defend1", "ничего", "id", duel[0], "Fights")
									duel = Fighter.get_duel(user_id)
									if (duel[7] is not None):
										Fighter.check_round(vk_session, duel)
								else:
									all.send_some_msg(vk_session, user_id, "Что защищаешь",
													  keyboard.user_fight_defend_menu())
							elif (duel[6] == None):
								bd_function.update("last_ection_time_1", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("defend1", "голову", "id", duel[0], "Fights")
								duel = Fighter.get_duel(user_id)
								if (duel[7] is not None):
									Fighter.check_round(vk_session, duel)
							else:
								all.send_some_msg(vk_session, user_id, "Вы уже пробили, ждите соперника")
						elif duel[2] == user_id:
							if (duel[5] == None):
								bd_function.update("last_ection_time_2", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("attack2", "голову", "id", duel[0], "Fights")
								user1 = bd_function.select("*", "vk_id", user_id, "Character")
								if (user1[11] <= 0):
									all.send_some_msg(vk_session, user_id,
													  "Твоя энергия на нуле, тебе не хватило сил выставить щит")
									bd_function.update("defend2", "ничего", "id", duel[0], "Fights")
									duel = Fighter.get_duel(user_id)
									if (duel[6] is not None):
										Fighter.check_round(vk_session, duel)
								else:
									all.send_some_msg(vk_session, user_id, "Что защищаешь",
													  keyboard.user_fight_defend_menu())
							elif (duel[7] == None):
								bd_function.update("last_ection_time_2", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("defend2", "голову", "id", duel[0], "Fights")
								duel = Fighter.get_duel(user_id)
								if (duel[6] is not None):
									Fighter.check_round(vk_session, duel)
							else:
								all.send_some_msg(vk_session, user_id, "Вы уже пробили, ждите соперника")
				else:
					all.send_some_msg(vk_session, user_id, f"Вы сейчас не в бою")

	def body_kick_fight(vk_session, user_id, event_message):
		if event_message.lower() == 'тело':
			if all.is_registration(user_id):
				if all.status_check(user_id) == "fight":
					duel = Fighter.get_duel(user_id)
					if (duel is not None) and (duel[9].lower() == "true") and (duel[10].lower() == "true"):
						if duel[1] == user_id:
							if (duel[4] == None):
								bd_function.update("last_ection_time_1", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("attack1", "тело", "id", duel[0], "Fights")
								user1 = bd_function.select("*", "vk_id", user_id, "Character")
								if (user1[11] <= 0):
									all.send_some_msg(vk_session, user_id,
													  "Твоя энергия на нуле, тебе не хватило сил выставить щит")
									bd_function.update("defend1", "ничего", "id", duel[0], "Fights")
									duel = Fighter.get_duel(user_id)
									if (duel[7] is not None):
										Fighter.check_round(vk_session, duel)
								else:
									all.send_some_msg(vk_session, user_id, "Что защищаешь",
													  keyboard.user_fight_defend_menu())
							elif (duel[6] == None):
								bd_function.update("last_ection_time_1", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("defend1", "тело", "id", duel[0], "Fights")
								duel = Fighter.get_duel(user_id)
								if (duel[7] is not None):
									Fighter.check_round(vk_session, duel)
							else:
								all.send_some_msg(vk_session, user_id, "Вы уже пробили, ждите соперника")
						elif duel[2] == user_id:
							if (duel[5] == None):
								bd_function.update("last_ection_time_2", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("attack2", "тело", "id", duel[0], "Fights")
								user1 = bd_function.select("*", "vk_id", user_id, "Character")
								if (user1[11] <= 0):
									all.send_some_msg(vk_session, user_id,
													  "Твоя энергия на нуле, тебе не хватило сил выставить щит")
									bd_function.update("defend2", "ничего", "id", duel[0], "Fights")
									duel = Fighter.get_duel(user_id)
									if (duel[6] is not None):
										Fighter.check_round(vk_session, duel)
								else:
									all.send_some_msg(vk_session, user_id, "Что защищаешь",
													  keyboard.user_fight_defend_menu())
							elif (duel[7] == None):
								bd_function.update("last_ection_time_2", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("defend2", "тело", "id", duel[0], "Fights")
								duel = Fighter.get_duel(user_id)
								if (duel[6] is not None):
									Fighter.check_round(vk_session, duel)
							else:
								all.send_some_msg(vk_session, user_id, "Вы уже пробили, ждите соперника")
				else:
					all.send_some_msg(vk_session, user_id, f"Вы сейчас не в бою")

	def legs_kick_fight(vk_session, user_id, event_message):
		if event_message.lower() == 'ноги':
			if all.is_registration(user_id):
				if all.status_check(user_id) == "fight":
					duel = Fighter.get_duel(user_id)
					if (duel is not None) and (duel[9].lower() == "true") and (duel[10].lower() == "true"):
						if duel[1] == user_id:
							if (duel[4] == None):
								bd_function.update("last_ection_time_1", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("attack1", "ноги", "id", duel[0], "Fights")
								user1 = bd_function.select("*", "vk_id", user_id, "Character")
								if (user1[11] <= 0):
									all.send_some_msg(vk_session, user_id,
													  "Твоя энергия на нуле, тебе не хватило сил выставить щит")
									bd_function.update("defend1", "ничего", "id", duel[0], "Fights")
									duel = Fighter.get_duel(user_id)
									if (duel[7] is not None):
										Fighter.check_round(vk_session, duel)
								else:
									all.send_some_msg(vk_session, user_id, "Что защищаешь",
													  keyboard.user_fight_defend_menu())
							elif (duel[6] == None):
								bd_function.update("last_ection_time_1", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("defend1", "ноги", "id", duel[0], "Fights")
								duel = Fighter.get_duel(user_id)
								if (duel[7] is not None):
									Fighter.check_round(vk_session, duel)
							else:
								all.send_some_msg(vk_session, user_id, "Вы уже пробили, ждите соперника")
						elif duel[2] == user_id:
							if (duel[5] == None):
								bd_function.update("last_ection_time_2", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("attack2", "ноги", "id", duel[0], "Fights")
								user1 = bd_function.select("*", "vk_id", user_id, "Character")
								if (user1[11] <= 0):
									all.send_some_msg(vk_session, user_id,
													  "Твоя энергия на нуле, тебе не хватило сил выставить щит")
									bd_function.update("defend2", "ничего", "id", duel[0], "Fights")
									duel = Fighter.get_duel(user_id)
									if (duel[6] is not None):
										Fighter.check_round(vk_session, duel)
								else:
									all.send_some_msg(vk_session, user_id, "Что защищаешь",
													  keyboard.user_fight_defend_menu())
							elif (duel[7] == None):
								bd_function.update("last_ection_time_2", datetime.now(), "id", duel[0], "Fights")
								bd_function.update("defend2", "ноги", "id", duel[0], "Fights")
								duel = Fighter.get_duel(user_id)
								if (duel[6] is not None):
									Fighter.check_round(vk_session, duel)
							else:
								all.send_some_msg(vk_session, user_id, "Вы уже пробили, ждите соперника")
				else:
					all.send_some_msg(vk_session, user_id, f"Вы сейчас не в бою")

	def check_time(vk_session, user_id, event_message):
		if event_message.lower() == 'соперник вышел':
			if all.is_registration(user_id):
				duel = Fighter.get_duel(user_id)
				if duel is not None:
					if duel[9] == "True" and duel[10] == "True":
						who1 = False
						who2 = False
						if duel[6] == None:
							if (datetime.now() - datetime.fromisoformat(
									duel[13])).total_seconds() >= Fighter.time_for_turn_minute * 60:
								who1 = True
						if duel[7] == None:
							if (datetime.now() - datetime.fromisoformat(
									duel[14])).total_seconds() >= Fighter.time_for_turn_minute * 60:
								who2 = True
						user1 = bd_function.select("*", "vk_id", duel[1], "Character")
						user2 = bd_function.select("*", "vk_id", duel[2], "Character")
						if who1 and who2:
							all.send_some_msg(vk_session, duel[1], "Оба соперника просрочили время, бой окончен", keyboard.user_main_menu())
							all.send_some_msg(vk_session, duel[2], "Оба соперника просрочили время, бой окончен", keyboard.user_main_menu())
							if duel[11] is not None:
								all.edit_some_msg(vk_session, duel[11], "Оба соперника просрочили время, бой окончен",
												  duel[12], True)
							all.status_setup(duel[1], "wait")
							all.status_setup(duel[2], "wait")
							bd_function.delete("id", duel[0], "Fights")
						else:
							if who1:
								all.send_some_msg(vk_session, duel[1], f"Твой крысюк просрочил время и проиграл бой", keyboard.user_main_menu())
								all.send_some_msg(vk_session, duel[2], f"{user1[2]} просрочил время, ты выиграл бой", keyboard.user_main_menu())
								bd_function.update("money", user2[7] + Fighter.price_fight * 1.7, "vk_id", user2[1],
												   "Character")
								if duel[11] is not None:
									all.edit_some_msg(vk_session, duel[11],
													  f"{user1[2]} просрочил время, {user2[2]} выиграл бой", duel[12],
													  True)
								all.status_setup(duel[1], "wait")
								all.status_setup(duel[2], "wait")
								bd_function.delete("id", duel[0], "Fights")
							elif who2:
								all.send_some_msg(vk_session, duel[1], f"{user2[2]} просрочил время, ты выиграл бой", keyboard.user_main_menu())
								all.send_some_msg(vk_session, duel[2], f"Твой крысюк просрочил время и проиграл бой", keyboard.user_main_menu())
								bd_function.update("money", user1[7] + Fighter.price_fight * 1.7, "vk_id", user1[1], "Character")
								if duel[11] is not None:
									all.edit_some_msg(vk_session, duel[11],
													  f"{user2[2]} просрочил время, {user1[2]} выиграл бой", duel[12],
													  True)
								all.status_setup(duel[1], "wait")
								all.status_setup(duel[2], "wait")
								bd_function.delete("id", duel[0], "Fights")

					else:
						all.send_some_msg(vk_session, user_id, f"Бой ещё не начался")
				else:
					all.send_some_msg(vk_session, user_id, f"Такого боя не существует")
			else:
				all.send_some_msg(vk_session, user_id, f"У вас еще нет крысюка. Введите начать, чтобы получить его")

	def check_round(vk_session, duel):
		user1 = bd_function.select("*", "vk_id", duel[1], "Character")
		user2 = bd_function.select("*", "vk_id", duel[2], "Character")
		name1 = user1[2]
		name2 = user2[2]
		damage1 = user1[18]
		damage2 = user2[18]
		hp1 = user1[8]
		hp2 = user2[8]
		energy1 = user1[11]
		energy2 = user2[11]

		number_round = bd_function.select("number_round", "id", duel[0], "Fights")[0]
		message = f"{number_round + 1} раунд\n==========================\n"
		damage1_time = damage1
		damage2_time = damage2
		if (duel[4] != duel[7]):
			if duel[4] == "ноги":
				energy2 -= damage1
			if duel[4] == "голову":
				hp2 -= damage1
			if duel[4] == "тело":
				if damage2_time > 1:
					coef = math.floor(damage2_time * Fighter.coef_low_attack)
					if coef < 1:
						coef = 1
					damage2_time -= coef
			message += f"{name1} ударил в {duel[4]} и попал, {name2} защищал {duel[7]}\n"
		else:
			message += f"{name2} защитил {duel[7]} от удара {name1}\n"
		if (duel[5] != duel[6]):
			if duel[5] == "ноги":
				energy1 -= damage2
			if duel[5] == "голову":
				hp1 -= damage2
			if duel[5] == "тело":
				if damage1_time > 1:
					coef = math.floor(damage1_time * Fighter.coef_low_attack)
					if coef < 1:
						coef = 1
					damage1_time -= coef
			message += f"{name2} ударил в {duel[5]} и попал, {name1} защищал {duel[6]}\n"
		else:
			message += f"{name1} защитил {duel[6]} от удара {name2}\n"
		damage1 = damage1_time
		damage2 = damage2_time
		if energy1 < 0:
			energy1 = 0
		if energy1 < 0:
			energy1 = 0
		bd_function.update("health_now", hp1, "vk_id", duel[1], "Character")
		bd_function.update("health_now", hp2, "vk_id", duel[2], "Character")
		bd_function.update("damage_now", damage1, "vk_id", duel[1], "Character")
		bd_function.update("damage_now", damage2, "vk_id", duel[2], "Character")
		bd_function.update("energy_now", energy1, "vk_id", duel[1], "Character")
		bd_function.update("energy_now", energy2, "vk_id", duel[2], "Character")
		message += f"==========================\n" \
				   f"Характеристики {name1}\n" \
				   f"&#128298; Урон: {damage1} / {math.ceil(user1[10] * user1[22])}\n" \
				   f"&#10084; Здоровье: {hp1} / {math.ceil(user1[9] * user1[23])} \n" \
				   f"&#9889; Энергия: {energy1} / {math.ceil(user1[12] * user1[24])} \n" \
				   f"==========================\n" \
				   f"Характеристики {name2}\n" \
				   f"&#128298; Урон: {damage2} / {math.ceil(user2[10] * user2[22])} \n" \
				   f"&#10084; Здоровье: {hp2} / {math.ceil(user2[9] * user2[23])} \n" \
				   f"&#9889; Энергия: {energy2} / {math.ceil(user2[12] * user2[24])} \n"
		if hp1 > 0 and hp2 > 0:
			with sqlite3.connect("database.db") as db:
				cursor = db.cursor()
				cursor.executescript(f"UPDATE Fights SET attack1 = NULL WHERE id ='{duel[0]}'")
				cursor.executescript(f"UPDATE Fights SET attack2 = NULL WHERE id ='{duel[0]}'")
				cursor.executescript(f"UPDATE Fights SET defend1 = NULL WHERE id ='{duel[0]}'")
				cursor.executescript(f"UPDATE Fights SET defend2 = NULL WHERE id ='{duel[0]}'")
			bd_function.update("number_round", duel[3] + 1, "id", duel[0], "Fights")
			if duel[11] is not None:
				all.edit_some_msg(vk_session, duel[11], message, duel[12], True)
			all.send_some_msg(vk_session, duel[1], message)
			all.send_some_msg(vk_session, duel[1], "Куда атакуешь", keyboard.user_fight_attack_menu())
			all.send_some_msg(vk_session, duel[2], message)
			all.send_some_msg(vk_session, duel[2], "Куда атакуешь", keyboard.user_fight_attack_menu())

		elif hp1 <= 0 and hp2 <= 0:
			bd_function.update("health_now", 0, "vk_id", duel[1], "Character")
			bd_function.update("health_now", 0, "vk_id", duel[2], "Character")
			all.status_setup(duel[1], "wait")
			all.status_setup(duel[2], "wait")
			bd_function.delete("id", duel[0], "Fights")
			bd_function.update("money", user1[7] + Fighter.price_fight * 0.8, "vk_id", user1[1], "Character")
			bd_function.update("money", user2[7] + Fighter.price_fight * 0.8, "vk_id", user2[1], "Character")
			message += f"\nМежду {name1} и {name2} случилась ничья"
			if duel[11] is not None:
				all.edit_some_msg(vk_session, duel[11], message, duel[12], True)
			all.send_some_msg(vk_session, duel[1], message, keyboard.user_main_menu())
			all.send_some_msg(vk_session, duel[2], message, keyboard.user_main_menu())

		elif hp1 <= 0 and hp2 > 0:
			bd_function.update("health_now", 0, "vk_id", duel[1], "Character")
			bd_function.update("health_now", hp2, "vk_id", duel[2], "Character")
			bd_function.update("number_lose", user1[25] + 1, "vk_id", duel[1], "Character")
			bd_function.update("number_win", user2[26] + 1, "vk_id", duel[2], "Character")
			all.status_setup(duel[1], "wait")
			all.status_setup(duel[2], "wait")
			bd_function.delete("id", duel[0], "Fights")
			bd_function.update("money", user2[7] + Fighter.price_fight * 1.7, "vk_id", user2[1], "Character")
			message += f"\n{name2} победил!!!"
			if duel[11] is not None:
				all.edit_some_msg(vk_session, duel[11], message, duel[12], True)
			all.send_some_msg(vk_session, duel[1], message, keyboard.user_main_menu())
			all.send_some_msg(vk_session, duel[2], message, keyboard.user_main_menu())

		elif hp1 > 0 and hp2 <= 0:
			bd_function.update("health_now", hp1, "vk_id", duel[1], "Character")
			bd_function.update("health_now", 0, "vk_id", duel[2], "Character")
			bd_function.update("number_lose", user2[25] + 1, "vk_id", duel[2], "Character")
			bd_function.update("number_win", user1[26] + 1, "vk_id", duel[1], "Character")
			all.status_setup(duel[1], "wait")
			all.status_setup(duel[2], "wait")
			bd_function.delete("id", duel[0], "Fights")
			bd_function.update("money", user1[7] + Fighter.price_fight * 1.7, "vk_id", user1[1], "Character")
			message += f"\n{name1} победил!!!"
			if duel[11] is not None:
				all.edit_some_msg(vk_session, duel[11], message, duel[12], True)
			all.send_some_msg(vk_session, duel[1], message, keyboard.user_main_menu())
			all.send_some_msg(vk_session, duel[2], message, keyboard.user_main_menu())
