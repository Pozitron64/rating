import config
import interface

import utils
from model.Fight import Fight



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
	if event_message.lower() in ('выйти', 'на улицу'):
		if user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.vk_id,interface.food_search(user,chat_id),chat_id)
	elif event_message.lower() in ('name_setup'):
		utils.send_some_msg(vk_session,user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
	elif event_message.lower() in ('fight'):
		utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	



