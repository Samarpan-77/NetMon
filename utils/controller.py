class MonitorController:
    active = False

    @classmethod
    def start(cls):
        cls.active = True

    @classmethod
    def pause(cls):
        cls.active = False

    @classmethod
    def is_active(cls):
        return cls.active
