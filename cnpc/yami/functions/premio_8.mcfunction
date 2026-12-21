give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"antimagic:demonic_assimilation",index:0,level:1}]},sl_mision:1b,display:{Lore:['{"text":"Lección de Yami Sukehiro","color":"dark_red","italic":true}']}} 1
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 60 20
title @s subtitle {"text":"Asimilación Demoníaca","color":"gold"}
title @s title {"text":"✦ Lección 8 superada ✦","color":"dark_red","bold":true}
playsound minecraft:entity.lightning_bolt.thunder master @s ~ ~ ~ 0.25 1.3
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.6 0.8
particle minecraft:squid_ink ~ ~1 ~ 1.2 0.84 1.2 0.05 70 normal @a
particle minecraft:sweep_attack ~ ~1 ~ 1.2 0.84 1.2 0 10 normal @a
particle minecraft:soul_fire_flame ~ ~0.5 ~ 1.2 0.84 1.2 0.02 40 normal @a
give @s antimagic:five_leaf_grimoire{sl_mision:1b,"irons_spellbooks:spell_container":{spellWheel:1b,mustEquip:1b,maxSpells:8,data:[{id:"antimagic:anti_magic_slash",index:0,level:5,locked:0b},{id:"antimagic:summon_demon_slayer",index:1,level:1,locked:0b},{id:"antimagic:black_ward",index:2,level:5,locked:0b},{id:"antimagic:sword_call",index:3,level:1,locked:0b},{id:"antimagic:summon_demon_dweller",index:4,level:1,locked:0b},{id:"antimagic:black_mantle",index:5,level:1,locked:0b},{id:"antimagic:summon_demon_destroyer",index:6,level:1,locked:0b},{id:"antimagic:demonic_assimilation",index:7,level:1,locked:0b}]},display:{Name:'{"text":"Grimorio de Cinco Hojas · Despertado","color":"dark_red","bold":true,"italic":false}',Lore:['{"text":"El trébol de cinco hojas guarda un demonio.","color":"gray","italic":true}','{"text":"Regalo de Yami Sukehiro · Toros Negros","color":"dark_gray","italic":true}']},Enchantments:[{id:"minecraft:unbreaking",lvl:1s}]} 1
tag @s add sl_toro_negro
summon minecraft:firework_rocket ~1 ~1 ~1 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:1b,Flicker:1b,Trail:1b,Colors:[I;0,11141120],FadeColors:[I;16766720]}]}}}}
summon minecraft:firework_rocket ~-1 ~1 ~-1 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",Count:1b,tag:{Fireworks:{Explosions:[{Type:4b,Flicker:1b,Trail:1b,Colors:[I;11141120],FadeColors:[I;0]}]}}}}
tellraw @a ["",{"text":"🐂 ","color":"dark_red"},{"selector":"@s","color":"gold","bold":true},{"text":" ha superado las ocho lecciones de Yami Sukehiro y es ya un ","color":"gray"},{"text":"Toro Negro","color":"dark_red","bold":true},{"text":". ¡Supera tus límites!","color":"gray","italic":true}]
