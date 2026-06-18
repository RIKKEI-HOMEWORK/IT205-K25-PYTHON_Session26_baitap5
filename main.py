from abc import ABC, abstractmethod


class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__()

    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError(
                "Chỉ có thể lai tạo 2 sinh vật cùng loài!"
            )

        if isinstance(self, Dragon):
            return Dragon(
                name=f"{self.name} {other.name}",
                level=max(self.level, other.level) + 1,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed
            )

        if isinstance(self, Pet):
            return Pet(
                name=f"{self.name} {other.name}",
                level=max(self.level, other.level) + 1,
                bonus_atk=self.bonus_atk + other.bonus_atk
            )

        if isinstance(self, Mount):
            return Mount(
                name=f"{self.name} {other.name}",
                level=max(self.level, other.level) + 1,
                bonus_speed=self.bonus_speed + other.bonus_speed
            )

        raise TypeError(
            "Chỉ có thể lai tạo 2 sinh vật cùng loài!"
        )

    @abstractmethod
    def unleash_skill(self):
        pass


class Pet(Companion):
    def __init__(self, bonus_atk=0, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} gầm gừ: "
            f"Tấn công kẻ thù, gây {self.bonus_atk} sát thương!"
        )


class Mount(Companion):
    def __init__(self, bonus_speed=0, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(**kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} hí vang: "
            f"Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!"
        )


class Dragon(Pet, Mount):
    def __init__(
        self,
        name,
        bonus_atk,
        bonus_speed,
        level=1
    ):
        super().__init__(
            name=name,
            level=level,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed
        )

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        print(
            f"   - Tấn công kẻ thù, gây "
            f"{self.bonus_atk} sát thương!"
        )
        print(
            f"   - Tăng tốc độ di chuyển thêm "
            f"{self.bonus_speed} điểm!"
        )


if __name__ == "__main__":
    print("=== TEST BAY 1: ABC TRAP ===")
    try:
        Companion("Test")
    except TypeError as error:
        print(error)

    print("\n=== TEST LAI TAO PET ===")
    p1 = Pet(
        name="Sói Trắng",
        bonus_atk=50
    )

    p2 = Pet(
        name="Sói Đen",
        bonus_atk=60
    )

    p3 = p1 + p2

    print(
        p3.name,
        f"| Level: {p3.level}",
        f"| Atk: {p3.bonus_atk}"
    )

    print("\n=== TEST BAY 2 ===")
    m1 = Mount(
        name="Ngựa",
        bonus_speed=10
    )

    try:
        p1 + m1
    except TypeError as error:
        print(error)

    try:
        p1 + 100
    except TypeError as error:
        print(error)

    print("\n=== TEST DRAGON ===")
    d1 = Dragon(
        name="Rồng Lửa",
        bonus_atk=500,
        bonus_speed=200
    )

    print(
        d1.name,
        d1.level,
        d1.bonus_atk,
        d1.bonus_speed
    )

    print("\n=== TEST POLYMORPHISM ===")
    equipped = [p3, m1, d1]

    for companion in equipped:
        companion.unleash_skill()