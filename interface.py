import math
import keyboard
import config
from datetime import datetime
from model.Const_model import Const
from objects.Work import Work
import utils
from vk_api.upload import VkUpload
from config_mob import mobs

def rat(user, chat_id, vk_session):
    msg = interface_name(user) + interface_lvl(user) + interface_points(user) + interface_clan_user(
        user) + interface_premium(
        user) + interface_money(user) + interface_damage(user) + interface_health(user) + interface_energy(user)
    key = keyboard.user_rat_modify_menu(user) if (
            chat_id == None) else keyboard.chat_rat_modify_menu(user)

    utils.doing_foto(user)
    response = VkUpload(vk_session.get_api()).photo_messages("res.jpg")[0]
    photo = f"photo{response['owner_id']}_{response['id']}_{response['access_key']}"

    out = {
        'msg': msg,
        'key': key,
        'photo': photo,
    }
    return out



def hole(user, chat_id):
        msg = 'Вы у себя дома, чем займетесь?\n'
        key = keyboard.user_my_rat_menu() if (
                        chat_id == None) else keyboard.chat_my_rat_menu()
        photo = f'photo-{config.group_id}_{457239028}_eea58abbd82cc85434'

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def barber(user, chat_id):
    msg = 'Как хочешь выглядеть сегодня?\n'
    key = keyboard.barber_menu() if (
            chat_id == None) else keyboard.barber_menu()

    out = {
            'msg': msg,
            'key': key
    }
    return out


def res_after_barber(user, chat_id, vk_session):
    msg = 'Поменять ещё что-нибудь?'
    key = keyboard.barber_menu()

    utils.doing_foto(user)
    response = VkUpload(vk_session.get_api()).photo_messages("res.jpg")[0]
    photo = f"photo{response['owner_id']}_{response['id']}_{response['access_key']}"

    out = {
        'msg': msg,
        'key': key,
        'photo': photo,
    }
    return out


def street(user, chat_id):
        msg = 'Куда пойдем?\n'
        key = keyboard.user_main_menu() if (
                        chat_id == None) else keyboard.chat_main_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def food_search(user, chat_id):
        msg = 'Ну, граждане алкоголики, хулиганы, тунеядцы… Кто хочет сегодня поработать? А?!?\n'
        key = keyboard.user_taverna_menu() if (
                        chat_id == None) else keyboard.chat_taverna_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_menu(user,dungeon, chat_id):
        msg= f'Канализация({user.changable_values.dungeon_lvl_now} лвл): \n'
        msg += message_now(dungeon)
        msg += messasge_left(dungeon) + messasge_right(dungeon)
        msg += '\n' +balnce_dungeon(dungeon)+'\n'+ interface_health(user) + interface_energy(user)
        key = keyboard.user_dungeon_menu(dungeon.room.checked,user.changable_values.health_now) if (
                        chat_id == None) else keyboard.chat_dungeon_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out





def wrong_msg(message, chat_id=None):
    msg = message

    key = None
    photo = None

    out = {
        'msg': msg,
        'key': key,
        'photo': photo,
    }
    return out


