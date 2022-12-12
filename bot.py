import datetime

from vk_api import VkApi
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType

import config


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
					if event.type == VkBotEventType.MESSAGE_NEW:

						pass
			except Exception as e:
				my_fail = open(f"log/{datetime.datetime.now().date()}.txt", "a")
				my_fail.write(f"{datetime.datetime.now()} - {e}\n")
				my_fail.close()
				all.send_some_msg(self.vk_session, 222429122,
								  f"Чел там пизда - {e}", None, 4)
