class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        """Инициализирует атрибуты названия и типа кухни."""
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        """Выводит информацию о ресторане."""
        print(f"Ресторан '{self.restaurant_name}' предлагает кухню: {self.cuisine_type}.")

    def open_restaurant(self):
        """Сообщает, что ресторан открыт."""
        print(f"Ресторан '{self.restaurant_name}' сейчас открыт!")
newRestaurant = Restaurant("Итальянский дворик", "итальянская")
print("Название ресторана:", newRestaurant.restaurant_name)
print("Тип кухни:", newRestaurant.cuisine_type)
newRestaurant.describe_restaurant()
newRestaurant.open_restaurant()

print("\n" + "="*50 + "\n")
restaurant1 = Restaurant("Суши-бар 'Токио'", "японская")
restaurant2 = Restaurant("Пекинская утка", "китайская")
restaurant3 = Restaurant("У дяди Вано", "грузинская")

restaurant1.describe_restaurant()
restaurant2.describe_restaurant()
restaurant3.describe_restaurant()

print("\n" + "="*50 + "\n")
class RestaurantWithRating(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, initial_rating=0):
        """Добавляет атрибут рейтинга с начальным значением."""
        super().__init__(restaurant_name, cuisine_type)
        self.rating = initial_rating

    def update_rating(self, new_rating):
        """Обновляет рейтинг ресторана."""
        if 0 <= new_rating <= 5:
            self.rating = new_rating
            print(f"Рейтинг ресторана '{self.restaurant_name}' обновлён до {self.rating}.")
        else:
            print("Ошибка: рейтинг должен быть от 0 до 5.")

rest = RestaurantWithRating("Французский уголок", "французская", 4.2)
rest.describe_restaurant()
print(f"Текущий рейтинг: {rest.rating}")

rest.update_rating(4.7)
print(f"Новый рейтинг: {rest.rating}")

rest.update_rating(5.5)
