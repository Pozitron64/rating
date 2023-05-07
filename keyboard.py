from vk_api.keyboard import VkKeyboard, VkKeyboardColor


# USER BLYAT]


def user_main_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	# keyboard.add_button(label="Кланы", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Поиск еды", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Казино", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Магазин", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Арена", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Цирюльник", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="В канализацию", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_dungeon_menu(checked, hp):
	keyboard = VkKeyboard(one_time=False, inline=False)
	if hp > 0:
		keyboard.add_button(label="Налево", color=VkKeyboardColor.POSITIVE)
		keyboard.add_button(label="Прямо", color=VkKeyboardColor.POSITIVE)
		keyboard.add_button(label="Направо", color=VkKeyboardColor.POSITIVE)
		keyboard.add_line()
	keyboard.add_button(label="Выход", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="Сумка", color=VkKeyboardColor.POSITIVE)
	return keyboard


def user_dungeon_enter():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="В путь", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Выше", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Ниже", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Собрать сумку", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.PRIMARY)
	
	return keyboard


def user_dungeon_bag():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="+1 аптечка", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="-1 аптечка", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="+1 энергетик", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="-1 энергетик", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="+100 хавчика", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="-100 хавчика", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Сумка собрана", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_dungeon_bag2():
	keyboard = VkKeyboard(inline=False)
	keyboard.add_button(label="Использовать аптечку", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Использовать энергетик", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Убрать сумку", color=VkKeyboardColor.SECONDARY)
	return keyboard


