class Talaba:
    def __init__(self, ism, familiya, tyil):
        self.ism = ism
        self.familiya = familiya
        self.tyil = tyil

    def info (self):
        print(f"Talaba data_lari: {self.ism} {self.familiya} {self.tyil}")

    def fullname(self):
        return f"{self.ism} {self.familiya}"

    def age(self):
        if self.tyil > 1906 and self.tyil <=2026:
            return 2026 - self.tyil

        return "Xatolik"

talaba1 = Talaba("Alijon", "Valiyev", 2010)
talaba1.info()

toliq_ism = talaba1.fullname()
print(f"To'liq ism: {toliq_ism}")

yosh = talaba1.age()
print(f"Yoshi: {yosh}")
