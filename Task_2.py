import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list[int]:
    if min >= 0 and max <= 1000 and (max - min) > quantity:
        population = range(min, max)
        final_nums = random.sample(population, quantity)
        final_nums.sort()
        return final_nums
    else:
        print("Вхідні параметри не відповідають обмеженням")
        return None

print(get_numbers_ticket(1,49,5))