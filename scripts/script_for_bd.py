import sqlite3

def main():
	with sqlite3.connect("database (5).db") as db:
		cursor = db.cursor()
		cursor.execute(f"SELECT * FROM Character")
		users = cursor.fetchall()
		cursor.execute(f"SELECT * FROM Inventory")
		invents = cursor.fetchall()
	with sqlite3.connect("database.db") as db:
		for user in users:
			cursor = db.cursor()
			if user[13] in ('work1','work2','work3'):
				cursor.execute(f"INSERT INTO Character (vk_id, name, lvl, premium, id_clan, reg_date, money, health_max, damage, energy_max, status, points, evolve_damage, evolve_health, evolve_energy, number_win, required, xp, bet, photo_id, number_lose)"
						   				  f"VALUES ('{user[1]}','{user[2]}','{user[3]}','{user[4]}','{user[5]}','{user[6]}','{user[7]}','{user[9]}','{user[10]}','{user[12]}','work' ,'{user[14]}','{(user[22] - 1) / 0.1}','{(user[23] - 1) / 0.1}','{(user[24] - 1) / 0.1}','{user[26]}','{user[16]}','{user[19]}','{user[20]}','{user[21]}','{user[25]}')")
				cursor = db.cursor()
				cursor.execute(f"INSERT INTO Work_model (vk_id, status_work, date_start) "
						   f"VALUES ('{user[1]}','{user[13]}','{user[17]}')")
			else:
				cursor.execute(f"INSERT INTO Character (vk_id, name, lvl, premium, id_clan, reg_date, money, health_max, damage, energy_max, status, points, evolve_damage, evolve_health, evolve_energy, number_win, required, xp, bet, photo_id, number_lose)"
										  f"VALUES ('{user[1]}','{user[2]}','{user[3]}','{user[4]}','{user[5]}','{user[6]}','{user[7]}','{user[9]}','{user[10]}','{user[12]}','{user[13]}' ,'{user[14]}','{(user[22] - 1) / 0.1}','{(user[23] - 1) / 0.1}','{(user[24] - 1) / 0.1}','{user[26]}','{user[16]}','{user[19]}','{user[20]}','{user[21]}','{user[25]}')")
			cursor = db.cursor()
			cursor.execute(f"INSERT INTO ChangableValues_model (vk_id, health_now, energy_now, damage_now, damage_multiplier, hp_multiplier, energy_multiplier)"
						   				  f"VALUES ('{user[1]}','{user[8]}','{user[11]}','{user[10]}','{user[22]}','{user[23]}','{user[24]}')")

		for invent in invents:
			cursor = db.cursor()
			cursor.execute(f"INSERT INTO Inventory_model (vk_id, kit, energetics, evolve_stone, beer) "
						   f"VALUES ('{invent[1]}','{invent[2]}','{invent[3]}','{invent[4]}','{invent[5]}')")
main()