def dungeon_prepare(user,dungeon, chat_id):
        msg= f'Привет, приятель! Перед тем, как кинуться в подземелье, убедись, что у тебя всё есть для выживания. Не забудь взять с собой нормальный запас еды, медикаментов и прочих штук, которые могут понадобиться в бою. И помни, не делай глупостей и не иди на поводу у своей жадности! Удачи и не смей вернуться без добычи!\n'
        # msg += balnce_dungeon(dungeon) + kit_dungeon(dungeon) + energy(dungeon)
        key = keyboard.user_dungeon_enter() if (
                        chat_id == None) else keyboard.chat_dungeon_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_bag(user,dungeon, chat_id):
        msg= f'В сумке:\n'
        msg += balnce_dungeon(dungeon) + kit_dungeon(dungeon) + energetics_dungeon(dungeon)
        key = keyboard.user_dungeon_bag() if (
                        chat_id == None) else keyboard.chat_dungeon_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_bag2(user,dungeon, chat_id):
        msg= f'В сумке:\n'
        msg += balnce_dungeon(dungeon) + kit_dungeon(dungeon) + energetics_dungeon(dungeon)
        key = keyboard.user_dungeon_bag2() if (
                        chat_id == None) else keyboard.chat_dungeon_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_treasure(user,dungeon, chat_id,money,item,count):
        msg = 'Вы обнаружили сокровище!\n'
        if item :
                msg += f'Вы получили {count} {item}\n'
        if money :
                msg += f'На дне сундука вы обнаружили {money}🧀\n'
        key = keyboard.user_dungeon_continue() if (
                        chat_id == None) else keyboard.chat_dungeon_continue()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_regeneration(user,dungeon, chat_id):
        msg = 'Вы замечаете, что вода, текущая в трубах, обладает целебными свойствами. Возможно, это источник регенерации, который может восстановить ваше здоровье. Попробуйте окунуться в воду и почувствуйте разницу\n Здоровье восполнено\n Энергия восполнена\n'
        msg += interface_health(user) + interface_energy(user)
        key = keyboard.user_dungeon_continue() if (
                        chat_id == None) else keyboard.chat_dungeon_continue()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_stair(user,dungeon, chat_id):
        msg = 'Вы замечаете лестницу. Судя по всему, она может вывести вас из канализации и наружу или же наоборот опустить в глубь канализации\n'

        key = keyboard.user_dungeon_stairs(user) if (
                        chat_id == None) else keyboard.chat_dungeon_continue()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_shop_first(user,dungeon,shop, chat_id,):
        msg = 'Вы заходите в комнату, которая кажется отличается от других. Несмотря на грязь и гниль, вокруг вас разложены стойки с различными товарами. Вы видите странствующего торговца, который демонстрирует свой товар.\n'
        msg +=f'Доступно для покупки: \nТовар 1 - {shop.shop.product1} : {shop.shop.count_product1} \nТовар 2 - {shop.shop.product2} : {shop.shop.count_product2}\nТовар 3 - {shop.shop.product3} : {shop.shop.count_product3}\n'
        key = keyboard.user_dungeon_shop() if (
                        chat_id == None) else keyboard.chat_dungeon_shop()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out

def dungeon_shop(user,dungeon,shop, chat_id,):
        msg = ''
        msg += f'Доступно для покупки: \nТовар 1 - {shop.shop.product1} : {shop.shop.count_product1} \nТовар 2 - {shop.shop.product2} : {shop.shop.count_product2}\nТовар 3 - {shop.shop.product3} : {shop.shop.count_product3}\n'
        key = keyboard.user_dungeon_shop() if (
                        chat_id == None) else keyboard.chat_dungeon_shop()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_end_fight(user,mob,result):
        if result == 'win':
            msg = f'Вы повергли противника {mob["name"]} \n Получено: \n 🧀 Хавчик: {math.ceil(mob["loot_money"]*1.25) if user.user.premium in("prime","admin") else mob["loot_money"]} \n 🧀 Опыт:  {math.ceil(mob["xp"]*1.25) if user.user.premium in("prime","admin") else mob["xp"]}'
        if result == 'loss':
            msg = f'Вы погибли😢 \n'
        if result == 'draw':
            msg = f'Схватка была равной, но вы погибли\n Получено: \n 🧀 Хавчик: {mob["loot_money"]} \n 🧀 Опыт: {mob["xp"]}'

 
        key = keyboard.user_dungeon_continue()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_mob(user, dungeon, chat_id):
        msg = 'Похоже, что вы не одни в канализации. Вы можете увидеть очертания фигур, двигающихся вокруг вас. Будьте осторожны, кто знает, что находится здесь вместе с вами\n'
        key = None
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out



