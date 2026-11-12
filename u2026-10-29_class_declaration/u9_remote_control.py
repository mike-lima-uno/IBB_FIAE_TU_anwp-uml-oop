# - - - class declaration - - - 
class RemoteControl:
    def __init__(self):
        self.__volume = 10
        self.__current_channel = 1
        self.__programm_list = []
        self.__is_on = False

    def turn_on(self):
        self.__is_on = True

    def turn_off(self):
        self.__is_on = False
        
    # - - - BONUS - - - 
    #def power_btn(self):
        #self.__is_on = not self.__is_on
        
    def volume_up(self):
        self.set_volume(self.volume + 1)
        
    def volume_down(self):
        self.set_volume(self.volume - 1)

    def set_volume(self, volume):
        #option 1
        if volume < 0:
            volume = 0
        elif volume > 100:
            volume = 100
        # option 2
        #if not 0 <= volume <= 100:
            # raise ValueError("Volume must be between 0 and 100.")
        self.__volume = volume

    def next_channel(self):
        self.set_channel(self.__current_channel + 1)

    def previous_channel(self):
        self.set_channel(self.__current_channel - 1)

    def set_channel(self, channel):
        if channel < 1:
            channel = 1
        elif channel > 1e3:
            channel = 1e3
        #if channel < 1:
            #raise ValueError("Channel number must be at least 1.")
        self.__current_channel = channel

    def add_program(self, program_name):
        if program_name not in self.__programm_list:
            self.__programm_list.append(program_name)

    def get_status(self):
        return {
            "is_on": self.__is_on,
            "volume": self.__volume,
            "current_channel": self.__current_channel,
            "programmed_list": self.__programm_list.copy(),
        }
