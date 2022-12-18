

from random import randint


class Casino():
	def __init__(self,user) -> None:
		self.user = user
		# self.user.user.bet =bet

	def roullete(self,bet,ishod):
		self.user.take_money(self.user.user.bet)
		game = self.roullete_spin()
		if ishod== 'зеленое' and ishod in game:
			return 


	def roullete_spin():
		roll = randint(0, 36)
		roullet = [32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9,
							22, 18, 29, 7, 28, 12, 35, 3, 26]
		s = ""
		s += f"{roll} "
		res = []

		if roll == 0:
			s += "&#128994; зеленое"
			res.append("зеленое")
		else:
			if roullet.index(roll) % 2 == 0:
				s += "&#128308; красное"
				res.append("красное")
			else:
				s += "&#9899; черное"
				res.append("черное")

		if roll != 0 and roll % 2 == 0:
			res.append("четное")
		else:
			res.append("нечетное")

		return res

