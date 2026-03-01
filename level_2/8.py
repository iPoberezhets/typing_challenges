from constants import ___
from collections.abc import Mapping

# как я понимаю можно сделать проще через TypeAlias
# from typing import TypeAlias
# UserMappingTypes: TypeAlias = Mapping[int, tuple[str, int, list[int]]]
# и затем передаем в аргумент функции (..., users_ids_to_users_map: UserMappingTypes)

def calculate_total_spent_for_users(users_ids: set[int], users_ids_to_users_map: Mapping[int, tuple[str, int, list[int]]]) -> int:
    pass


if __name__ == "__main__":
    assert calculate_total_spent_for_users(
        users_ids={3, 6, 12, 15},
        users_ids_to_users_map={
            3: ("Ilya", 32, [102, 15, 63, 12]),
        },
    ) == 192
