class FaultInjector:

    def bit_flip(self, value, bit):
        return value ^(1 << bit)

    def stuck_at_zero(self, value, bit):
        return value & ~(1 << bit)

    def stuck_at_one(self, value, bit):
        return value | (1 << bit)

    