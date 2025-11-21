class Television:
    # This is the class variable constants
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        """
        Instance variales to initialize the starting variables values for the TV
        ALl are private
        """
        # Private Instance var for status and mute
        self.__status: bool = False
        self.__muted: bool = False
        #Starting vol and channel set to the min
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL

    def power(self) -> None:
        """
        TV power toggel to ON or OFF
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        If the TV is on then it Mutes or unmutes
        """
        if self.__status:
            #Muted var value gets changed
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        When the TV is on then it increases the channel
        When the max channel num is reached then it goes back down to the min
        """
        if self.__status:
            #if the channel is at the max then it goes to the min channel
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        When the TV is on then it decreases the channel
        When going down after the min channel reached it goes back up to the max channel
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        When TV is on then it increases the volume
        If vol is at max then it remains where it is set to
        Unmutes TV if it was muted
        """
        if self.__status:
            # unmutes if muted
            if self.__muted:
                self.__muted = False
           # increases vol
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        When TV is on then it decreases the volume
        If vol is at min then it remains where it is set to
        Unmutes the TV if it was muted
        """
        #unmutes if muted
        if self.__status:
            if self.__muted:
                self.__muted = False
            #decreases vol
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Example: Power = [status], Channel = [channel], Volume = [volume]
        :return: String representation of the TV.
        """
        # Display 0 if the tv is on and muted otherwise display the actual vol
        if self.__status and self.__muted:
            current_volume = 0
        else:
            current_volume = self.__volume

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {current_volume}"
