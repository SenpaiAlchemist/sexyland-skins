give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"antimagic:summon_demon_destroyer",index:0,level:1}]},sl_mision:1b,display:{Lore:['{"text":"Lección de Yami Sukehiro","color":"dark_red","italic":true}']}} 1
give @s antimagic:demon_destroyer_sword{sl_mision:1b,display:{Name:'{"text":"Destructor de Demonios","color":"dark_red","bold":true,"italic":false}',Lore:['{"text":"Una hoja hecha para lo que no debería existir.","color":"gray","italic":true}','{"text":"Regalo de Yami Sukehiro · Toros Negros","color":"dark_gray","italic":true}']}} 1
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 60 20
title @s subtitle {"text":"Invocar: Destructor de Demonios","color":"gold"}
title @s title {"text":"✦ Lección 7 superada ✦","color":"dark_red","bold":true}
playsound minecraft:entity.lightning_bolt.thunder master @s ~ ~ ~ 0.25 1.3
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.6 0.8
particle minecraft:squid_ink ~ ~1 ~ 1.2 0.84 1.2 0.05 70 normal @a
particle minecraft:sweep_attack ~ ~1 ~ 1.2 0.84 1.2 0 10 normal @a
particle minecraft:soul_fire_flame ~ ~0.5 ~ 1.2 0.84 1.2 0.02 40 normal @a
