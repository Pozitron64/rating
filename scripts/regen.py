from model.Character import Character
from model.ChangableValues_model import ChangableValues_model
from objects.User import User
import math
import time
from model.Dungeon_model import Dungeon_model
from model.Fight_model import Fight_model
from model.Fight_mob_model import Fight_mob_model



def main():



	user = Character().select(Character.vk_id, Character.premium, Character.health_max, Character.energy_max)
	for i in user:
		now = ChangableValues_model().select(ChangableValues_model.vk_id,ChangableValues_model.energy_now,ChangableValues_model.health_now,ChangableValues_model.hp_multiplier,ChangableValues_model.energy_multiplier).where(ChangableValues_model.vk_id == i.vk_id)
		now = now[0]
		# try:
		# 	userr =User(i.vk_id)
		# 	userr.not_fight_check()
		# 	userr.not_dungeon_check()
		# except:
		# 	print('чмо')
		# 	continue
		try:
			Dungeon_model.get_by_id(i.vk_id) 
			continue
		except:
			pass

		try:
			Fight_mob_model.get_by_id(i.vk_id) 
			continue
		except:
			pass

		try:
			Fight_model.get( vk_id1 = i.vk_id)  
			continue
		except:
			pass

		try:
			Fight_model.get( vk_id2 = i.vk_id)  
			continue
		except:
			pass


		regen_value=10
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
	print('vse')

start_time = time.time()
main()
print("--- %s seconds ---" % (time.time() - start_time))