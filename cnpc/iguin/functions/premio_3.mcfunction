give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"furnace_open:grid_slash",index:0,level:3}]},sl_mision:1b,display:{Lore:['{"text": "Cuadrícula de Tajos · «Horno: Abierto»", "color": "dark_red", "bold": false, "italic": true}','{"text": "Copiado por Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s furnace_open:sukuna_school_chestplate{sl_mision:1b,display:{Name:'{"text": "Uniforme del Huésped", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Lo llevó un chico con buen corazón.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s furnace_open:sukuna_school_leggings{sl_mision:1b,display:{Name:'{"text": "Pantalón del Huésped", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Todavía huele a pelea de patio.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
stopsound @s record
playsound sexyland:arena.victoria record @s ~ ~ ~ 0.8 1
title @s times 10 70 20
title @s subtitle {"text":"El Escriba sin Ojos","color":"gold"}
title @s title {"text":"Tomo I completado","color":"dark_red","bold":true}
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1.0 0.5
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.5 0.7
particle minecraft:enchant ~ ~1.6 ~ 1.4 0.98 1.4 1.0 140 normal @a
particle minecraft:crimson_spore ~ ~1.2 ~ 1.4 0.98 1.4 0.05 60 normal @a
particle minecraft:flame ~ ~0.6 ~ 1.0 0.7 1.0 0.03 30 normal @a
