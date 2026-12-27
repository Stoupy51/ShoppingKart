# @template shopping_kart_test:room
# @timeout 100
await score #shopping_kart.loaded load.status matches 1
fill ~ ~ ~ ~8 ~ ~8 minecraft:stone
execute positioned ~4 ~1 ~4 run dummy locked_driver spawn
execute as locked_driver at @s run function shopping_kart:kart/summon
await entity @a[name=locked_driver,predicate=shopping_kart:has_kart_vehicle]
execute as locked_driver on vehicle run tag @s add locked.kart
execute as @n[tag=locked.kart] run tp @s ~1.5 ~1 ~4.5 -90 0
scoreboard players set @e[tag=locked.kart] shopping_kart.heading -90000
tag @e[tag=locked.kart] add shopping_kart.no_steering
tag @e[tag=locked.kart] add shopping_kart.forced_acceleration

# Turned as its wandering pig turns it, the kart goes on to the east
await delay 5t
execute as @n[tag=locked.kart] at @s run rotate @s 90 0
await delay 15t
execute positioned ~1.5 ~1 ~4.5 run assert entity @n[tag=locked.kart,distance=1..,y_rotation=-91..-89]
