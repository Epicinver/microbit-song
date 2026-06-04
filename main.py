def on_button_pressed_a():
    basic.clear_screen()
    # this is the 1, 2, 3, 4 thing kinda like from garageband
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.HALF))
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.HALF))
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.HALF))
    music.play(music.tone_playable(392, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 140),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G G - ", 140),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C C C F D D D G ", 170),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("E E E A F F F B ", 170),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C C D D E E F F ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("F F E E D D C C ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- - C C D D E E ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("E E D D C C - - ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 103),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G - - ", 127),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- - - - - - - A ", 999),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.create_sound_expression(WaveShape.NOISE,
            1242,
            5000,
            0,
            255,
            1000,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.create_sound_expression(WaveShape.SQUARE,
            5000,
            1242,
            255,
            0,
            1000,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("microbit anthem - by arran hewitt")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    # this is the 1, 2, 3, 4 thing kinda like from garageband
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.HALF))
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.HALF))
    music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.rest(music.beat(BeatFraction.HALF))
    music.play(music.tone_playable(392, music.beat(BeatFraction.WHOLE)),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G - - ", 120),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 140),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G G - ", 140),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C C C F D D D G ", 170),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("E E E A F F F B ", 170),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("C C D D E E F F ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("F F E E D D C C ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- - C C D D E E ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("E E D D C C - - ", 220),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- C5 G - C5 B G - ", 103),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("B A F - A G - - ", 127),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("- - - - - - - A ", 999),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.string_playable("A F E D E G F D ", 166),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.create_sound_expression(WaveShape.NOISE,
            1242,
            5000,
            0,
            255,
            1000,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
    music.play(music.create_sound_expression(WaveShape.SQUARE,
            5000,
            1242,
            255,
            0,
            1000,
            SoundExpressionEffect.NONE,
            InterpolationCurve.LINEAR),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_string("microbit anthem - by arran hewitt")
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_forever():
    basic.show_string("initiate the song via pressing either button (not both)")
    basic.clear_screen()
basic.forever(on_forever)
