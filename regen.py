from model.Character import Character
from model.ChangableValues_model import ChangableValues_model
import math


def main():
	regen_value=10

	user = Character().select(Character.vk_id, Character.premium, Character.health_max, Character.energy_max)
	for i in user:
# 		print(i.vk_id , i.premium , i.health_max)
		now = ChangableValues_model().select(ChangableValues_model.vk_id,ChangableValues_model.energy_now,ChangableValues_model.health_now,ChangableValues_model.hp_multiplier,ChangableValues_model.energy_multiplier).where(ChangableValues_model.vk_id == i.vk_id)
		now = now[0]
# 		print(now.health_now)

		# проверка на премиум
		if i.premium in ("prime","admin"):
			regen_value=5
		
		# реген хп
		if now.health_now < math.ceil(i.health_max*now.hp_multiplier):
				if now.health_now + math.ceil(i.health_max*now.hp_multiplier / regen_value) < math.ceil(i.health_max*now.hp_multiplier):
						now.health_now += math.ceil(i.health_max*now.hp_multiplier / regen_value)
				else:
						now.health_now = math.ceil(i.health_max*now.hp_multiplier)

		# реген энергии
		if now.energy_now < math.ceil(i.energy_max*now.energy_multiplier):
				if now.energy_now + math.ceil(i.energy_max*now.energy_multiplier / regen_value) < math.ceil(i.energy_max*now.energy_multiplier):
						now.energy_now += math.ceil(i.energy_max*now.energy_multiplier / regen_value)
				else:
						now.energy_now = math.ceil(i.energy_max*now.energy_multiplier)
		
		now.save()
	

main()