def opponent_out():
	keyboard = VkKeyboard(inline=False)
	keyboard.add_button(label="Соперник вышел", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_dungeon_continue():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Продолжить", color=VkKeyboardColor.POSITIVE)
	return keyboard


def user_dungeon_stairs(user):
	keyboard = VkKeyboard(one_time=False, inline=False)
	if user.changable_values.dungeon_lvl_now >1:
		keyboard.add_button(label="Вверх", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Продолжить", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Вниз", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Выход", color=VkKeyboardColor.PRIMARY)

	return keyboard


def user_dungeon_shop():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label=f"Товар 1", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Товар 2", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Товар 3", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Продолжить", color=VkKeyboardColor.POSITIVE)

	return keyboard


def user_dungeon_mob():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Продолжить", color=VkKeyboardColor.PRIMARY)
	return keyboard


def barber_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Длинные усы", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Короткие усы", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Средние усы", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Изменить внешность полностью", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_start():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Начать", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_shop_menu():
	keyboard = VkKeyboard(inline=False)
	keyboard.add_button(label="Купить аптечку", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_line()
	keyboard.add_button(label="Купить энергетик", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_inventory_menu():
	keyboard = VkKeyboard(inline=False)
	keyboard.add_button(label="Использовать аптечку", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Использовать энергетик", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_clan_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Создать клан", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Вступить в клан", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Мой клан", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Выйти", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_my_rat_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Моя крыса", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Инвентарь", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Настройки⚙", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_settings_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Реферальная ссылка", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_taverna_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Пошарить по мусоркам", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Трудоустройство по специальности", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Кража еды из ресторана", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Завершить поиски", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_work_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Завершить поиски", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_rat_modify_menu(user):
	keyboard = VkKeyboard(one_time=False, inline=False)
	if user.user.points > 0:
		keyboard.add_button(label="+3 хп",
							color=VkKeyboardColor.POSITIVE)
		keyboard.add_button(label="+1 атака",
							color=VkKeyboardColor.POSITIVE)
		keyboard.add_button(label="+2 энергии",
							color=VkKeyboardColor.POSITIVE)
		keyboard.add_line()
	keyboard.add_button(label="Пройти эволюцию",
						color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_fight_attack_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Голову", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_button(label="Тело", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_button(label="Ноги", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_fight_defend_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Голову", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Тело", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Ноги", color=VkKeyboardColor.PRIMARY)
	return keyboard


def user_check_fight_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Согласиться", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="Отказаться", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_confirm_meny():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Принять", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="Отменить", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def cancel_fight():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Отменить бой", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def arena():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Бой со случайным противником", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	# keyboard.add_button(label="Бой с монстром", color=VkKeyboardColor.POSITIVE)
	# keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def pve():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Сразиться с тараканом", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Сразиться с крысой", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Сразиться с зомби", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Арена", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def casino():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label="Рулетка", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Блэк джек", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Слоты", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.PRIMARY)
	return keyboard


def roulette(bet):
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label=f"Рулетка {bet} черное", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label=f"Рулетка {bet} красное", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_line()
	keyboard.add_button(label=f"Рулетка {bet} зеленое", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label=f"Рулетка {bet} четное", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label=f"Рулетка {bet} нечетное", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_line()
	keyboard.add_button(label=f"Ставка x2", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label=f"Ставка +1", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label=f"Ставка x0.5", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Казино", color=VkKeyboardColor.NEGATIVE)

	return keyboard


def black_jack_start(bet):
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label=f"Блэк джек {bet}", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Ставка x2", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label=f"Ставка +1", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label=f"Ставка x0.5", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Казино", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def black_jack_play():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label=f"еще", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label=f"пас", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def onehand(bet):
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label=f"Однорукий {bet}", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Ставка x2", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label=f"Ставка +1", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label=f"Ставка x0.5", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Казино", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def user_evolve_menu():
	keyboard = VkKeyboard(one_time=False, inline=False)
	keyboard.add_button(label=f"Урон", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Здоровье", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Энергия", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


# Chat BLYAT /////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def chat_main_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.POSITIVE)
	# keyboard.add_button(label="Казиноэж.юэ
	# color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	# keyboard.add_button(label="Кланы", color=VkKeyboardColor.PRIMARY)
	# keyboard.add_line()
	keyboard.add_button(label="Поиск еды", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	# keyboard.add_button(label="В канализацию", color=VkKeyboardColor.PRIMARY)
	keyboard.add_button(label="Магазин", color=VkKeyboardColor.NEGATIVE)
	# 	keyboard.add_line()
	return keyboard


def chat_start():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Начать", color=VkKeyboardColor.PRIMARY)
	return keyboard


def chat_inventory_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Использовать аптечку", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Использовать энергетик", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.SECONDARY)
	return keyboard


def chat_shop_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Купить аптечку", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_line()
	keyboard.add_button(label="Купить энергетик", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Купить камень эволюции", color=VkKeyboardColor.POSITIVE)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def chat_clan_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Создать клан", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Выйти из клана", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Мой клан", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def chat_my_rat_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Мой крысюк", color=VkKeyboardColor.SECONDARY)
	keyboard.add_button(label="Инвентарь", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Настройки⚙", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def chat_settings_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Реферальная ссылка", color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


def chat_taverna_menu():
	keyboard = VkKeyboard(one_time=False, inline=True)
	keyboard.add_button(label="Пошарить по мусоркам", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Трудоустройство по специальности", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Кража еды из ресторана", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Завершить поиски", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def chat_work_menu():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Завершить поиски", color=VkKeyboardColor.NEGATIVE)
	keyboard.add_line()
	keyboard.add_button(label="На улицу", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def chat_rat_modify_menu(user):
	keyboard = VkKeyboard(one_time=False, inline=True)
	if user.user.points > 0:
		keyboard.add_button(label="+3 хп",
							color=VkKeyboardColor.POSITIVE)
		keyboard.add_button(label="+1 атака",
							color=VkKeyboardColor.POSITIVE)
		keyboard.add_button(label="+2 энергии",
							color=VkKeyboardColor.POSITIVE)
		keyboard.add_line()
	# keyboard.add_button(label="Получить уровень",
	# 										color=VkKeyboardColor.POSITIVE)
	# keyboard.add_line()
	keyboard.add_button(label="Пройти эволюцию",
						color=VkKeyboardColor.SECONDARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.PRIMARY)
	return keyboard


# def chat_fight_menu():
# 	keyboard = VkKeyboard(inline=True)
# 	keyboard.add_button(label="Голова", color=VkKeyboardColor.NEGATIVE)
# 	keyboard.add_button(label="Тело", color=VkKeyboardColor.NEGATIVE)
# 	keyboard.add_button(label="Ноги", color=VkKeyboardColor.NEGATIVE)
# 	return keyboard


# def chat_check_fight_menu():
# 	keyboard = VkKeyboard(inline=True)
# 	keyboard.add_button(label="Согласен", color=VkKeyboardColor.POSITIVE)
# 	keyboard.add_button(label="Отказаться", color=VkKeyboardColor.NEGATIVE)
# 	return keyboard


def chat_confirm_meny():
	keyboard = VkKeyboard(inline=True)
	keyboard.add_button(label="Принять", color=VkKeyboardColor.POSITIVE)
	keyboard.add_button(label="Отменить", color=VkKeyboardColor.NEGATIVE)
	return keyboard


def chat_evolve_menu():
	keyboard = VkKeyboard(one_time=False, inline=True)
	keyboard.add_button(label=f"Урон", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Здоровье", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label=f"Энергия", color=VkKeyboardColor.PRIMARY)
	keyboard.add_line()
	keyboard.add_button(label="Моя нора", color=VkKeyboardColor.NEGATIVE)
	return keyboard
