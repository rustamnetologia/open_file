from pprint import pprint

def parse_recipes_to_dict(file_name):

    with open(file_name,'r', encoding='utf-8') as f:
        lines = [line.strip() for line in f if line.strip()]
        # print(lines)
    cook_book = {}
    i = 0
    while i < len(lines):
        name_dish = lines[i]
        # print(name_dish)
        i += 1
        
        ingridients_count = int(lines[i])
        i += 1
        ingridients = []

        for j in range(ingridients_count):
            line = lines[i]
            parts = line.split('|')
            i += 1
            # print(parts)

            ingridient = {
                'name' : parts[0],
                'quantity' : parts[1],
                'unit' : parts[2]
            }
            
            ingridients.append(ingridient)
        # pprint(ingridients)
        cook_book[name_dish] = {
            'ingridients' : ingridients,
            'ingridients_count': ingridients_count
        }
    return cook_book
        
list_dishes = parse_recipes_to_dict('recipes.txt')
# pprint(list_dishes)
def get_shop_list_by_dishes(cook_book,dishes,person_count):
    shop_list = {}
    for dish in dishes:
        if dish not in cook_book:
            print(f"⚠️ Блюдо '{dish}' не найдено в кулинарной книге!")
            continue
        for ingridient in cook_book[dish]['ingridients']:
            name = ingridient['name']
            quantity = int(ingridient['quantity']) * person_count
            unit = ingridient['unit']
            if name in shop_list:
                shop_list[name]['quantity'] += quantity
            else:
                shop_list[name] = {'quantity':quantity,'unit':unit}
    return shop_list
            





pprint(get_shop_list_by_dishes(list_dishes,['Утка по-пекински'], 15))
# parse_recipes_to_dict('recipes.txt')


