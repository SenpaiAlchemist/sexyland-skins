stopsound @s record
playsound sexyland:bardo.oda_a_la_alegria record @s ~ ~ ~ 0.8 1
title @s times 10 70 20
title @s subtitle {"text":"— Yami Sukehiro, Capitán de los Toros Negros —","color":"gray","italic":true}
title @s title [{"text":"¡Feliz Navidad, ","color":"red","bold":true},{"selector":"@s","color":"gold","bold":true},{"text":"!","color":"red","bold":true}]
playsound minecraft:block.bell.use master @s ~ ~ ~ 0.7 0.8
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.6 1.0
particle minecraft:snowflake ~ ~3 ~ 2.5 1.75 2.5 0.01 120 normal @a
particle minecraft:end_rod ~ ~1.5 ~ 1.2 0.84 1.2 0.03 40 normal @a
particle minecraft:heart ~ ~2 ~ 0.8 0.5599999999999999 0.8 0 8 normal @a
summon minecraft:firework_rocket ~2 ~1 ~0 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:1b,Flicker:1b,Trail:1b,Colors:[I;16711680,16766720],FadeColors:[I;16777215]}]}}}}
summon minecraft:firework_rocket ~-2 ~1 ~1 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:4b,Flicker:1b,Trail:1b,Colors:[I;1973790,16711680],FadeColors:[I;16766720]}]}}}}
summon minecraft:firework_rocket ~0 ~1 ~-2 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:2b,Flicker:1b,Trail:1b,Colors:[I;65280,16711680],FadeColors:[I;16777215]}]}}}}
