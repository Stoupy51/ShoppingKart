
#> shopping_kart:kart/called_by_player
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/player_moving [ positioned as @s run ]
#			shopping_kart:kart/effects/forced_acceleration
#

tag @s add shopping_kart.speed_up
execute if entity @s[tag=shopping_kart.no_steering] run function shopping_kart:kart/effects/full_ahead

function shopping_kart:kart/tick/calculations

