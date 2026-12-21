stopsound @s record
playsound sexyland:bardo.oda_a_la_alegria record @s ~ ~ ~ 0.8 1
title @s times 15 100 30
title @s subtitle {"text":"Aquí y ahora.","color":"gold","italic":true}
title @s title {"text":"¡SUPERA TUS LÍMITES!","color":"dark_red","bold":true}
playsound minecraft:item.totem.use master @s ~ ~ ~ 0.6 1.0
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.8 1.0
particle minecraft:totem_of_undying ~ ~1.5 ~ 1.2 0.84 1.2 0.4 150 normal @a
particle minecraft:squid_ink ~ ~1 ~ 1.4 0.9799999999999999 1.4 0.05 80 normal @a
particle minecraft:snowflake ~ ~4 ~ 3 2.0999999999999996 3 0.01 150 normal @a
summon minecraft:firework_rocket ~2 ~1 ~2 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:1b,Flicker:1b,Trail:1b,Colors:[I;0,11141120],FadeColors:[I;16711680]}]}}}}
summon minecraft:firework_rocket ~-2 ~1 ~2 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:4b,Flicker:1b,Trail:1b,Colors:[I;11141120,0],FadeColors:[I;16766720]}]}}}}
summon minecraft:firework_rocket ~2 ~1 ~-2 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:3b,Flicker:1b,Trail:1b,Colors:[I;16766720],FadeColors:[I;11141120]}]}}}}
summon minecraft:firework_rocket ~-2 ~1 ~-2 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:1b,Flicker:1b,Trail:1b,Colors:[I;0,16711680],FadeColors:[I;16777215]}]}}}}
