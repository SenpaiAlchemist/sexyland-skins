give @s furnace_open:hiten{sl_mision:1b,display:{Name:'{"text": "Hiten, el Tridente", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Quien lo empuña olvida el suelo. Gasta maná al volar.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 70 20
title @s subtitle {"text":"La sed del tridente","color":"gold"}
title @s title {"text":"✒ Capítulo V ✒","color":"dark_purple","bold":true}
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1.0 0.5
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.5 0.7
particle minecraft:enchant ~ ~1.6 ~ 1.4 0.98 1.4 1.0 140 normal @a
particle minecraft:crimson_spore ~ ~1.2 ~ 1.4 0.98 1.4 0.05 60 normal @a
particle minecraft:flame ~ ~0.6 ~ 1.0 0.7 1.0 0.03 30 normal @a
