
#> shopping_kart:kart/physics/engine_motion
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/physics/calculation
#

# Define multiplier depending on engine speed & block stepping on
execute if score #surface shopping_kart.data matches 0..1 run scoreboard players set #multiplier shopping_kart.data 10
execute if score #surface shopping_kart.data matches 2 run scoreboard players set #multiplier shopping_kart.data 3
execute if score #surface shopping_kart.data matches 3..4 run scoreboard players set #multiplier shopping_kart.data 1
execute if score #surface shopping_kart.data matches 0 run scoreboard players operation #engine shopping_kart.data /= #20 shopping_kart.data
execute if score #surface shopping_kart.data matches 1 run scoreboard players operation #engine shopping_kart.data /= #15 shopping_kart.data
execute if score #surface shopping_kart.data matches 2 run scoreboard players operation #engine shopping_kart.data /= #120 shopping_kart.data
execute if score #surface shopping_kart.data matches 3 run scoreboard players operation #engine shopping_kart.data /= #30 shopping_kart.data
execute if score #surface shopping_kart.data matches 4 run scoreboard players operation #engine shopping_kart.data /= #60 shopping_kart.data
scoreboard players operation #multiplier shopping_kart.data += #engine shopping_kart.data
execute if score @s shopping_kart.reactor_boost matches 1.. run scoreboard players operation #multiplier shopping_kart.data *= #2 shopping_kart.data

# Turn the push of the keys to where the kart faces
execute store result score #new_motion_x shopping_kart.data run compute default float shopping_kart:kart/push_x
execute store result score #new_motion_z shopping_kart.data run compute default float shopping_kart:kart/push_z
scoreboard players operation #new_motion_x shopping_kart.data *= #multiplier shopping_kart.data
scoreboard players operation #new_motion_z shopping_kart.data *= #multiplier shopping_kart.data

