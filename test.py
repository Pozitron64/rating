from random import randint
from config_mob import mobs

a=[]
lvl =2
for i in mobs.keys():
	if mobs[i]['min_appearance_level']<lvl and mobs[i]['max_appearance_level']>lvl:
		a.append(i)
print(a)