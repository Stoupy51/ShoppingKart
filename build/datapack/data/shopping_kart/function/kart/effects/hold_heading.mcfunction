
#> shopping_kart:kart/effects/hold_heading
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/physics/calculation
#

# The pig under the kart wanders and turns by itself, so a kart that nobody steers is turned back
execute unless score @s shopping_kart.heading = @s shopping_kart.heading run return run execute store result score @s shopping_kart.heading run data get storage shopping_kart:temp kart.Rotation[0] 1000
execute store result storage shopping_kart:temp kart.Rotation[0] float 0.001 run scoreboard players get @s shopping_kart.heading
data modify entity @s Rotation set from storage shopping_kart:temp kart.Rotation

