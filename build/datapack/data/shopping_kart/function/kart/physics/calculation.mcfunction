
#> shopping_kart:kart/physics/calculation
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/tick/calculations
#

function shopping_kart:kart/physics/get_surface

# Each read or write of an entity's NBT converts it whole, so the kart is read once here and written once in apply_motion
data modify storage shopping_kart:temp kart set from entity @s
execute if entity @s[tag=shopping_kart.no_steering] run function shopping_kart:kart/effects/hold_heading
execute if entity @s[tag=!shopping_kart.no_steering] store result score @s shopping_kart.heading run data get storage shopping_kart:temp kart.Rotation[0] 1000

## Stop motion when predicted position isn't reached
# The push of this tick keeps the engine speed from before the impact
scoreboard players operation #engine shopping_kart.data = @s shopping_kart.engine
execute store result score #new_pos_x shopping_kart.data run data get storage shopping_kart:temp kart.Pos[0] 10000
execute store result score #new_pos_z shopping_kart.data run data get storage shopping_kart:temp kart.Pos[2] 10000
execute store result score #pos_y shopping_kart.data run data get storage shopping_kart:temp kart.Pos[1] 10
execute if score #pos_y shopping_kart.data = @s shopping_kart.old_pos_y run function shopping_kart:kart/physics/check_predictions
scoreboard players operation @s shopping_kart.old_pos_y = #pos_y shopping_kart.data
scoreboard players operation @s shopping_kart.predicted_pos_x = #new_pos_x shopping_kart.data
scoreboard players operation @s shopping_kart.predicted_pos_z = #new_pos_z shopping_kart.data


## Calculate new motion : motion = (player motion * multiplier) + old_motion + booster + collisions
# If player motion is null : motion = old_motion
execute if score @s shopping_kart.collision_factor matches 1.. run function shopping_kart:kart/physics/collisions

scoreboard players set #new_motion_x shopping_kart.data 0
scoreboard players set #new_motion_z shopping_kart.data 0
execute if score #keys shopping_kart.data matches 1.. unless score @s shopping_kart.engine matches 0 run function shopping_kart:kart/physics/engine_motion
scoreboard players operation #new_motion_x shopping_kart.data += @s shopping_kart.motion_x
scoreboard players operation #new_motion_z shopping_kart.data += @s shopping_kart.motion_z
execute if block ~ ~-1 ~ magenta_glazed_terracotta run function shopping_kart:kart/effects/booster
execute store result storage shopping_kart:temp kart.Motion[0] double 0.0000001 run scoreboard players get #new_motion_x shopping_kart.data
execute store result storage shopping_kart:temp kart.Motion[2] double 0.0000001 run scoreboard players get #new_motion_z shopping_kart.data
# tellraw @a {"score":{"name":"#new_motion_x","objective":"shopping_kart.data"},"color":"red"}
# tellraw @a {"score":{"name":"#new_motion_z","objective":"shopping_kart.data"},"color":"blue"}

