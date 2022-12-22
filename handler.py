import config
import interface

import utils
from model.Fight_model import Fight_model
from objects.BJ import BlackJack
from objects.Fight import Fight
from objects.Work import Work
from objects.Casino import Casino


def my_rat(vk_session, user, event_message, chat_id=None):
		if event_message.lower() in ('мой крысюк', "моя крыса"):
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.rat(user,chat_id),chat_id)	
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)

def my_hole(vk_session, user, event_message, chat_id=None):
		if event_message.lower() == 'моя нора':
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.hole(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


def street(vk_session, user, event_message, chat_id=None):
		if event_message.lower() in ('выйти', 'на улицу'):
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.street(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


def food_serch(vk_session, user, event_message, chat_id=None):
		if event_message.lower() in ('поиск еды'):
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.food_search(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


def casino_menu(vk_session, user, event_message, chat_id=None):
		if event_message.lower() in ('казино'):
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.casino_menu(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


def inventory(vk_session, user, event_message, chat_id=None):
		if event_message.lower() in ('инвентарь'):
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.inventory(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)


def evolve_menu(vk_session, user, event_message, chat_id=None):
		if event_message.lower() in ('пройти эволюцию'):
			try:
				user.not_fight_check()
				user.not_name_change_check()
				utils.send_some_msg(vk_session,user.user.vk_id,interface.evolve_menu(user,chat_id),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)	


def evolve(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('урон'):
		try:
			user.not_fight_check()
			user.not_name_change_check()
			user.damage_evolve()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat_evolve(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('здоровье'):
		try:
			user.not_fight_check()
			user.not_name_change_check()
			user.health_evolve()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat_evolve(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	if event_message.lower() in ('энергия'):
		try:
			user.not_fight_check()
			user.not_name_change_check()
			user.energy_evolve()
			utils.send_some_msg(vk_session,user.user.vk_id,interface.rat_evolve(user,chat_id),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)


def go_fight_with_random(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'бой с рандомным крысюком':
		duel = Fight(user)
		duel.start(user, "real", vk_session)


def go_fight_with_friend(vk_session, user, event_message, chat_id=None):
	msg = event_message.split(" ")
	if len(msg) == 2:
		if msg[0].lower() == 'бой':
			duel = Fight(user)
			user2 = user.get_character_by_name(msg[1])
			duel.start(user, "friendly", vk_session, user2)


def agree_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'согласится':
		duel = Fight(user)
		if duel is not None:
			duel.agree_fight(user, vk_session)
		else:
			utils.send_some_msg(vk_session, user.user.vk_id, interface.error_agree_fight(), chat_id)


def desagree_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() == 'отказаться':
		duel = Fight(user)
		if duel is not None:
			duel.desagree_fight(user, vk_session)
		else:
			utils.send_some_msg(vk_session, user.user.vk_id, interface.error_agree_fight(), chat_id)


def kick_fight(vk_session, user, event_message, chat_id=None):
	if event_message.lower() in ('голову','тело','ноги'):
		duel = Fight(user)
		if duel is not None:
			duel.kick_fight(user, vk_session, event_message.lower())

def roulette(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()


def roulette(vk_session, user, event_message, chat_id=None):
	msg = event_message.lower()
	msg= msg.split()
	if len(msg) == 3:
		if msg[0] in ('рулетка'):
			try:
					casino = Casino(user)
					casino.status_check(user)
					win = casino.roullete(int(msg[1]),msg[2])
					if win[1] > 0:
						utils.send_some_msg(vk_session,user.user.vk_id,interface.win_roullete(user,chat_id,win),chat_id)
					else:
						utils.send_some_msg(vk_session,user.user.vk_id,interface.loss_roullete(user,chat_id,win),chat_id)
			except Exception as exception:
				utils.exceptions(vk_session,user,chat_id,exception)
		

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
	if msg in ('пошарить по мусоркам'):
		try:	
			work = Work(user)
			work.start('work1')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work1_start(user,work,chat_id,),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif msg in ('трудоустройство по специальности'):
		try:	
			work = Work(user)
			work.start('work2')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work2_start(user,work,chat_id,),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif msg in ('кража еды из ресторана'):
		try:	
			work = Work(user)
			work.start('work3')
			utils.send_some_msg(vk_session,user.user.vk_id,interface.work3_start(user,work,chat_id,),chat_id)
		except Exception as exception:
			utils.exceptions(vk_session,user,chat_id,exception)
	elif msg in ('завершить поиски'):
		try:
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

				

