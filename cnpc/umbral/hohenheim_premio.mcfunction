power grant @s sexyland:umbral_conjuros
learnSpell learn irons_spellbooks:portal
learnSpell learn irons_spellbooks:pocket_dimension
createScroll irons_spellbooks:portal 3
createScroll irons_spellbooks:pocket_dimension 1
tellraw @s ["",{"text":"✦ ","color":"dark_purple"},{"text":"Has aprendido ","color":"light_purple"},{"text":"Portal","color":"gold","bold":true},{"text":" y ","color":"light_purple"},{"text":"Dimensión de Bolsillo","color":"gold","bold":true},{"text":". El umbral obedece a tu voluntad.","color":"light_purple"}]
playsound minecraft:block.end_portal.spawn master @s ~ ~ ~ 0.6 1.2
