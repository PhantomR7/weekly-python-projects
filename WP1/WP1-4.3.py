class UserAccount:
    def __init__(self, user: str, email: str, password:str):
        self.username = user
        self.email = email

        self._role = "member"
        self._total_failed_login = 0

        self.__password_encrypted = self.__encrypted(password)

    def __encrypted(self, teks: str) -> str:
        return f"HASH_{teks[::-1]}_99"

    def _noted_log(self, activities: str) -> None:
        print(f"[LOG - {self._role}] {self.username}: {activities}")

    def verivication_login(self, input_password: str) -> bool:
        if self.__encrypted(input_password) == self.__password_encrypted:
            self._total_failed_login = 0
            self._noted_log("Login Successful")
            return True

        self._total_failed_login += 1
        self._noted_log("Login Failed")
        return False

User1 = UserAccount("PhantomR", "Phantom@gmail.com", "rahasia123")
User1.verivication_login("rahasia123")
