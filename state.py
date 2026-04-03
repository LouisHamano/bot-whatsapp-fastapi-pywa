class UserState:
    def __init__(self):
        self.states = {}

    def set(self, user_id, state):
        self.states[user_id] = state

    def get(self, user_id):
        return self.states.get(user_id)

    def clear(self, user_id):
        self.states.pop(user_id, None)

user_states = UserState()