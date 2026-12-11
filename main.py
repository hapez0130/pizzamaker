from pizzabuilder import storage
from pizzabuilder.admin_app import run_admin_loop
from pizzabuilder.client_app import run_client_loop
from pizzabuilder.input_utils import read_choice

def show_main_menu() -> None:
    print()
    print("========= Пицца Мэйкер =========")
    print("1. Я клиент — собрать блюдо и заказать")
    print("2. Я администратор — панель управления")
    print("0. Выход из программы")

def main() -> None:
    menu = storage.load_or_default_menu()
    orders = storage.load_orders()

    print("Добро пожаловать! Данные меню: data/menu.json")
    while True:
        show_main_menu()
        choice = read_choice("Ваш выбор: ", ["0", "1", "2"])
        if choice == "0":
            print("Спасибо, до встречи!")
            break
        if choice == "1":
            run_client_loop(menu, orders)
        elif choice == "2":
            run_admin_loop(menu, orders)

if __name__ == "__main__":
    main()
