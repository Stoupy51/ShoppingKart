
#> shopping_kart:kart/player_moving
#
# @executed	as @a[gamemode=!spectator,predicate=...] & at @s
#
# @within	shopping_kart:v1.6.2/tick [ as @a[gamemode=!spectator,predicate=...] & at @s ]
#

tag @s add shopping_kart.temp

function shopping_kart:kart/motion_from_input
scoreboard players set #instant_engine_max shopping_kart.data 0

# The rotation is still the player's here, so the kart faces where they look
execute on vehicle if entity @s[tag=!shopping_kart.forced_acceleration,tag=!shopping_kart.no_steering] run rotate @s ~ ~
execute on vehicle if entity @s[tag=!shopping_kart.forced_acceleration] positioned as @s run function shopping_kart:kart/called_by_player

tag @s remove shopping_kart.temp
scoreboard players set #keys shopping_kart.data 0