def dungeon_exit(user, dungeon, money, chat_id):
        if user.changable_values.health_now > 0:
            msg = 'О, наш маленький боец! Ты великолепно справился с заданием и вернулся с богатой добычей! Пусть этот успех будет только началом твоих великих подвигов!\n'
            msg+= f'Добыча: \n +{money}🧀'
        if user.changable_values.health_now <= 0:
            msg = 'Слава богу, ты вернулся! Жаль, что добыча не полная, но ты сделал все, что мог. Отдохни и восстановись, а после можешь попробовать спуститься еще раз. \n'
            msg+= f'Добыча: \n +{money}🧀'
        key = keyboard.user_main_menu() if (
                        chat_id == None) else keyboard.chat_dungeon_mob()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_trap(user,dungeon, chat_id):
        msg = 'Внезапно вода из труб начинает быстро подниматься, вы замечаете, что ловушка была спроектирована таким образом, чтобы утопить тех, кто попадает в нее.\n'
        msg += interface_health(user) + interface_energy(user)
        key = keyboard.user_dungeon_continue() if (
                        chat_id == None) else keyboard.chat_dungeon_mob()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def dungeon_neitral(user,dungeon, chat_id):
        msg = 'Вы оказались в комнате, которая не содержит ничего, кроме пыли и труб. Возможно, она была использована каким-то образом в прошлом, но сейчас здесь нет ничего полезного\n'
        key = keyboard.user_dungeon_menu(dungeon.room.checked,user.changable_values.health_now) if (
                        chat_id == None) else keyboard.chat_dungeon_mob()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def help(user, chat_id):
        msg = 'Гайд - https://vk.com/@theratbot-gaid\n'
        key = None
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def evolve_menu(user, chat_id):
        msg = f'Выбирите вид эволюции: \n \n &#128170;Путь урона&#128170; \n"Я не боюсь того, кто изучает 10 000 различных ударов. Я боюсь того, кто изучает один удар 10 000 раз." \n \n &#10084;Путь здоровья&#10084; \n "Здоровье — не всё, но всё без здоровья ничто."\n \n &#9889;Путь энергии&#9889; \n "Он был полон энергии, видимо, вставил себе клизму из кофе."'
        key = keyboard.user_evolve_menu() if not chat_id else keyboard.chat_evolve_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def rat_evolve(user, chat_id):
        msg = f'Ваш крыс эволюционировал'
        key = keyboard.user_evolve_menu() if not chat_id else keyboard.chat_evolve_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def casino_menu(user, chat_id):
        msg = 'Сыграем?\n'
        key = keyboard.casino() if not chat_id else 0
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def name_change(user, chat_id):
        msg = f'Введите имя персонажа'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def name_confirm(user, chat_id):
        msg = f'Изменить имя на: {user.user.required}. Все верно?\n'
        key = keyboard.user_confirm_meny() if not chat_id else keyboard.chat_confirm_meny()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def name_accept(user,name, chat_id):
        msg = f'теперь ваше имя: {name}\n'
        key = keyboard.user_main_menu() if not chat_id else keyboard.chat_main_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def work1_start(user, work, chat_id):
        msg = f'Крыс ушел на поиски еды, не забудь отозвать его командой "завершить поиски", через 15 минут\n'
        key = keyboard.user_work_menu() if not chat_id else keyboard.chat_work_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def work2_start(user, work, chat_id):
        msg = f'Крыс ушел на поиски еды, не забудь отозвать его командой "завершить поиски", через 2 часа\n'
        key = keyboard.user_work_menu() if not chat_id else keyboard.chat_work_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def work3_start(user, work, chat_id):
        msg = f'Крыс ушел на поиски еды, не забудь отозвать его командой "завершить поиски", через 8 часов\n'
        key = keyboard.user_work_menu() if not chat_id else keyboard.chat_work_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def work_end(user, work, payment, chat_id):
        msg = f'Поздравляю, вы успешно справились \n + {payment}🧀 \n'
        key = keyboard.user_main_menu() if not chat_id else keyboard.chat_main_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def blackjack(bj):
        dealer_sum = bj.bj.dealer_sum
        dealer_check_A = bj.bj.dealer_check_A if bj.bj.dealer_sum + \
                        bj.bj.dealer_check_A <= 21 else 0
        player_sum = bj.bj.player_sum
        player_check_A = bj.bj.player_check_A if bj.bj.player_sum + \
                        bj.bj.player_check_A <= 21 else 0

        st = f"Карты дилера ({dealer_sum+dealer_check_A}): \n"
        st += f"{bj.bj.dealer_card} \n \n "
        st += f"Ваши карты ({player_sum+player_check_A}): \n" if not player_check_A else f"Ваши карты ({player_sum}/{player_sum+player_check_A}): \n"
        st += f"{bj.bj.player_card} \n \n"

        msg = st
        return msg


