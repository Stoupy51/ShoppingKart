
#> shopping_kart:kart/visual_passenger
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/tick/calculations
#

## Conditions if the vehicle have a passenger
scoreboard players set #have_passenger shopping_kart.data 0
execute store success score #have_passenger shopping_kart.data on passengers if entity @s[type=player] run scoreboard players set #have_passenger shopping_kart.data 1

