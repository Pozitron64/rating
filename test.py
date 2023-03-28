from random import randint,choice
from config_mob import mobs
from Config.Message import messages


print (choice(list(messages.keys())))
messages
a =messages.keys()
# a = choice(messages.keys())
print(a)
# a=[]
# lvl =2
# for i in mobs.keys():
# 	if mobs[i]['min_appearance_level']<lvl and mobs[i]['max_appearance_level']>lvl:
# 		a.append(i)
# print(a)