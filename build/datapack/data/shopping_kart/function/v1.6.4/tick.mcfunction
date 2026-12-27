
#> shopping_kart:v1.6.4/tick
#
# @within	shopping_kart:v1.6.4/load/tick_verification
#

# Each action bar is a packet to its driver, so it is refreshed every other tick
execute store success score #refresh_title shopping_kart.data if score #refresh_title shopping_kart.data matches 0

# Detect if a player is moving
execute as @a[gamemode=!spectator,predicate=shopping_kart:input/any,predicate=shopping_kart:has_kart_vehicle] at @s run function shopping_kart:kart/player_moving

# Kart ticking
execute as @e[tag=shopping_kart.kart] at @s run function shopping_kart:kart/tick/main

# Kart visual
execute as @e[tag=shopping_kart.kart_visual] run function shopping_kart:kart/tick/visual

# Detect model change, unless a pack picks the models itself
execute unless score #lock_model shopping_kart.data matches 1 run scoreboard players enable @a shopping_kart.trigger_model
execute as @a unless score @s shopping_kart.trigger_model matches 0 at @s run function shopping_kart:kart/switch_model/trigger

