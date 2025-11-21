import pytest
from television import Television

class TestTelevision:
    def test_init(self):
        """
        Tests to see if the Television object is initialized properly
        Checks the default values of the Television object
        """
        tv = Television()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_status(self):
        """
        Tests to turn the TV on
        """
        tv = Television()
        tv.power()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_on_then_off(self):
        """ Turning TV on and then off"""
        tv = Television()
        tv.power()
        tv.power()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_mute_when_on(self):
        """ Turning TV mute when on"""
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_unmute_when_on(self):
        """ Turning TV unmute when on, bringing vol to its set value"""
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        tv.mute()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def test_mute_when_off(self):
        """ Turning TV mute when off, no effect"""
        tv = Television()
        tv.mute()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_channel_up_when_off(self):
        """ Turning TV channel up when off"""
        tv = Television()
        tv.channel_up()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_channel_up_when_on(self):
        """ Turning TV channel up when on ( 0 > 1)"""
        tv = Television()
        tv.power()
        tv.channel_up()
        assert str(tv) == "Power = True, Channel = 1, Volume = 0"

    def test_channel_up_max_reset(self):
        """ Turning TV channel up when on, up past the limit reset to 0 """
        tv = Television()
        tv.power()
        tv.channel_up()
        tv.channel_up()
        tv.channel_up()
        tv.channel_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_channel_down_when_off(self):
        """ Turning TV channel up when off"""
        tv = Television()
        tv.channel_down()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_channel_down_past_min(self):
        """ Turning TV channel down when at 0, goes to the MAX_CHANNEL at 3"""
        tv = Television()
        tv.power()
        tv.channel_down()
        assert str(tv) == "Power = True, Channel = 3, Volume = 0"

    def test_volume_up_when_off(self):
        """ Turning TV volume up when off"""
        tv = Television()
        tv.volume_up()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_volume_up_when_on(self):
        """ Turning TV volume up when on"""
        tv = Television()
        tv.power()
        tv.volume_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def test_volume_up_over_max(self):
        """ Turning TV volume up when its at its MAX volume """
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        tv.volume_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 2"

    def test_volume_up_to_unmute(self):
        """ Turning TV volume up when its unmuted to unmute """
        tv = Television()
        tv.power()
        tv.mute()
        tv.volume_up()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def test_volume_down_when_off(self):
        """ Turning TV volume down when off"""
        tv = Television()
        tv.volume_down()
        assert str(tv) == "Power = False, Channel = 0, Volume = 0"

    def test_volume_down_when_on(self):
        """ Turning TV volume down when on"""
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.volume_up()
        tv.volume_down()
        assert str(tv) == "Power = True, Channel = 0, Volume = 1"

    def volume_down_past_min(self):
        """ turning the TV volume down when at 0, stays at 0"""
        tv = Television()
        tv.power()
        tv.volume_down()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"

    def test_volume_down_to_unmute(self):
        """ Turning TV vol down when it is at mute to unmute """
        tv = Television()
        tv.power()
        tv.volume_up()
        tv.mute()
        tv.volume_down()
        assert str(tv) == "Power = True, Channel = 0, Volume = 0"