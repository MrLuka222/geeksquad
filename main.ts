controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    music.play(music.melodyPlayable(music.pewPew), music.PlaybackMode.InBackground)
    projectile = sprites.createProjectileFromSprite(img`
        8 
        9 
        9 
        `, Spaceship, 0, -50)
})
sprites.onOverlap(SpriteKind.Enemy, SpriteKind.Player, function (sprite, otherSprite) {
    sprites.destroy(sprite, effects.fire, 500)
    info.changeLifeBy(-1)
    music.ringTone(349)
})
sprites.onOverlap(SpriteKind.Projectile, SpriteKind.Enemy, function (sprite2, otherSprite2) {
    sprites.destroy(otherSprite2, effects.fire, 500)
    music.ringTone(466)
})
let bad: Sprite = null
let projectile: Sprite = null
let Spaceship: Sprite = null
effects.starField.startScreenEffect()
Spaceship = sprites.create(img`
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
    `, SpriteKind.Player)
Spaceship.setPosition(77, 101)
controller.moveSprite(Spaceship)
info.setLife(3)
game.onUpdateInterval(500, function () {
    bad = sprites.create(img`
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
        `, SpriteKind.Enemy)
    bad.setPosition(randint(0, scene.screenWidth()), 1)
    bad.follow(Spaceship, 25)
})
