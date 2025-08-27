def on_a_pressed():
    global projectile
    music.play(music.melody_playable(music.pew_pew),
        music.PlaybackMode.IN_BACKGROUND)
    projectile = sprites.create_projectile_from_sprite(img("""
        8
        9
        9
        """), Spaceship, 0, -50)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_on_overlap(sprite, otherSprite):
    sprites.destroy(sprite, effects.fire, 500)
    info.change_life_by(-1)
    music.ring_tone(349)
sprites.on_overlap(SpriteKind.enemy, SpriteKind.player, on_on_overlap)

def on_on_overlap2(sprite2, otherSprite2):
    sprites.destroy(otherSprite2, effects.fire, 500)
    music.ring_tone(466)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_on_overlap2)

bad: Sprite = None
projectile: Sprite = None
Spaceship: Sprite = None
effects.star_field.start_screen_effect()
Spaceship = sprites.create(img("""
        . . . . . 8 8 8 . . . . . . . .
        . . . . . 1 1 1 8 8 . . . . . .
        . . . . . 1 8 8 1 1 . . . . . .
        . . . . . 8 8 1 1 8 . . . . . .
        . . . . . . 1 8 8 9 9 9 9 . . .
        . . . . . . 8 9 9 1 1 1 1 9 . .
        . . . . . . 9 1 1 1 1 1 1 9 . .
        . . . . . 9 1 1 1 9 9 1 1 9 . .
        . . . . . 9 1 1 1 9 9 1 1 1 . .
        . . . . . 9 1 1 1 1 1 1 1 5 . .
        . . . . . . 9 1 1 1 1 1 5 . . .
        . . . . . . . 5 5 1 5 5 . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        . . . . . . . . . . . . . . . .
        """),
    SpriteKind.player)
Spaceship.set_position(77, 101)
controller.move_sprite(Spaceship)
info.set_life(3)

def on_update_interval():
    global bad
    bad = sprites.create(img("""
            4 4 4 . . 4 4 4 4 4 . . . . . .
            4 5 5 4 4 5 5 5 5 5 4 4 . . . .
            b 4 5 5 1 5 1 1 1 5 5 5 4 . . .
            . b 5 5 5 5 1 1 5 5 1 1 5 4 . .
            . b d 5 5 5 5 5 5 5 5 1 1 5 4 .
            b 4 5 5 5 5 5 5 5 5 5 5 1 5 4 .
            c d 5 5 5 5 5 5 5 5 5 5 5 5 5 4
            c d 4 5 5 5 5 5 5 5 5 5 5 1 5 4
            c 4 5 5 5 d 5 5 5 5 5 5 5 5 5 4
            c 4 d 5 4 5 d 5 5 5 5 5 5 5 5 4
            . c 4 5 5 5 5 d d d 5 5 5 5 5 b
            . c 4 d 5 4 5 d 4 4 d 5 5 5 4 c
            . . c 4 4 d 4 4 4 4 4 d d 5 d c
            . . . c 4 4 4 4 4 4 4 4 5 5 5 4
            . . . . c c b 4 4 4 b b 4 5 4 4
            . . . . . . c c c c c c b b 4 .
            """),
        SpriteKind.enemy)
    bad.set_position(randint(0, scene.screen_width()), 1)
    bad.follow(Spaceship, 25)
game.on_update_interval(500, on_update_interval)

