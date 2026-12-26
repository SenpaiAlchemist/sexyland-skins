give @s furnace_open:sukuna_finger{sl_mision:1b,display:{Name:'{"text": "Dedo del Rey (traducción)", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Comerlo cambia la carne. Nadie te obliga.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 5
give @s furnace_open:black_flash{sl_mision:1b,display:{Name:'{"text": "Destello Negro", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Clic derecho: devuelve un dedo tragado.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s furnace_open:sukuna_haori{sl_mision:1b,display:{Name:'{"text": "Manto Negro del Rey", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "La prenda de quien no tuvo frío jamás.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
give @s furnace_open:sukuna_heian_leggings{sl_mision:1b,display:{Name:'{"text": "Hakama de la Era Antigua", "color": "dark_red", "bold": true, "italic": false}',Lore:['{"text": "Anterior al Cónclave.", "color": "gray", "bold": false, "italic": true}','{"text": "De la colección de Iguin", "color": "dark_purple", "bold": false, "italic": true}']}} 1
stopsound @s record
playsound sexyland:mision.mision_completada record @s ~ ~ ~ 0.8 1
title @s times 10 70 20
title @s subtitle {"text":"El inquilino","color":"gold"}
title @s title {"text":"✒ Capítulo XI ✒","color":"dark_purple","bold":true}
playsound minecraft:item.book.page_turn master @s ~ ~ ~ 1.0 0.5
playsound minecraft:block.respawn_anchor.set_spawn master @s ~ ~ ~ 0.5 0.7
particle minecraft:enchant ~ ~1.6 ~ 1.4 0.98 1.4 1.0 140 normal @a
particle minecraft:crimson_spore ~ ~1.2 ~ 1.4 0.98 1.4 0.05 60 normal @a
particle minecraft:flame ~ ~0.6 ~ 1.0 0.7 1.0 0.03 30 normal @a
