
# @template shopping_kart_test:room
# @timeout 100
await score #shopping_kart.loaded load.status matches 1
fill ~ ~ ~ ~8 ~ ~8 minecraft:stone
execute positioned ~4 ~1 ~4 run dummy forced_driver spawn
execute positioned ~4 ~1 ~4 run dummy forced_leaver spawn
execute as forced_driver at @s run function shopping_kart:kart/summon
execute as forced_leaver at @s run function shopping_kart:kart/summon
await entity @a[name=forced_driver,predicate=shopping_kart:has_kart_vehicle]
await entity @a[name=forced_leaver,predicate=shopping_kart:has_kart_vehicle]
execute as forced_driver on vehicle run tag @s add forced.driven
execute as forced_leaver on vehicle run tag @s add forced.empty
ride forced_leaver dismount
dummy forced_leaver leave
rotate forced_driver -90 0
execute as @n[tag=forced.driven] run tp @s ~1.5 ~1 ~2.5 180 0
execute as @n[tag=forced.empty] run tp @s ~1.5 ~1 ~6.5 -90 0
tag @e[tag=forced.driven] add shopping_kart.forced_acceleration
tag @e[tag=forced.empty] add shopping_kart.forced_acceleration

# The driver looks east, so their kart turns that way. The empty one goes on where it faces, its item display being turned around
await delay 20t
execute positioned ~1.5 ~1 ~2.5 run assert entity @n[tag=forced.driven,distance=1..]
execute positioned ~1.5 ~1 ~6.5 run assert entity @n[tag=forced.empty,distance=1..]

