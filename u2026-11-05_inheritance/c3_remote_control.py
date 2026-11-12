class RemoteControl:
    def __init__(self) -> None:
        self.__volume = 10
        self.__current_channel = 1
        self.__program_list: list[str] = []
        self.__is_on = False

    def turn_on(self) -> None:
        self.__is_on = True

    def turn_off(self) -> None:
        self.__is_on = False

    def volume_up(self) -> None:
        self.set_volume(self.__volume + 1)

    def volume_down(self) -> None:
        self.set_volume(self.__volume - 1)

    def set_volume(self, level: int) -> None:
        self.__volume = max(0, min(100, level))

    def next_channel(self) -> None:
        self.set_channel(self.__current_channel + 1)

    def previous_channel(self) -> None:
        self.set_channel(self.__current_channel - 1)

    def set_channel(self, channel_number: int) -> None:
        self.__current_channel = max(1, channel_number)

    def add_program(self, program_name: str) -> None:
        if program_name not in self.__program_list:
            self.__program_list.append(program_name)

    def get_status(self) -> dict[str, int | bool | list[str]]:
        return {
            "volume": self.__volume,
            "current_channel": self.__current_channel,
            "program_list": self.__program_list.copy(),
            "is_on": self.__is_on,
        }
