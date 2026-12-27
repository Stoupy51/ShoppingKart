
#> shopping_kart:kart/motion_from_input
#
# @executed	as @a[gamemode=!spectator,predicate=...] & at @s
#
# @within	shopping_kart:kart/player_moving
#

# Push along the heading of the kart and to its left, and the number of keys held
scoreboard players set #forward shopping_kart.data 0
scoreboard players set #left shopping_kart.data 0
scoreboard players set #keys shopping_kart.data 0
execute if predicate shopping_kart:input/forward run scoreboard players add #forward shopping_kart.data 15000
execute if predicate shopping_kart:input/forward run scoreboard players add #keys shopping_kart.data 1
execute if predicate shopping_kart:input/backward run scoreboard players remove #forward shopping_kart.data 15750
execute if predicate shopping_kart:input/backward run scoreboard players add #keys shopping_kart.data 1
execute if predicate shopping_kart:input/left run scoreboard players add #left shopping_kart.data 15000
execute if predicate shopping_kart:input/left run scoreboard players add #keys shopping_kart.data 1
execute if predicate shopping_kart:input/right run scoreboard players remove #left shopping_kart.data 15000
execute if predicate shopping_kart:input/right run scoreboard players add #keys shopping_kart.data 1

# Normalize motion if 2 inputs (divide by 1.41421356237 = sqrt(2))
execute if score #keys shopping_kart.data matches 2 run function shopping_kart:kart/normalize_motion

