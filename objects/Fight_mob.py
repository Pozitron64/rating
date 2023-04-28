import random
import interface
import utils
from model.Fight_mob_model import Fight_mob_model
from Config.config_mob import mobs
from objects.User import User
from objects.Dungeon import Dungeon
import math
import config


class Fight_mob():

	def __init__(self, user):
		try:
			self.fight_mob = self.get_fight_by_user_id(user.user.vk_id)
		except:
			self.fight_mob = None

	def get_fight_by_user_id(self, user_id):
		return Fight_mob_model().get(vk_id=user_id)

	def start(self, user, vk_session, mob):
		if self.fight_mob is None:
			self.status_check_mob_start(user)
			if self.fight_mob is None:
				user.user.status = "fight_mob"
				user.changable_values.damage_now = math.ceil(user.user.damage * user.changable_values.damage_multiplier * (10 - user.changable_values.injury) / 10)
				user.save()
				Fight_mob_model().create(
					vk_id=user.user.vk_id,
					name=mob,
					hp=mobs[mob]["hp"],
					energy=mobs[mob]["energy"],
					damage=mobs[mob]["damage"],
					loot_money=mobs[mob]["loot_money"],
					behaviour=mobs[mob]["behaviour"],
					number_round=1,
					attack_mob="None",
					defend_mob="None",
					attack_player="None",
					defend_player="None"
				)
				self.fight_mob = self.get_fight_by_user_id(user.user.vk_id)
				utils.send_some_msg(vk_session, user.user.vk_id, interface.start_fight_with_mob(user, mob))


	def kick_fight(self, user, vk_session, msg):
		if self.fight_mob.attack_player == "None":
			self.fight_mob.attack_player = msg
			if user.changable_values.energy_now <= 0:
				self.fight_mob.defend_player = "ничего"
				self.fight_mob.save()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.none_defend_fight())
				self.check_round(vk_session)
			else:
				self.fight_mob.save()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.defend_fight())
		elif self.fight_mob.defend_player == "None":
			self.fight_mob.defend_player = msg
			self.fight_mob.save()
			self.check_round(vk_session)
		else:
			self.check_round(vk_session)



	def check_round(self, vk_session):
		user = User(self.fight_mob.vk_id)
		damage_player = user.changable_values.damage_now
		damage_mob = self.fight_mob.damage
		if (self.fight_mob.energy == 0):
			self.fight_mob.defend_mob = "ничего"
		else:
			self.fight_mob.defend_mob = self.behaviour_defend(mobs[self.fight_mob.name]['behaviour'])
		self.fight_mob.attack_mob = self.behaviour_attack(mobs[self.fight_mob.name]['behaviour'])

		message = f"{self.fight_mob.number_round} раунд\n=====================\n"
		if self.fight_mob.defend_mob == "ноги":
			smile2 = "&#128094;"
		if self.fight_mob.defend_mob == "голову":
			smile2 = "&#129301;"
		if self.fight_mob.defend_mob == "тело":
			smile2 = "&#128085;"
		if self.fight_mob.defend_mob == "ничего":
			smile2 = "&#128563;"
		if self.fight_mob.attack_player != self.fight_mob.defend_mob:
			if self.fight_mob.attack_player == "ноги":
				smile1 = "&#128094;"
				self.fight_mob.energy -= user.changable_values.damage_now
			if self.fight_mob.attack_player == "голову":
				smile1 = "&#129301;"
				self.fight_mob.hp -= user.changable_values.damage_now
			if self.fight_mob.attack_player == "тело":
				smile1 = "&#128085;"
				if damage_mob > 1:
					damage_mob -= math.ceil(damage_mob * config.coef_low_attack)
			message += f"{user.user.name} ударил в {self.fight_mob.attack_player}{smile1} и попал, {mobs[self.fight_mob.name]['name']} защищал {self.fight_mob.defend_mob}{smile2}\n"
		else:
			message += f"{mobs[self.fight_mob.name]['name']} защитил {self.fight_mob.defend_mob}{smile2} от удара {user.user.name}\n"

		if self.fight_mob.defend_player == "ноги":
			smile1 = "&#128094;"
		if self.fight_mob.defend_player == "голову" or self.fight_mob.defend_mob == "голова":
			smile1 = "&#129301;"
		if self.fight_mob.defend_player == "тело":
			smile1 = "&#128085;"
		if self.fight_mob.defend_player == "ничего":
			smile1 = "&#128563;"
		if self.fight_mob.attack_mob != self.fight_mob.defend_player:
			if self.fight_mob.attack_mob == "ноги":
				smile2 = "&#128094;"
				user.changable_values.energy_now -= self.fight_mob.damage
			if self.fight_mob.attack_mob == "голову" or self.fight_mob.defend_mob == "голова":
				smile2 = "&#129301;"
				user.changable_values.health_now -= self.fight_mob.damage
			if self.fight_mob.attack_mob == "тело":
				smile2 = "&#128085;"
				if damage_player > 1:
					damage_player -= math.ceil(damage_player * config.coef_low_attack)
			message += f"{mobs[self.fight_mob.name]['name']} ударил в {self.fight_mob.attack_mob}{smile2} и попал, {user.user.name} защищал {self.fight_mob.defend_player}{smile1}\n"
		else:
			message += f"{user.user.name} защитил {self.fight_mob.defend_player}{smile1} от удара {mobs[self.fight_mob.name]['name']}\n"

		self.fight_mob.damage = damage_mob
		user.changable_values.damage_now = damage_player
		if user.changable_values.energy_now < 0:
			user.changable_values.energy_now = 0
		if self.fight_mob.energy < 0:
			self.fight_mob.energy = 0
		user.save()
		self.fight_mob.save()
		message += f'Характеристики {user.user.name}\n' \
				   f'&#128298; Урон: {user.changable_values.damage_now} / {math.ceil(user.user.damage * user.changable_values.damage_multiplier * (10 - user.changable_values.injury) / 10)} \n ' \
				   f'&#10084; Здоровье: {user.changable_values.health_now} / {math.ceil(user.user.health_max * user.changable_values.hp_multiplier * (10 - user.changable_values.injury) / 10)} \n' \
				   f'&#9889; Энергия: {user.changable_values.energy_now} / {math.ceil(user.user.energy_max * user.changable_values.energy_multiplier * (10 - user.changable_values.injury )/ 10)} \n' \
				   f'Характеристики {mobs[self.fight_mob.name]["name"]}\n' \
				   f'&#128298; Урон: {self.fight_mob.damage} / {mobs[self.fight_mob.name]["damage"]} \n' \
				   f'&#10084; Здоровье: {self.fight_mob.hp} / {mobs[self.fight_mob.name]["hp"]} \n' \
				   f'&#9889; Энергия: {self.fight_mob.energy} / {mobs[self.fight_mob.name]["energy"]} \n'
		if user.changable_values.health_now > 0 and self.fight_mob.hp > 0:
			self.fight_mob.attack_mob = "None"
			self.fight_mob.defend_mob = "None"
			self.fight_mob.attack_player = "None"
			self.fight_mob.defend_player = "None"
			self.fight_mob.number_round += 1
			self.fight_mob.save()
			utils.send_some_msg(vk_session, user.user.vk_id, interface.round_fight(message))

		if user.changable_values.health_now <= 0 and self.fight_mob.hp <= 0:
			try:
				user.rat_in_dungeon()
				user.changable_values.health_now = 0
				user.user.status = "wait"
				user.give_bag_money(mobs[self.fight_mob.name]['loot_money'],True)
				user.give_xp(mobs[self.fight_mob.name]['xp'],True)
				if user.changable_values.injury < 9:
					user.changable_values.injury +=1
				user.lvl_check()
				user.save()
				self.delete_model()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface(message))
				utils.send_some_msg(vk_session, user.user.vk_id, interface.dungeon_end_fight(user,mobs[self.fight_mob.name],"draw"))
			except :
				user.changable_values.health_now = 0
				user.user.status = "wait"
				user.give_bag_money(mobs[self.fight_mob.name]['loot_money'],True)
				user.give_xp(mobs[self.fight_mob.name]['xp'],True)
				if user.changable_values.injury < 9:
					user.changable_values.injury +=1
				user.lvl_check()
				user.save()
				self.delete_model()
				message += f"\nМежду {user.user.name} и {mobs[self.fight_mob.name]['name']} случилась ничья"
				utils.send_some_msg(vk_session, user.user.vk_id, interface.dungeon_end_fight(user,mobs[self.fight_mob.name],"draw"))

		if user.changable_values.health_now > 0 and self.fight_mob.hp <= 0:
			message += f"\n{user.user.name} победил!!!"
			try:
				user.rat_in_dungeon()
				user.user.status = "wait"
				dungeon = Dungeon(user, vk_session)
				user.give_bag_money(mobs[self.fight_mob.name]['loot_money'],True)
				user.give_xp(mobs[self.fight_mob.name]['xp'],True)
				user.lvl_check()
				dungeon.save()
				user.save()
				self.delete_model()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface(message))
				utils.send_some_msg(vk_session, user.user.vk_id, interface.dungeon_end_fight(user,mobs[self.fight_mob.name],"win"))
			except :
				user.user.status = "wait"
				user.give_bag_money(mobs[self.fight_mob.name]['loot_money'],True)
				user.give_xp(mobs[self.fight_mob.name]['xp'],True)
				user.lvl_check()
				user.save()
				self.delete_model()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.end_fight(message))
				utils.send_some_msg(vk_session, user.user.vk_id, interface.dungeon_end_fight(user,mobs[self.fight_mob.name],"win"))

		if user.changable_values.health_now <= 0 and self.fight_mob.hp > 0:
			user.changable_values.health_now = 0
			if user.changable_values.injury < 9:
				user.changable_values.injury +=1
			user.user.status = "wait"
			user.save()
			self.delete_model()
			try:
				user.rat_in_dungeon()
				utils.send_some_msg(vk_session, user.user.vk_id, interface.defoult_interface(message))
				utils.send_some_msg(vk_session, user.user.vk_id, interface.dungeon_end_fight(user,mobs[self.fight_mob.name],"loss"))
			except :
				message += f"\n{mobs[self.fight_mob.name]['name']} победил!!!"
				utils.send_some_msg(vk_session, user.user.vk_id, interface.dungeon_end_fight(user,mobs[self.fight_mob.name],"win"))
			


	def behaviour_attack(self, style):
		user = User(self.fight_mob.vk_id)
		if style == "low_insect":
			attack = [1, "голову"]
			if user.changable_values.energy_now > 0:
				attack.append(7)
				attack.append("ноги")
			if user.changable_values.damage_now > 1:
				attack.append(2)
				attack.append("тело")
			return self.random_kick(attack)
		if style == "default":
			if user.changable_values.energy_now > 0:
				if self.fight_mob.damage >= user.changable_values.energy_now:
					attack = [5, "ноги"]
				else:
					attack = [3, "ноги"]
				if self.fight_mob.damage >= user.changable_values.health_now:
					attack.append(7)
					attack.append("голову")
				else:
					attack.append(3)
					attack.append("голову")
				attack.append(math.ceil((user.changable_values.damage_now - 1) / 3))
				attack.append("тело")
			else:
				if self.fight_mob.damage >= user.changable_values.health_now:
					attack = [1, "голову"]
				else:
					attack = [8, "голову"]
					attack.append(math.ceil((user.changable_values.damage_now - 1) / 6))
					attack.append("тело")
			return self.random_kick(attack)
		if style == "chiter":
			if user.changable_values.energy_now > 0:
				if self.fight_mob.damage >= user.changable_values.energy_now:
					attack = [5, "ноги"]
				else:
					attack = [3, "ноги"]
				if self.fight_mob.damage >= user.changable_values.health_now:
					attack.append(7)
					attack.append("голову")
				else:
					attack.append(3)
					attack.append("голову")
				attack.append(math.ceil((user.changable_values.damage_now - 1) / 3))
				attack.append("тело")
			else:
				if self.fight_mob.damage >= user.changable_values.health_now:
					attack = [1, "голову"]
				else:
					attack = [8, "голову"]
					attack.append(math.ceil((user.changable_values.damage_now - 1) / 6))
					attack.append("тело")
			return self.random_kick(attack)

	def behaviour_defend(self, style):
		user = User(self.fight_mob.vk_id)

		if style == "low_insect":
			return self.random_kick([3, "ноги", 3, "голову"])

		if style == "default":
			if self.fight_mob.hp <= user.changable_values.damage_now:
				attack = [1, "голову"]
			else:
				attack = [1, "ноги"]
			# attack.append(math.ceil((user.changable_values.damage_now - 1) / 5))
			# attack.append("тело")
			return self.random_kick(attack)

		if style == "chiter":
			if 6 > random.randrange(1, 10):
				attack = [1, self.fight_mob.attack_player]
			else:
				if self.fight_mob.hp <= user.changable_values.damage_now:
					attack = [9, "голову"]
				else:
					attack = [5, "голову"]
					if self.fight_mob.energy <= user.changable_values.damage_now:
						attack.append(7)
						attack.append("ноги")
					else:
						attack.append(5)
						attack.append("ноги")
				attack.append(math.ceil((user.changable_values.damage_now - 1) / 5))
				attack.append("тело")
			return self.random_kick(attack)

	def random_kick(self, data):
		i = 0
		sum = 0
		while (i < len(data)):
			sum += data[i]
			i += 2
		ra = random.random() * sum
		i = 1
		sum = 0
		while (i <= len(data)):
			sum += data[i-1]
			if ra < sum:
				return data[i]
			i += 2
		return data[1]


	def status_check_mob_start(self, user):
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('fight'):
			raise Exception('крыса уже сражается')
		if user.user.status in ('fight_mob'):
			raise Exception('крыса уже сражается')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')

	def delete_model(self):
		self.fight_mob.delete_instance()