def blackjack_menu(user, chat_id):
        msg = 'Сыграем?'
        key = keyboard.black_jack_start(
                        user.user.bet) if (chat_id == None) else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def blackjack_show(user, chat_id, bj):
        msg = blackjack(bj)
        key = keyboard.black_jack_play() if (chat_id == None) else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def winbj(user, chat_id, bj):
        msg = blackjack(
                                        bj) + f'Блэк Джек &#128526;\n' + win(user,math.ceil(user.user.bet*2.5))
        key = keyboard.black_jack_start(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def win_blackjack(user, chat_id, bj):
        msg = blackjack(bj) + win(user,user.user.bet*2 )
        key = keyboard.black_jack_start(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def loss_blackjeck(user, chat_id, bj):
        msg = blackjack(bj) + loss(user)
        key = keyboard.black_jack_start(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def draw_blackjack(user, chat_id, bj):
        msg = blackjack(bj) + draw(user)
        key = keyboard.black_jack_start(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def win_roulette(user, chat_id, prize):
        msg = 'Выпало ' + prize[0] + win(user,prize[1])
        key = keyboard.roulette(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def loss_roulette(user, chat_id, win):
        msg = 'Выпало ' + win[0] + loss(user)
        key = keyboard.roulette(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def roulette_menu(user, chat_id):
        msg = 'Сыграем?\n'
        key = keyboard.roulette(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def win_onehand(user, chat_id, prize):
        msg = jackpot(user) + 'Выпало \n' + prize[0] + win(user,prize[1])
        key = keyboard.onehand(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def loss_onehand(user, chat_id, win):
        msg = jackpot(user) +  'Выпало \n' + win[0] + 'Ничего не сыграло \n' + balnce(user)
        key = keyboard.onehand(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def onehand_menu(user, chat_id):
        msg = 'Сыграем?\n' + jackpot(user)
        key = keyboard.onehand(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out

def blackjeck_menu(user, chat_id):
        msg = 'Сыграем?\n'
        key = keyboard.black_jack_start(user.user.bet) if not chat_id else None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def inventory(user, chat_id):
        msg = f'Ваш инвентарь: \n' + kit(user) + energetics(user) + evolve_stone(user) + beer(user)
        key = keyboard.user_inventory_menu() if not chat_id else keyboard.chat_inventory_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def buy(user, chat_id):
        msg = f'Товар добавлен в ваш инвентарь\n'
        key = keyboard.user_shop_menu() if not chat_id else keyboard.chat_shop_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def shop(user, chat_id):
        msg = f'А я всё думал, когда же ты появишься!\n Продаем: \n 💊Аптечки - 100 \n ⛽Энергетики - 150 \n 🗿Камни эволюции -3000 \n'
        key = keyboard.user_shop_menu() if not chat_id else keyboard.chat_shop_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def increace_complite(user, chat_id):
        msg = f'Характеристики повышены'
        key = keyboard.user_rat_modify_menu(user) if not chat_id else keyboard.chat_rat_modify_menu(user)
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def lvl_up(user, chat_id):
        msg = f'Поздравляю, вы получили уровень!!!'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def health_restored(user, chat_id):
        msg = 'Здоровье восполнено\n'
        key = keyboard.user_inventory_menu() if not chat_id else keyboard.chat_inventory_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def energy_restored(user, chat_id):
        msg = 'Энергия восполнена\n'
        key = keyboard.user_inventory_menu() if not chat_id else keyboard.chat_inventory_menu()
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out



def name_setup_wrong(user, chat_id):
        msg = 'Для начала заверши смену имени 😕\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_bet(user, chat_id):
        msg = 'Ставка должна быть от 10 до 1000 хавчика\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def fight_wrong(user, chat_id):
        msg = 'Ты находишься в драке, сосредоточься на битве💪🏻\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def fight_wrong_start(user, chat_id):
    msg = 'Ты уже начал поиск сражения💪🏻\n'
    key = None
    photo = None

    out = {
                    'msg': msg,
                    'key': key,
                    'photo': photo,
    }
    return out


def fight_start_friend_wrong(user, chat_id):
    msg = 'Крысюка с таким именем не существует💪🏻\n'
    key = None
    photo = None

    out = {
                    'msg': msg,
                    'key': key,
                    'photo': photo,
    }
    return out


def wrong_not_register(user,chat_id):
        msg = 'Ты еще не зарегестрирован, чтобы получить крысюка напиши "начать"\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_name_with_spase(user,chat_id):
        msg = 'Имя не должно содержать пробелов.\n Введите имя:\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_long_name(user,chat_id):
        msg = 'Размер имени не должен превышать 19 символов.\n Введите имя:\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_name_already_exists(user,chat_id):
        msg = 'Крыса с таким именем уже существует, выбери другое имя.\n Введите имя:\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_game_not_started(user, chat_id):
        msg = 'Игра еще не начата\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_no_many(user, chat_id):
        msg = 'Недостаточно хавчика\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_no_energy(user, chat_id):
        msg = 'Тебе не хватает энергии, чтобы сделать это, отдохни немного и попробуй снова\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_no_evolve_stone(user, chat_id):
        msg = 'У вас нет камня эволюции, вы можете приобрести его в магазине за 3000🧀\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_no_kit(user, chat_id):
        msg = 'У вас нет аптечки, вы можете приобрести ее в магазине за 100🧀\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_no_energetics(user, chat_id):
        msg = 'У вас нет энергетика, вы можете приобрести его в магазине за 150🧀\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_working_now(user, chat_id):
        msg = 'Ваш крыс на работе, заканчивай ее и приходи\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_game_already_started(user, chat_id):
        msg = 'игра уже идет\n'
        key = None
        photo = None

        out = {
                                        'msg': msg,
                                        'key': key,
                                        'photo': photo,
        }
        return out


def wrong_work_already_started(user, chat_id):
        msg = 'Ты уже ушел на поиски\n'
        key = None
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def wrong_work_not_started(user, chat_id):
        msg = 'Ты все это время сидел дома, нечего завершать\n'
        key = None
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def wrong_work_not_started(user, chat_id):
        msg = 'Ты все это время сидел дома, нечего завершать\n'
        key = None
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def wrong_work_not_end(user,chat_id):

        work = Work(user)
        if work.work.status_work in ('work1'):
                time = work.work1_time_in_min - (datetime.now() - work.work.date_start).total_seconds()//60
        elif work.work.status_work in ('work2'):
                time = work.work2_time_in_min - (datetime.now() - work.work.date_start).total_seconds()//60
        elif work.work.status_work in ('work3'):
                time = work.work3_time_in_min - (datetime.now() - work.work.date_start).total_seconds()//60

        msg = f'Еще слишком рано, ты сможешь вернуться через {int(time)} минут\n'
        key = keyboard.user_work_menu() if not chat_id else keyboard.chat_work_menu()
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def wrong_rat_evolve(user, chat_id):
        msg = f'у вас нет каменя эволюции'
        key = keyboard.user_evolve_menu if not chat_id else keyboard.chat_evolve_menu
        photo = None

        out = {
                        'msg': msg,
                        'key': key,
                        'photo': photo,
        }
        return out


def waiting_fight(user):
        msg = f'Ожидание соперника...'
        key = keyboard.cancel_fight()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def start_fight(user1, user2):
        msg = f'Бой между {user1.user.name} и {user2.user.name} начался\n' \
                    f'Характеристики {user1.user.name}\n' \
                    f'&#128298; Урон: {user1.changable_values.damage_now} / {math.ceil(user1.user.damage * user1.changable_values.damage_multiplier)} \n ' \
                    f'&#10084; Здоровье: {user1.changable_values.health_now} / {math.ceil(user1.user.health_max * user1.changable_values.hp_multiplier)} \n' \
                    f'&#9889; Энергия: {user1.changable_values.energy_now} / {math.ceil(user1.user.energy_max * user1.changable_values.energy_multiplier)} \n' \
                    f'Характеристики {user2.user.name}\n' \
                    f'&#128298; Урон: {user2.changable_values.damage_now} / {math.ceil(user2.user.damage * user2.changable_values.damage_multiplier)} \n' \
                    f'&#10084; Здоровье: {user2.changable_values.health_now} / {math.ceil(user2.user.health_max * user2.changable_values.hp_multiplier)} \n' \
                    f'&#9889; Энергия: {user2.changable_values.energy_now} / {math.ceil(user2.user.energy_max * user2.changable_values.energy_multiplier)} \n'
        key = keyboard.user_fight_attack_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def start_fight_with_mob(user1, mob):
    msg = f'Бой между {user1.user.name} и {mobs[mob]["name"]} начался\n\n' \
          f'-----Характеристики {user1.user.name}\n' \
          f'&#128298; Урон: {user1.changable_values.damage_now} / {math.ceil(user1.user.damage * user1.changable_values.damage_multiplier)} \n ' \
          f'&#10084; Здоровье: {user1.changable_values.health_now} / {math.ceil(user1.user.health_max * user1.changable_values.hp_multiplier)} \n' \
          f'&#9889; Энергия: {user1.changable_values.energy_now} / {math.ceil(user1.user.energy_max * user1.changable_values.energy_multiplier)} \n\n' \
          f'-----Характеристики {mobs[mob]["name"]}\n' \
          f'&#128298; Урон: {mobs[mob]["damage"]} / {mobs[mob]["damage"]} \n' \
          f'&#10084; Здоровье: {mobs[mob]["hp"]} / {mobs[mob]["hp"]} \n' \
          f'&#9889; Энергия: {mobs[mob]["energy"]} / {mobs[mob]["energy"]} \n'
    key = keyboard.user_fight_attack_menu()
    photo = f'photo-{config.group_id}_{mobs[mob]["foto_id"]}_eea58abbd82cc85434'

    out = {
        'msg': msg,
        'key': key,
        'photo': photo,
    }
    return out


def start_friendly_fight(user1, user2, fight):
        msg = f'Бой между {user1.user.name} и {user2.user.name} начался\n\n' \
                    f'-----Характеристики {user1.user.name}\n' \
                    f'&#128298; Урон: {fight.fight.damage_friendly1} / {math.ceil(user1.user.damage * user1.changable_values.damage_multiplier)} \n ' \
                    f'&#10084; Здоровье: {fight.fight.health_friendly1} / {math.ceil(user1.user.health_max * user1.changable_values.hp_multiplier)} \n' \
                    f'&#9889; Энергия: {fight.fight.energy_friendly1} / {math.ceil(user1.user.energy_max * user1.changable_values.energy_multiplier)} \n\n' \
                    f'-----Характеристики {user2.user.name}\n' \
                    f'&#128298; Урон: {fight.fight.damage_friendly2} / {math.ceil(user2.user.damage * user2.changable_values.damage_multiplier)} \n' \
                    f'&#10084; Здоровье: {fight.fight.health_friendly2} / {math.ceil(user2.user.health_max * user2.changable_values.hp_multiplier)} \n' \
                    f'&#9889; Энергия: {fight.fight.energy_friendly2} / {math.ceil(user2.user.energy_max * user2.changable_values.energy_multiplier)} \n'
        key = keyboard.user_fight_attack_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def arena():
        msg = f'Стоймость боя со слуйчайным противником 50 хавчика🧀,\n при победе ты получишь 85 хавчика🧀.\nПравила боя - https://vk.com/@theratbot-gaid'
        key = keyboard.arena()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def defend_fight():
        msg = "Что защищаете"
        key = keyboard.user_fight_defend_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def round_fight(msg):
        key = keyboard.user_fight_attack_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def cancel_fight():
        msg = "Вы отменили поединок"
        key = keyboard.user_my_rat_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def end_fight(msg):
        key = keyboard.user_my_rat_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def none_defend_fight():
        msg = "Тебе не хватило сил поднять щит"
        key = None
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def check_fight(user):
        msg = f'{user.user.name} вызвал вас на дружеский поединок'
        key = keyboard.user_check_fight_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def error_agree_fight(user):
        msg = f'Тебе не предлагали сражаться'
        key = keyboard.user_main_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def desagree_fight(user):
        msg = f'{user.user.name} отказался от дружеского поединка'
        key = keyboard.user_main_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def desagree_fight(user):
    msg = f'{user.user.name} отказался от дружеского поединка'
    key = keyboard.user_main_menu()
    photo = None

    out = {
        'msg': msg,
        'key': key,
        'photo': photo,
    }
    return out


def pve():
        msg = f'С каким монстром сразишься сегодня?'
        key = keyboard.pve()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def error_cancel_fight():
        msg = f'Нельзя отменить бой, он уже начался'
        key = None
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def enemy_not_fight():
        msg = f'Твой противник меняет имя или уже сражается'
        key = None
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def defoult_interface_with_key(msg):
        key = keyboard.user_main_menu()
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def defoult_interface(msg):
        key = None
        photo = None

        out = {
                'msg': msg,
                'key': key,
                'photo': photo,
        }
        return out


def win(user, prize, chat_id=None):
        msg = f'Ты победил!\n +{prize}🧀 \n ' + balnce(user)
        return msg


def draw(user, chat_id=None):
        msg = f'Ничья &#128533;\n +{user.user.bet}🧀 \n' + balnce(user)
        return msg


def loss(user, chat_id=None):
        msg = f'Ты проиграл! \n ' + balnce(user)
        return msg


def jackpot(user):
        jackpott = Const().get(name='jackpot')
        msg = f"Джекпот: {jackpott.values}🧀\n\n"
        return msg


def interface_name(user):
        return f"🐀 Имя крысы: {user.user.name}\n"


def interface_lvl(user):
        return f"⭐ Уровень: {user.user.lvl} ({user.user.xp}/{user.lvl_check()[1]}) \n"  # !!!!!!!


def interface_points(user):
        return f"👌 Очков улучшений: {user.user.points}\n"


def interface_rose(user):
    return f"🌹 Количество роз: {user.user.number_rose}\n"


def interface_clan_user(user):
        return f"🕋 Клан: скоро будет 👍\n"


def interface_premium(user):
        return f"{'&#9989; Премиум аккаунт ' if user.user.premium in( 'admin','prime') else '&#10060; Обычный работяга'}\n"


def interface_money(user):
        return f"🧀 Хавчик: {user.user.money}\n"


def interface_damage(user):
        return f"🔪 Урон: {math.ceil(user.user.damage * user.changable_values.damage_multiplier)}\n"


def interface_health(user):
        msg =f"❤ Здоровье: {user.changable_values.health_now}/{math.ceil(user.user.health_max*user.changable_values.hp_multiplier)}\n" + utils.indecators_view(user.changable_values.health_now, math.ceil(user.user.health_max*user.changable_values.hp_multiplier))
        return msg


def interface_energy(user):
        return f"⚡ Энергия: {user.changable_values.energy_now}/{math.ceil(user.user.energy_max*user.changable_values.energy_multiplier)}\n" + utils.indecators_view(user.changable_values.energy_now, math.ceil(user.user.energy_max*user.changable_values.energy_multiplier))


def balnce(user):
        return f"💳Баланс: {user.user.money}\n"


def balnce_dungeon(dungeon):
        return f"🧀 Хавчик: {dungeon.Dungeon_model.money}\n"


def kit(user):
        return f"💊Аптечки: {user.inventory.kit}\n"


def kit_dungeon(dungeon):
        return f"💊Аптечки: {dungeon.Dungeon_model.count_kit}\n"


def energetics(user):
    return f"⛽Энергетики: {user.inventory.energetics}\n"


def energetics_dungeon(dungeon):
    return f"⛽Энергетики: {dungeon.Dungeon_model.count_energetik}\n"


def evolve_stone(user):
        return f"🗿Камни эволюции: {user.inventory.evolve_stone}\n"


def beer(user):
        return f"🍺Пиво: {user.inventory.beer}\n"


def messasge_left(dungeon):	
        return f"&#128682;Левая дверь: {dungeon.get_message_text(dungeon.room.id_message_left)}\n"


def messasge_right(dungeon):
    return f"&#128682;Правая дверь: {dungeon.get_message_text(dungeon.room.id_message_right)}\n"


def message_now(dungeon):
    return f"🚩Сейчас: {dungeon.get_message_text(dungeon.room.id_message_now)}\n"

