
from peewee import *
from random import randint,choice
from model.Const_model import Const


class Casino():
	def __init__(self,user) -> None:
		self.user = user
		

	def roulette(self,bet,ishod):
		if  ishod not in ('четное','чётное','нечетное','нечётное','красное','черное', 'чёрное','зеленое'):
			raise Exception('Неверный исход')
		ishod = ishod.replace('ё','е')
		self.user.user.bet =bet
		self.user.save()
		if bet <10 or bet> 1000:
			raise Exception('неверная ставка')
		self.user.take_money(self.user.user.bet)
		game = self.roulette_spin()
		if ishod== 'зеленое' and ishod in game[1]:
			self.user.user.money +=bet*35
			self.user.save()
			return game[0],bet*35
		elif ishod in game[1]:
			self.user.user.money +=bet*2
			self.user.save()
			return game[0],bet*2
		else:
			return game[0],0


	def roulette_spin(self):
		roll = randint(0, 36)
		roullet = [32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9,
							22, 18, 29, 7, 28, 12, 35, 3, 26]
		s = ""
		s += f"{roll} "
		res = []

		if roll == 0:
			s += "&#128994; зеленое "
			res.append("зеленое")
		else:
			if roullet.index(roll) % 2 == 0:
				s += "&#128308; красное "
				res.append("красное")
			else:
				s += "&#9899; черное "
				res.append("черное")
		s+='\n'
		if roll != 0 and roll % 2 == 0:
			res.append("четное")
		else:
			res.append("нечетное")

		return s,res


	def slot(self, bet):
		if bet < 10 or bet > 1000:
			raise Exception('неверная ставка')
		symbol = ['&#127823;', '&#127826;', '&#127819;', '&#128142;', '&#128176;', '&#128001;']
		res = ""
		res += choice(symbol)
		res += choice(symbol)
		res += choice(symbol)
		res+='\n'
		self.user.take_money(bet)
		if res == "&#127823;&#127823;&#127823;\n":
			self.user.user.money+=bet*3
			self.user.save()
			return [res, bet*3]
		if res == "&#127826;&#127826;&#127826;\n":
			self.user.user.money+=bet*3
			self.user.save()
			return [res, bet]
		if res == "&#127819;&#127819;&#127819;\n":
			self.user.user.money+=bet
			self.user.save()
			return [res, bet*5]
		if res == "&#128142;&#128142;&#128142;\n":
			self.user.user.money+=bet*5
			self.user.save()
			return [res, "бриллианты"]
		if res == "&#128176;&#128176;&#128176;\n":
			self.user.user.money+=bet*10
			self.user.save()
			return [res, bet*10]
		if res == "&#128001;&#128001;&#128001;\n":
			win =  Const().get(name='jackpot')
			prize = win.values
			self.user.user.money+= win.values
			self.user.save()
			win.values = 500
			win.save()
			return [res, prize]
		else:
			win =  Const().get(name='jackpot')
			win.values += bet//5
			win.save()
			return [res, 0]


	def status_check(self,user):
		if user.user.status in ('fight'):
			raise Exception('крыса дерется')
		if user.user.status in ('name_setup'):
			raise Exception('крыса меняет имя')
		if user.user.status in ('registration'):
			raise Exception('крыса еще не зарегистрирована')