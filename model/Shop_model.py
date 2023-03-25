from peewee import *

from model.BaseModel import BaseModel, conn



class Shop_model(BaseModel):
	id = IntegerField(primary_key=True, column_name='id')
	product1 = TextField( column_name='product1')
	product2 = TextField( column_name='product2')
	product3 = TextField( column_name='product3')
	count_product1 = IntegerField( column_name='count_product1')
	count_product2 = IntegerField( column_name='count_product2')
	count_product3 = IntegerField( column_name='count_product3')

	class Meta:
		table_name = "Shop"

