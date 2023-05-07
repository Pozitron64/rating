import config
import interface
from random import choice
from foto import config_foto
import utils
from model.Fight_model import Fight_model
from objects.BJ import BlackJack
from objects.Fight import Fight
from objects.User import User
from objects.Work import Work
from objects.Casino import Casino
from objects.Dungeon import Dungeon
from model.Character import Character
from objects.Check_rose import Check_rose
from objects.Fight_mob import Fight_mob
from objects.Shop import Shop
import asyncio
import requests


async def my_rat(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('мой крысюк', "моя крыса", 'мой крыс'):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat(user,chat_id,vk_session),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def arena(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'арена':
		try:
			user.not_dungeon_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.arena(),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def my_hole(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'моя нора':
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.hole(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


# async def pve(vk_session, user, event_message, chat_id=None):
# 	if event_message.lower() == 'бой с монстром':
# 		try:
# 			user.not_dungeon_check()
# 			user.not_registration_check()
# 			user.not_fight_check()
# 			user.not_name_change_check()
# 			utils.send_some_msg(vk_session,user.user.vk_id,interface.pve(),chat_id)
# 		except Exception as exception:
# 			utils.exceptions(vk_session,user,chat_id,exception)


async def barber(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('цирюльник',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.barber(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def hair_cut(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ("короткие усы","длинные усы","средние усы","изменить внешность полностью"):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			if (event_message.lower() == "короткие усы"):
				user.appearance.musket = "короткие усы"
			if (event_message.lower() == "длинные усы"):
				user.appearance.musket = "длинные усы"
			if (event_message.lower() == "средние усы"):
				user.appearance.musket = "средние усы"
			if (event_message.lower() == "изменить внешность полностью"):
				user.appearance.body = f"{choice(config_foto.list_body)}"
				user.appearance.ears = f"{choice(config_foto.list_ears)}"
				user.appearance.mouth = f"{choice(config_foto.list_mouth)}"
				user.appearance.musket = f"{choice(config_foto.list_musket)}"
				user.appearance.tale = f"{choice(config_foto.list_tale)}"
				user.appearance.eyes = f"{choice(config_foto.list_eyes)}"
			user.appearance.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.res_after_barber(user,chat_id,vk_session),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def street(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('выйти', 'на улицу'):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.street(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def help(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('помощь', 'крысабот помощь'):
		try:
			utils.send_some_msg(vk_session,user.user.vk_id,interface.help(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def food_serch(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('поиск еды',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.food_search(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def casino_menu(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('казино',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.casino_menu(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def inventory(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('инвентарь',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.inventory(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def settings(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('настройки⚙',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.settings(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def referal(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('реферальная ссылка',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.referal(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def shop(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('магазин',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.shop(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def buy(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg =msg.split()
	if msg[0] in ('купить',):
		if len(msg) == 2:
			if msg[1] in ('аптечку',):
				try:
					cost = 200
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_name_change_check()
					user.not_fight_check()
					user.take_money(cost)
					user.inventory.kit+=1
					user.save()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.buy(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
			elif msg[1] in ('энергетик',):
				try:
					cost = 150
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_name_change_check()
					user.not_fight_check()
					user.take_money(cost)
					user.inventory.energetics+=1
					user.save()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.buy(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
			elif msg[1] in ('пиво',):
				try:
					cost = 500 + (100 * user.user.lvl-1)
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_name_change_check()
					user.not_fight_check()
					user.take_money(cost)
					user.inventory.beer+=1
					user.save()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.buy(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
		elif len(msg) == 3:
			if msg[1]+msg[2] in ('каменьэволюции',):
				try:
					cost = 3000
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_name_change_check()
					user.not_fight_check()
					user.take_money(cost)
					user.inventory.evolve_stone+=1
					user.save()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.buy(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
			if msg[1]+msg[2] in ('зельеочищения',):
				try:
					cost = 200 * user.checks.count_evolve_stone
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_name_change_check()
					user.not_fight_check()
					user.take_money(cost)
					user.inventory.purification_potion+=1
					user.save()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.buy(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)


async def registration(vk_session, user, event_message, event):
	if event_message.lower() in ('начать',):
		try:
			user.registration()
			rtu = event.obj.message.get("ref_source")
			if (rtu != None) and (rtu != user.user.vk_id):
				user.user.parent_id = int(rtu)
				user_parent = User(int(rtu))
				user_parent.give_money(10)
				user.give_money(100)
				user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_change(user,event.chat_id),event.chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,event.chat_id,exception)


async def name_change(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('сменить имя','изменить имя','поменять имя'):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_work_check()
			user.not_name_change_check()
			user.user.status = 'name_setup'
			user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_change(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def post_name(vk_session, user, event_message, chat_id=None):
	if event_message.lower() not in ('начать','принять','отменить','сменить имя','изменить имя','поменять имя'):
		try:
			user.name_setup(event_message)
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_confirm(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def confirm(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('принять',):
		try:
			if user.user.status == 'name_confirm':
				user.user.name=user.user.required
				user.user.status = 'wait'
				user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_accept(user,user.user.required,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('отменить',):
		try:
			if user.user.status == 'name_confirm':
				user.user.name=user.user.required
				user.user.status = 'name_setup'
				user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_change(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def use_points(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	if msg in ('+2 энергии',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_name_change_check()
			user.not_fight_check()
			user.take_points()
			user.user.energy_max +=2
			user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.increace_complite(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if msg in ('+1 атака',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_name_change_check()
			user.not_fight_check()
			user.take_points()
			user.user.damage +=1
			user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.increace_complite(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if msg in ('+3 хп',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_name_change_check()
			user.not_fight_check()
			user.take_points()
			user.user.health_max +=3
			user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.increace_complite(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if msg in ('сбросить характеристики',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_name_change_check()
			user.not_fight_check()
			user.reset_points()
			user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def use(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg =msg.split()
	if msg[0] in ('использовать',):
		if len(msg)==2:
			if msg[1] in ('аптечку',):
				try:
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_fight_check()
					user.not_name_change_check()
					user.take_kit()
					user.hp_regen()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.health_restored(user,chat_id),chat_id)
				except Exception as exception:
					if "крыса в подземелье" in exception.args:
						try:
							user.rat_in_dungeon()
							user.not_registration_check()
							user.not_fight_check()
							user.not_name_change_check()
							user.take_bag_kit()
							user.hp_regen()
							utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag2(user,chat_id),chat_id)
						except Exception as exception:
							utils.exceptions(vk_session,user,chat_id,exception)
					else:
						utils.exceptions(vk_session,user,chat_id,exception)
			elif msg[1] in ('энергетик',):
				try:
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_fight_check()
					user.not_name_change_check()
					user.take_energetics()
					user.energy_regen()
					utils.send_some_msg(vk_session,user.user.vk_id,interface. energy_restored(user,chat_id),chat_id)
				except Exception as exception:
					if "крыса в подземелье" in exception.args:
						try:
							user.rat_in_dungeon()
							user.not_registration_check()
							user.not_fight_check()
							user.not_name_change_check()
							user.take_bag_energetik()
							user.energy_regen()
							utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag2(user,chat_id),chat_id)
						except Exception as exception:
							utils.exceptions(vk_session,user,chat_id,exception)
					else:
						utils.exceptions(vk_session,user,chat_id,exception)
			elif msg[1] in ('пиво',):
				try:
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_fight_check()
					user.not_name_change_check()
					user.take_beer()
					user.reset_points()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.reset_points(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
		elif len(msg)==3:
			if msg[1]+msg[2] in ('зельеочищения',):
				try:
					user.not_dungeon_check()
					user.not_registration_check()
					user.not_fight_check()
					user.not_name_change_check()
					user.take_purification_potion()
					user.reset_evolve()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.reset_evolve(user,chat_id),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)


async def evolve_menu(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('пройти эволюцию',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.evolve_menu(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def evolve(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('урон',):
		try:
			user.not_in_check('registration','dungeon','fight','name_change')
			# user.not_dungeon_check()
			# user.not_registration_check()
			# user.not_fight_check()
			# user.not_name_change_check()
			user.evolve('damage')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat_evolve(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('здоровье',):
		try:
			user.not_in_check('registration','dungeon','fight','name_change')
			# user.not_dungeon_check()
			# user.not_registration_check()
			# user.not_fight_check()
			# user.not_name_change_check()
			user.evolve('health')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat_evolve(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('энергия',):
		try:
			user.not_in_check('registration','dungeon','fight','name_change')
			# user.not_dungeon_check()
			# user.not_registration_check()
			# user.not_fight_check()
			# user.not_name_change_check()
			user.evolve('energy')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat_evolve(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def go_fight_with_random(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'бой со случайным противником':
		try:
			duel = Fight(user)
			duel.start(user, "real", vk_session, None, chat_id)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def go_fight_with_friend(vk_session, user, event_message, chat_id=None):
	msg = event_message.split(" ")
	if len(msg) == 2:
		if msg[0].lower() == 'бой':
			try:
				if user.user.name == msg[1]:
					utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface("Нельзя драться с самим собой)"), chat_id)
					return
				duel = Fight(user)
				user2 = user.get_character_by_name(msg[1])
				duel.start(user, "friendly", vk_session, user2, chat_id)
			except Exception as exception:
				utils.exceptions(vk_session, user, chat_id, exception)


async def isGroup(vk_session, user, event_message, chat_id=None):
	response = requests.post(f'https://api.vk.com/method/groups.isMember?access_token={config.vkToken}&group_id={config.group_id}&user_id={user.user.vk_id}&v=5.131&extended=0')
	otvet = response.text
	prom = otvet.response
	utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface({prom}), chat_id)


# async def go_fight_with_mob(vk_session, user, event_message, chat_id=None):
# 	msg = event_message.lower().split(" ")
# 	if len(msg) >= 3:
# 		if msg[0] + msg[1] == 'сразитьсяс':
# 			try:
# 				if msg[2] == 'тараканом':
# 					fight = Fight_mob(user)
# 					fight.start(user, vk_session, "tarakan")
# 				if msg[2] == 'крысой':
# 					fight = Fight_mob(user)
# 					fight.start(user, vk_session, "rat")
# 				if msg[2] == 'зомби':
# 					fight = Fight_mob(user)
# 					fight.start(user, vk_session, "zombi")
# 			except Exception as exception:
# 				utils.exceptions(vk_session, user, chat_id, exception)


async def top(vk_session, char, event_message, chat_id=None):
	msg = event_message.split(" ")
	if len(msg) == 2:
		if msg[0].lower() == 'топ':
			if msg[1] == ("хавчик"):
				otvet = f"Самые богатые крысы:\n"
				users = Character().select(Character.vk_id, Character.money, Character.name).order_by(Character.money.desc()).limit(5)
				schet = 1
				for user in users:
					otvet += f"{schet}. [id{user.vk_id}|{user.name}], {user.money} &#129472;\n"
					schet += 1
				utils.send_some_msg(vk_session, char.user.vk_id, interface.defoult_interface(otvet), chat_id)
			elif msg[1] in ("победы", "побед"):
				otvet = f"Топ по победам:\n"
				users = Character().select(Character.vk_id, Character.number_win, Character.name).where(Character.vk_id > 0, Character.number_win > 0).order_by(Character.number_win.desc()).limit(16)
				schet = 1
				for user in users:
					otvet += f"{schet}. [id{user.vk_id}|{user.name}], {user.number_win} &#9996;\n"
					schet += 1
				utils.send_some_msg(vk_session, char.user.vk_id, interface.defoult_interface(otvet), chat_id)
			elif msg[1] == ("уровень"):
				otvet = f"Топ по уровню:\n"
				users = Character().select(Character.vk_id, Character.lvl, Character.name).order_by(Character.lvl.desc()).limit(5)
				schet = 1
				for user in users:
					otvet += f"{schet}. [id{user.vk_id}|{user.name}], {user.lvl} &#11088;\n"
					schet += 1
				utils.send_some_msg(vk_session, char.user.vk_id, interface.defoult_interface(otvet), chat_id)
			# elif msg[1] in ("розы", "роза", "роз", "цветы", "цветок"):
			# 	otvet = f"Топ по количеству роз:\n"
			# 	users = Character().select(Character.vk_id, Character.number_rose, Character.name).where(Character.vk_id > 0, Character.number_rose > 0).order_by(Character.number_rose.desc()).limit(5)
			# 	schet = 1
			# 	for user in users:
			# 		if user.vk_id > 0:
			# 			otvet += f"{schet}. [id{user.vk_id}|{user.name}], {user.number_rose} 🌹\n"
			# 			schet += 1
			# 	utils.send_some_msg(vk_session, char.user.vk_id, interface.defoult_interface(otvet), chat_id)
			else:
				utils.send_some_msg(vk_session, char.user.vk_id, interface.defoult_interface(f"Топа {msg[1]} пока нет"), chat_id)


async def check_time(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'соперник вышел':
		try:
			duel = Fight(user)
			if duel is not None:
				duel.check_time(user, vk_session)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def agree_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'согласиться':
		try:
			duel = Fight(user)
			if duel.fight is not None:
				duel.agree_fight(user, vk_session)
			else:
				utils.send_some_msg(vk_session, user.user.vk_id, interface.error_agree_fight(), chat_id)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


# async def start_fight_with_mob(vk_session, user, event_message, chat_id=None):



async def desagree_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'отказаться':
		try:
			duel = Fight(user)
			if duel is not None:
				duel.desagree_fight(user, vk_session)
			else:
				utils.send_some_msg(vk_session, user.user.vk_id, interface.error_agree_fight(), chat_id)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def cancel_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'отменить бой':
		try:
			duel = Fight(user)
			if duel is not None:
				duel.cancel_fight(user, vk_session)
			else:
				utils.send_some_msg(vk_session, user.user.vk_id, interface.error_agree_fight(), chat_id)
		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def kick_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('голову','тело','ноги','голова'):
		try:
			if event_message == 'голова':
				event_message = 'голову'
			duel = Fight(user)
			fight = Fight_mob(user)
			if fight.fight_mob is not None:
				fight.kick_fight(user, vk_session, event_message.lower())
			elif duel.fight is not None:
				duel.kick_fight(user, vk_session, event_message.lower())

		except Exception as exception:
			utils.exceptions(vk_session, user, chat_id, exception)


async def roulette(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg= msg.split()
	if msg[0] in ('рулетка',):
		if len(msg) == 3:
				try:
					casino = Casino(user)
					casino.status_check(user)
					win = casino.roulette(int(msg[1]),msg[2])
					if win[1] > 0:
						utils.send_some_msg(vk_session,user.user.vk_id,interface.win_roulette(user,chat_id,win),chat_id)
					else:
						utils.send_some_msg(vk_session,user.user.vk_id,interface.loss_roulette(user,chat_id,win),chat_id)
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
		elif len(msg) ==1:
			try:
				user.not_dungeon_check()
				user.not_registration_check()
				user.not_fight_check()
				user.not_name_change_check()
				user.user.From = "roulette"
				user.save()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.roulette_menu(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


async def onehand(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg= msg.split()
	if msg[0] in ('однорукий',):
		if len(msg) == 2:
			try:
				casino = Casino(user)
				casino.status_check(user)
				win = casino.slot(int(msg[1]))
				if win[1] > 0:
					utils.send_some_msg(vk_session,user.user.vk_id,interface.win_onehand(user,chat_id,win),chat_id)
				else:
					utils.send_some_msg(vk_session,user.user.vk_id,interface.loss_onehand(user,chat_id,win),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)
	elif msg[0] in ('слоты',):
		try:
			user.not_dungeon_check()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.user.From = "onehand"
			user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.onehand_menu(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def bet_change(vk_session, user, event_message, chat_id=None):
		msg = event_message.lower()
		msg = msg.split()
		if len(msg)==2:
			if msg[0] == 'ставка':
				user.not_dungeon_check()
				user.not_registration_check()
				user.not_fight_check()
				user.not_name_change_check()
				if msg[1] == 'x2':
					user.bet_change(user.user.bet*2)
				elif msg[1] == 'x0.5':
					user.bet_change(user.user.bet//2)
				elif msg[1] == '+1':
					user.bet_change(user.user.bet + 1)
				elif utils.is_int(msg[1]):
					user.bet_change(int(msg[1]))
				if user.user.From in('blackjack',):
					utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack_menu(user,chat_id,),chat_id)
				elif user.user.From in('roulette',):
					utils.send_some_msg(vk_session,user.user.vk_id,interface.roulette_menu(user,chat_id,),chat_id)
				elif user.user.From in('onehand',):
					utils.send_some_msg(vk_session,user.user.vk_id,interface.onehand_menu(user,chat_id,),chat_id)


async def work(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	if msg in ('пошарить по мусоркам',):
		try:	
			work = Work(user)
			work.start('work1')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work1_start(user,work,chat_id,),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif msg in ('трудоустройство по специальности',):
		try:	
			work = Work(user)
			work.start('work2')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work2_start(user,work,chat_id,),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif msg in ('кража еды из ресторана',):
		try:	
			work = Work(user)
			work.start('work3')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work3_start(user,work,chat_id,),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif msg in ('завершить поиски',):
		try:
			work = Work(user)
			payment,exp = work.end()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work_end(user,work,payment,exp,chat_id,),chat_id)
			if user.lvl_check()[0] == True:
				utils.send_some_msg(vk_session,user.user.vk_id,interface.lvl_up(user,chat_id,),chat_id)
			work.delete_model()
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def blackjeck(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split()
	if len(msg)==3:
		if msg[0]+msg[1] in ('блэкджек','блэкджэк','блекджек','блекджек'):
			try:	
				bj= BlackJack(user,int(msg[2]))
				bj.start()
				if bj.win_chek() == "BJ":
					bj.end_game()
					utils.send_some_msg(vk_session,user.user.vk_id,interface.winbj(user,chat_id,bj),chat_id)
					bj.delete_model()
					return
				utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack_show(user,chat_id,bj),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)
	elif len(msg)==2:
		if msg[0]+msg[1] in ('блэкджек','блэкджэк','блекджек','блекджек'):
			try:
				user.not_dungeon_check()
				user.not_fight_check()
				user.not_name_change_check()
				user.user.From = "blackjack"
				user.save()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack_menu(user,chat_id),chat_id)
			except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)
	elif len(msg)==1:
		if msg[0] in ('еще','ещё','еше'):
			try:
				bj = BlackJack(user)
				bj.player_take_card()
				if not bj.bust_check():
					utils.send_some_msg(vk_session,user.user.vk_id,interface.loss_blackjeck(user,chat_id,bj),chat_id)
					bj.delete_model()
					return				
				utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack_show(user,chat_id,bj),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)

		elif msg[0] in ('пас','стоп','хватит'):
				try:
					bj = BlackJack(user)
					result= bj.end_game()
					if result == "win":
						utils.send_some_msg(vk_session,user.user.vk_id,interface.win_blackjack(user,chat_id,bj),chat_id)
					elif result == "draw":
						utils.send_some_msg(vk_session,user.user.vk_id,interface.draw_blackjack(user,chat_id,bj),chat_id)
					elif result == "loss":
						utils.send_some_msg(vk_session,user.user.vk_id,interface.loss_blackjeck(user,chat_id,bj),chat_id)
					bj.delete_model()
				except Exception as exception:
					utils.exceptions(vk_session,user,chat_id,exception)

	
async def dungeon_menu(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('в канализацию',):
		try:
			# user.not_
			# user.not_dungeon_check()
			# user.not_registration_check()
			# user.not_fight_check()
			# user.not_name_change_check()
			user.not_in_check('registration','dungeon','fight','name_change')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_prepare(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

	if event_message.lower() in ('в путь',):
		try:
			# user.not_dungeon_check()
			# user.not_registration_check()
			# user.not_fight_check()
			# user.not_name_change_check()
			user.not_in_check('registration','dungeon','fight','name_change')
			dungeon =Dungeon(user,vk_session)
			dungeon.start()
			dungeon.Dungeon_model.started = 1
			dungeon.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_menu(user,dungeon,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

	# if event_message.lower() in ('отменить поход',):
	# 	try:
	# 		user.not_registration_check()
	# 		user.not_fight_check()
	# 		user.not_name_change_check()
	# 		utils.send_some_msg(vk_session,user.user.vk_id,interface.street(user,chat_id),chat_id)
	# 	except Exception as exception:
	# 		utils.exceptions(vk_session,user,chat_id,exception)

	if event_message.lower() in ('собрать сумку',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user, chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

	if event_message.lower() in ('сумка собрана',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_prepare(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('выше',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.dungeon_lvl_change('down')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_prepare(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('ниже',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.dungeon_lvl_change('up')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_prepare(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def dungeon_bag(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('+1 энергетик',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.add_item_to_bag('energetik')
			# user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('+1 аптечка',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.add_item_to_bag('kit')
			# user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('+100 хавчика',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.add_item_to_bag('money')
			# user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('-1 энергетик',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.remove_item_from_bag('energetik')
			# user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('-1 аптечка',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.remove_item_from_bag('kit')
			# user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('-100 хавчика',):
		try:
			# user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			user.remove_item_from_bag('money')
			# user.save()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


	
async def dungeon(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('налево','направо','прямо'):
		msg = event_message.lower()
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			if msg =='прямо':
				room = dungeon.search(dungeon.room.id_message_now)
			elif msg =='налево':
				room = dungeon.search(dungeon.room.id_message_left)
			elif msg =='направо':
				room = dungeon.search(dungeon.room.id_message_right)

			if room[0] == 'treasure':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_treasure(user,dungeon,chat_id,room[1],room[2],room[3]),chat_id)
			if room[0] == 'regeneration':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_regeneration(user,dungeon,chat_id),chat_id)
			if room[0] == 'stairs':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_stair(user,dungeon,chat_id),chat_id)
			if room[0] == 'shop':
				shop = Shop(user,dungeon)
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_shop_first(user,dungeon,shop,chat_id),chat_id)
			if room[0] == 'mob':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_mob(user,dungeon,chat_id),chat_id)
				fight = Fight_mob(user)
				fight.start(user,vk_session,room[1])
			if room[0] == 'trap':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_trap(user,dungeon,chat_id),chat_id)
			if room[0] == 'neitral':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_neitral(user,dungeon,chat_id),chat_id)
			if room[0] == 'event':
				utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_menu(user,dungeon,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

	elif event_message.lower() in ('продолжить'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			dungeon.next_room()
			shop =Shop(user,dungeon)
			shop.end()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_menu(user,dungeon,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception,dungeon)

	elif event_message.lower() in ('выход'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			money = dungeon.exit()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_exit(user,dungeon,money,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

	elif event_message.lower() in ('сумка'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_bag2(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

	elif event_message.lower() in ('убрать сумку'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_menu(user,dungeon,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def dungeon_stair(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('вниз'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			dungeon.go_down()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_menu(user,dungeon,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('вверх'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			dungeon.go_up()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_menu(user,dungeon,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


async def dungeon_shop(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('товар 1'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			shop = Shop(user,dungeon)
			shop.buy_product1()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_shop(user,dungeon,shop,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('товар 2'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			shop = Shop(user,dungeon)
			shop.buy_product2()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_shop(user,dungeon,shop,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif event_message.lower() in ('товар 3'):
		try:
			user.rat_in_dungeon()
			user.not_registration_check()
			user.not_fight_check()
			user.not_name_change_check()
			dungeon =Dungeon(user,vk_session)
			shop = Shop(user,dungeon)
			shop.buy_product3()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.dungeon_shop(user,dungeon,shop,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
			

async def marta(vk_session, user, event_message, chat_id=None):
	try:
		msg = event_message.lower()
		msg = msg.split()
		if len(msg) == 3:
			if msg[0]+msg[1] == "подаритьрозу":
				friend_user = user.get_character_by_name(msg[2])
				if user.user.name == friend_user.user.name:
					utils.send_some_msg(vk_session, user.user.vk_id,
										interface.defoult_interface(f"Ты не можешь дарить самому себе"),
										chat_id)
					raise Exception
				check_rose = Check_rose(user.user.vk_id, friend_user.user.vk_id)
				if check_rose.check_rose != "0":
					utils.send_some_msg(vk_session, user.user.vk_id,
										interface.defoult_interface(f"Ты уже дарил {friend_user.user.name} цветок"),
										chat_id)
					raise Exception
				friend_user.appearance.weapons = "роза"
				friend_user.user.number_rose += 1
				friend_user.user.save()
				friend_user.appearance.save()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface(f"Ты подарил цветок {friend_user.user.name}"), chat_id)
				utils.send_some_msg(vk_session, friend_user.user.vk_id, interface.defoult_interface(f"{user.user.name} подарил тебе цветок"))
	except Exception as exception:
		utils.exceptions(vk_session, user, chat_id, exception)
