import config
import interface

import utils
from model.Fight_model import Fight_model
from objects.BJ import BlackJack
from objects.Work import Work


def my_rat(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('мой крысюк', "моя крыса"):
		if user.user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	


def my_hole(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'моя нора':
		if user.user.status in ("wait","work"):
				utils.send_some_msg(vk_session,user.user.vk_id,interface.hole(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
	

def street(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('выйти', 'на улицу'):
		if user.user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.street(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)


def food_serch(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('поиск еды'):
		if user.user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.food_search(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)


def casino_menu(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('казино'):
		if user.user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.casino_menu(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)


def evolve_menu(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('казино'):
		if user.user.status in ("wait","work"):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.evolve_menu(user,chat_id),chat_id)
		elif event_message.lower() in ('name_setup'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.name_setup_wrong(user,chat_id),chat_id)
		elif event_message.lower() in ('fight'):
			utils.send_some_msg(vk_session,user.user.vk_id,interface.fight_wrong(user,chat_id),chat_id)
			utils.send_some_msg(vk_session,user.vk_id,interface.fight_wrong(user,chat_id),chat_id)


def go_fight_with_random(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'бой с рандомным крысюком':
		duel = Fight_model.get_fight_by_user_id(user.user.vk_id)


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


def bet_change(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split()
	if len(msg)==2:
		if msg[0] == 'ставка':
			if msg[1] == 'x2':
				user.bet_change(user.user.bet*2)
			elif msg[1] == 'x0.5':
				user.bet_change(user.user.bet//2)
			elif msg[1] == '+1':
				user.bet_change(user.user.bet + 1)
			elif utils.is_int(msg[1]):
				user.bet_change(int(msg[1]))
			utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack_menu(user,chat_id,),chat_id)


def work(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	try:
		if msg in ('пошарить по мусоркам'):
			work = Work(user)
			work.start('work1')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work1_start(user,work,chat_id,),chat_id)
		elif msg in ('трудоустройство по специальности'):
			work = Work(user)
			work.start('work2')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work2_start(user,work,chat_id,),chat_id)
		elif msg in ('кража еды из ресторана'):
			work = Work(user)
			work.start('work3')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work3_start(user,work,chat_id,),chat_id)
		elif msg in ('завершить поиски'):
			work = Work(user)
			payment = work.end()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work_end(user,work,payment,chat_id,),chat_id)
			work.delete_model()
	except Exception as exception:
		utils.exceptions(vk_session,user,chat_id,exception)


def blackjeck(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg = msg.split()
	if len(msg)==3:
		if msg[0]+msg[1] in ('блэкджек','блэкджэк','блекджек','блекджек'):
			try:	
				bj= BlackJack(user,msg[2])
				bj.start()
				if bj.win_chek() == "BJ":
					utils.send_some_msg(vk_session,user.user.vk_id,interface.winbj(user,chat_id,bj),chat_id)
					bj.delete_model()
					return
				utils.send_some_msg(vk_session,user.user.vk_id,interface.blackjack_show(user,chat_id,bj),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


	elif msg[0] in ('еще','ещё','еше'):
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
			if result == "draw":
				utils.send_some_msg(vk_session,user.user.vk_id,interface.draw_blackjack(user,chat_id,bj),chat_id)
			if result == "loss":
				utils.send_some_msg(vk_session,user.user.vk_id,interface.loss_blackjeck(user,chat_id,bj),chat_id)
			bj.delete_model()
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)

				

