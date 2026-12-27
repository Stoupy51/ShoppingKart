
#> shopping_kart:kart/physics/apply_motion
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/tick/calculations
#

## Apply new motion & update old motion (80% or 96.66% of new motion)
# Depending on the surface, the kart will slide or not
data modify entity @s Motion set from storage shopping_kart:temp kart.Motion
execute unless score #surface shopping_kart.data matches 2 store result score @s shopping_kart.motion_x run data get storage shopping_kart:temp kart.Motion[0] 8000000
execute unless score #surface shopping_kart.data matches 2 store result score @s shopping_kart.motion_z run data get storage shopping_kart:temp kart.Motion[2] 8000000
execute if score #surface shopping_kart.data matches 2 store result score @s shopping_kart.motion_x run data get storage shopping_kart:temp kart.Motion[0] 9777777
execute if score #surface shopping_kart.data matches 2 store result score @s shopping_kart.motion_z run data get storage shopping_kart:temp kart.Motion[2] 9777777

