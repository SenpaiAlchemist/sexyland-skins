power grant @s sexyland:antimagia_conjuros
give @s antimagic:five_leaf_grimoire{sl_mision:1b,"irons_spellbooks:spell_container":{spellWheel:1b,mustEquip:1b,maxSpells:8,data:[]},display:{Name:'{"text":"Grimorio de Cinco Hojas","color":"dark_red","bold":true,"italic":false}',Lore:['{"text":"El trébol de cinco hojas guarda un demonio.","color":"gray","italic":true}','{"text":"Regalo de Yami Sukehiro · Toros Negros","color":"dark_gray","italic":true}']}} 1
give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"antimagic:anti_magic_slash",index:0,level:5}]},sl_mision:1b,display:{Lore:['{"text":"Lección de Yami Sukehiro","color":"dark_red","italic":true}']}} 1
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 60 20
title @s subtitle {"text":"Tajo Antimagia","color":"gold"}
title @s title {"text":"✦ Lección 1 superada ✦","color":"dark_red","bold":true}
playsound minecraft:entity.lightning_bolt.thunder master @s ~ ~ ~ 0.25 1.3
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.6 0.8
particle minecraft:squid_ink ~ ~1 ~ 1.2 0.84 1.2 0.05 70 normal @a
particle minecraft:sweep_attack ~ ~1 ~ 1.2 0.84 1.2 0 10 normal @a
particle minecraft:soul_fire_flame ~ ~0.5 ~ 1.2 0.84 1.2 0.02 40 normal @a
