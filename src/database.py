class Database:
    def __init__(self, env="test"):
        self.env = env
        self.connected = False
        self.users = []

    def connect(self):
        self.connected = True

    def close(self):
        self.connected = False

    def add_user(self, name):
        if not self.connected:
            raise RuntimeError("DB not connected")
        self.users.append(name)

    def get_users(self):
        return self.users