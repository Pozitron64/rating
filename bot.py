import datetime
import traceback

from vk_api import VkApi
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType

import handler
import config

from objects.User import User

class Vk_bot:

	def __init__(self):
		GROUP_ID = config.group_id
		GROUP_TOKEN = config.vkToken
		API_VERSION = config.api_version

		self.vk_session = VkApi(token=GROUP_TOKEN, api_version=API_VERSION)
		self.longpoll = VkBotLongPoll(self.vk_session, group_id=GROUP_ID)

	async def run(self):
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
							my_fail = open(f"Log/semen_hui.txt", "a")
							print(traceback.format_exc())
							my_fail.write(f"{datetime.datetime.now()} - {msg}\n")
							my_fail.close()
						if "[club217584897|@public217584897] " in msg:
							msg = msg[33:]
						# if "[club216937413|@theratbot] " in msg:
						# 	msg = msg[27:]
						user = User(event.message.get("from_id"))
						await handler.registration(self.vk_session,user,msg,event)
						await handler.my_rat(self.vk_session,user,msg,event.chat_id)
						await handler.my_hole(self.vk_session,user,msg,event.chat_id)
						await handler.street(self.vk_session,user,msg,event.chat_id)
						await handler.food_serch(self.vk_session,user,msg,event.chat_id)
						await handler.casino_menu(self.vk_session,user,msg,event.chat_id)
						await handler.blackjeck(self.vk_session,user,msg,event.chat_id)
						await handler.bet_change(self.vk_session,user,msg,event.chat_id)
						await handler.work(self.vk_session,user,msg,event.chat_id)
						await handler.evolve_menu(self.vk_session,user,msg,event.chat_id)
						await handler.evolve(self.vk_session,user,msg,event.chat_id)
						await handler.inventory(self.vk_session,user,msg,event.chat_id)
						await handler.go_fight_with_random(self.vk_session,user,msg,event.chat_id)
						await handler.go_fight_with_friend(self.vk_session,user,msg,event.chat_id)
						# await handler.go_fight_with_mob(self.vk_session, user, msg, event.chat_id)
						await handler.roulette(self.vk_session,user,msg,event.chat_id)
						await handler.onehand(self.vk_session,user,msg,event.chat_id)
						await handler.use(self.vk_session,user,msg,event.chat_id)
						await handler.shop(self.vk_session,user,msg,event.chat_id)
						await handler.use_points(self.vk_session,user,msg,event.chat_id)
						await handler.buy(self.vk_session,user,msg,event.chat_id)
						await handler.desagree_fight(self.vk_session,user,msg,event.chat_id)
						await handler.name_change(self.vk_session,user,msg,event.chat_id)
						await handler.confirm(self.vk_session,user,msg,event.chat_id)
						await handler.post_name(self.vk_session,user,msg,event.chat_id)
						await handler.agree_fight(self.vk_session,user,msg,event.chat_id)
						await handler.kick_fight(self.vk_session,user,msg,event.chat_id)
						await handler.cancel_fight(self.vk_session,user,msg,event.chat_id)
						await handler.arena(self.vk_session,user,msg,event.chat_id)
						await handler.check_time(self.vk_session,user,msg,event.chat_id)
						await handler.top(self.vk_session,user,msg,event.chat_id)
						await handler.help(self.vk_session,user,msg,event.chat_id)
						await handler.dungeon_menu(self.vk_session,user,msg,event.chat_id)
						await handler.dungeon(self.vk_session,user,msg,event.chat_id)
						await handler.dungeon_stair(self.vk_session,user,msg,event.chat_id)
						await handler.dungeon_shop(self.vk_session,user,msg,event.chat_id)
						await handler.dungeon_bag(self.vk_session,user,msg,event.chat_id)
						await handler.barber(self.vk_session,user,msg,event.chat_id)
						await handler.hair_cut(self.vk_session, user, msg, event.chat_id)
						await handler.settings(self.vk_session, user, msg, event.chat_id)
						await handler.referal(self.vk_session, user, msg, event.chat_id)
						# await handler.isGroup(self.vk_session, user, msg, event.chat_id)
				# 		await handler.pve(self.vk_session, user, msg, event.chat_id)
						# await handler.pve(self.vk_session, user, msg, event.chat_id)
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