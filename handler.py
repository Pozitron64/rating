import config
import interface

import utils
from model.Fight import Fight
from objects.BJ import BlackJack



def my_rat(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('мой крысюк', "моя крыса"):
		if user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.vk_id,interface.rat(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	


def my_hole(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'моя нора':
		if user.status in ("wait","work"):
				utils.send_some_msg(vk_session,user.vk_id,interface.hole(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	

def street(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('выйти', 'на улицу'):
		if user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.vk_id,interface.street(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)


def food_serch(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('поиск еды'):
		if user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.vk_id,interface.food_search(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	

# def roulette(vk_session, user, event_message, chat_id=None):
# 	msg = event_message.lower()
# 	msg.spit()
# 	if msg[0] in ('Рулетка'):
# 		try:
# 			if user.status in ("wait","work"):
# 				user.play_roullete(msg[1],msg[2])
# 				utils.send_some_msg(vk_session,user.vk_id,interface.roulette(user,chat_id),chat_id)
# 			elif event_message.lower() in ('name_setup'):
# 				utils.send_some_msg(vk_session,user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
# 			elif event_message.lower() in ('fight'):
# 				utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
# 		except:
# 			utils.send_some_msg(vk_session,user.vk_id,interface.roullete_wrong(user,chat_id),chat_id)


def blackjeck(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split()
	# try:
	if len(msg)==3:
		if msg[0]+msg[1] in ('блэкджек','блекджек'):
			bj= BlackJack(user,msg[2])
			if user.user.status in ("wait","work",):
				bj.start()
				if bj.end_game() == "BJ":
					utils.send_some_msg(vk_session,user.vk_id,interface.winbj(user,chat_id),chat_id)
				utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack(user.user,chat_id,bj.bj),chat_id)
			elif event_message.lower() in ('name_setup'):
				utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
			elif event_message.lower() in ('fight'):
				utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	# except:
	# 	utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)

	if msg[0] in ('еще','ещё','еше'):
		if user.user.status in ("wait","work",):
			bj = BlackJack(user)
			bj.player_take_card()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack(user.user,chat_id,bj.bj),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.uservk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)

	if msg[0] in ('пас','стоп','хватит'):
		try:
			if user.user.status in ("wait","work",):
				bj = BlackJack(user)
				if bj.end_game() == "win":
					utils.send_some_msg(vk_session,user.vk_id,interface.win(user,chat_id),chat_id)
				if bj.end_game() == "draw":
					utils.send_some_msg(vk_session,user.vk_id,interface.draw(user,chat_id),chat_id)
				if bj.end_game() == "loss":
					utils.send_some_msg(vk_session,user.vk_id,interface.loss(user,chat_id),chat_id)
			elif event_message.lower() in ('name_setup'):
				utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
			elif event_message.lower() in ('fight'):
				utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
		except:
			pass

