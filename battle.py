from heroes import Hero


def team_attack(party: list[Hero], boss: Hero):
    print("\n--- Хід команди героїв ---")
    for hero in party:
        if not hero.is_alive() or not boss.is_alive():
            continue

        # Якщо здоров'я впало нижче 40%, герой автоматично п'є зілля
        if hero.hp < hero.max_hp * 0.4:
            hero.drink_potion()

        # Поліморфізм: одна команда — три різні поведінки
        hero.special(boss)