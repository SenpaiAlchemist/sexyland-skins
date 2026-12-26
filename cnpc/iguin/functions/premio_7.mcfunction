give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"furnace_open:shadow_dogs",index:0,level:10}]},sl_mision:1b,display:{Lore:['{"text": "Contrato: Perros Divinos · «Horno: Abierto»", "color": "dark_red", "bold": false, "italic": true}','{"text": "Copiado por Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"furnace_open:shadow_nue",index:0,level:10}]},sl_mision:1b,display:{Lore:['{"text": "Contrato: Nue · «Horno: Abierto»", "color": "dark_red", "bold": false, "italic": true}','{"text": "Copiado por Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"furnace_open:shadow_toad",index:0,level:10}]},sl_mision:1b,display:{Lore:['{"text": "Contrato: Sapo · «Horno: Abierto»", "color": "dark_red", "bold": false, "italic": true}','{"text": "Copiado por Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 70 20
title @s subtitle {"text":"Un juego de manos","color":"gold"}
title @s title {"text":"✒ Capítulo VII ✒","color":"dark_purple","bold":true}
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1.0 0.5
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.5 0.7
particle minecraft:enchant ~ ~1.6 ~ 1.4 0.98 1.4 1.0 140 normal @a
particle minecraft:crimson_spore ~ ~1.2 ~ 1.4 0.98 1.4 0.05 60 normal @a
particle minecraft:flame ~ ~0.6 ~ 1.0 0.7 1.0 0.03 30 normal @a
