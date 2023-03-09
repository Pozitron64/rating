from  model.Check_rose_model import Check_rose_model


class Check_rose():

	def __init__(self, vk_id_giver, vk_id_recipient) -> None:
		self.check_rose = self.get_check_rose_by_id(vk_id_giver, vk_id_recipient)

	def get_check_rose_by_id(self, vk_id_giver, vk_id_recipient):
		try:
			return Check_rose_model().get(vk_id_giver=vk_id_giver, vk_id_recipient=vk_id_recipient)
		except:
			Check_rose_model.create(
				vk_id_giver=vk_id_giver,
				vk_id_recipient=vk_id_recipient
			)
			return "0"