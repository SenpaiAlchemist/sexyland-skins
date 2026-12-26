give @s irons_spellbooks:scroll{"irons_spellbooks:spell_container":{spellWheel:0b,mustEquip:0b,maxSpells:1,data:[{locked:1b,id:"furnace_open:zao_kai",index:0,level:5}]},sl_mision:1b,display:{Lore:['{"text": "Horno: Abierto · «Horno: Abierto»", "color": "dark_red", "bold": false, "italic": true}','{"text": "Copiado por Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s furnace_open:kamutoke{sl_mision:1b,display:{Name:'{"text": "Kamutoke, el Rayo", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Señala, y el cielo obedece.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s furnace_open:sukuna_finger{sl_mision:1b,display:{Name:'{"text": "Dedo del Rey (traducción)", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Comerlo cambia la carne. Nadie te obliga.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 5
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 70 20
title @s subtitle {"text":"Horno: Abierto","color":"gold"}
title @s title {"text":"✒ Capítulo XII ✒","color":"dark_purple","bold":true}
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1.0 0.5
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.5 0.7
particle minecraft:enchant ~ ~1.6 ~ 1.4 0.98 1.4 1.0 140 normal @a
particle minecraft:crimson_spore ~ ~1.2 ~ 1.4 0.98 1.4 0.05 60 normal @a
particle minecraft:flame ~ ~0.6 ~ 1.0 0.7 1.0 0.03 30 normal @a
