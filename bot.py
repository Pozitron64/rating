import datetime
import sys
import traceback

from vk_api import VkApi
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType

import handler
import utils
import config

from objects.User import User
import interface

class Vk_bot:


	def __init__(self):
		GROUP_ID = config.group_id_test
		GROUP_TOKEN = config.vkToken_test
		API_VERSION = config.api_version

		self.vk_session = VkApi(token=GROUP_TOKEN, api_version=API_VERSION)
		self.longpoll = VkBotLongPoll(self.vk_session, group_id=GROUP_ID)

	def run(self):
		while (True):
			try:
				for event in self.longpoll.listen():
					if event.type == 'donut_subscription_create':
						user = User(int(event.obj.get("user_id")))
						user.user.premium = "prime"
						user.save()
					if event.type == VkBotEventType.MESSAGE_NEW:
						msg = event.message.get("text")
						user = User(event.message.get("from_id"))
						if event.message.get("from_id") == 232859478:
							utils.send_some_msg(self.vk_session, user.user.vk_id, interface.defoult_interface("Ваш аккаунт забанен за пидорство, если вы хотите его разбанить обращайтесь к админам"), event.chat_id)
							my_fail = open(f"Log/semen_hui.txt", "a")
							print(traceback.format_exc())
							my_fail.write(f"{datetime.datetime.now()} - {msg}\n")
							my_fail.close()
						if "[club217584897|@public217584897] " in msg:
							msg = msg[33:]
						# if "[club216937413|@theratbot] " in msg:
						# 	msg = msg[27:]
						handler.registration(self.vk_session,user,msg,event.chat_id)
						handler.my_rat(self.vk_session,user,msg,event.chat_id)
						handler.my_hole(self.vk_session,user,msg,event.chat_id)
						handler.street(self.vk_session,user,msg,event.chat_id)
						handler.food_serch(self.vk_session,user,msg,event.chat_id)
						handler.casino_menu(self.vk_session,user,msg,event.chat_id)
						handler.blackjeck(self.vk_session,user,msg,event.chat_id)
						handler.bet_change(self.vk_session,user,msg,event.chat_id)
						handler.work(self.vk_session,user,msg,event.chat_id)
						handler.evolve_menu(self.vk_session,user,msg,event.chat_id)
						handler.evolve(self.vk_session,user,msg,event.chat_id)
						handler.inventory(self.vk_session,user,msg,event.chat_id)
						handler.go_fight_with_random(self.vk_session,user,msg,event.chat_id)
						handler.go_fight_with_friend(self.vk_session,user,msg,event.chat_id)
						handler.go_fight_with_mob(self.vk_session, user, msg, event.chat_id)
						handler.roulette(self.vk_session,user,msg,event.chat_id)
						handler.onehand(self.vk_session,user,msg,event.chat_id)
						handler.use(self.vk_session,user,msg,event.chat_id)
						handler.shop(self.vk_session,user,msg,event.chat_id)
						handler.use_points(self.vk_session,user,msg,event.chat_id)
						handler.buy(self.vk_session,user,msg,event.chat_id)
						handler.desagree_fight(self.vk_session,user,msg,event.chat_id)
						handler.name_change(self.vk_session,user,msg,event.chat_id)
						handler.confirm(self.vk_session,user,msg,event.chat_id)
						handler.post_name(self.vk_session,user,msg,event.chat_id)
						handler.agree_fight(self.vk_session,user,msg,event.chat_id)
						handler.kick_fight(self.vk_session,user,msg,event.chat_id)
						handler.cancel_fight(self.vk_session,user,msg,event.chat_id)
						handler.arena(self.vk_session,user,msg,event.chat_id)
						handler.check_time(self.vk_session,user,msg,event.chat_id)
						handler.top(self.vk_session,user,msg,event.chat_id)
						handler.help(self.vk_session,user,msg,event.chat_id)
						handler.dangeon_menu(self.vk_session,user,msg,event.chat_id)
						handler.barber(self.vk_session,user,msg,event.chat_id)
						handler.hair_cut(self.vk_session, user, msg, event.chat_id)
						handler.pve(self.vk_session, user, msg, event.chat_id)
						# handler.marta(self.vk_session, user, msg, event.chat_id)

			except Exception as e:
				if e == "list index out of range":
					continue
				my_fail = open(f"Log/{datetime.datetime.now().date()}.txt", "a")
				print(traceback.format_exc())
				my_fail.write(f"{datetime.datetime.now()} - {e}\n")
				my_fail.close()
				# utils.send_some_msg(self.vk_session, 222429122,
				# 				  interface.defoult_interface(f"Чел там пизда - {e}"), 4)

	
	
