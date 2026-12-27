
# ruff: noqa: E501
# Imports
from beet import Context
from stewbeet import write_function


# Setup kart core functions
def setup_kart_core_functions(ctx: Context) -> None:
	ns: str = ctx.project_id

	write_function(f"{ns}:kart/called_by_player", f"""
tag @s add {ns}.speed_up
execute if entity @s[tag={ns}.no_steering] run function {ns}:kart/effects/full_ahead

function {ns}:kart/tick/calculations
""")

	write_function(f"{ns}:kart/init", f"""
# Add kart nbt
tag @s add {ns}.kart
data modify entity @s Silent set value 1b
execute unless score #is_vulnerable {ns}.data matches 1 run data modify entity @s Invulnerable set value 1b
data modify entity @s DeathLootTable set value "empty"

# Attribute step height to player default (0.6)
attribute @s step_height base set 0.6

# Can Fly tag
execute if score #can_fly {ns}.data matches 1 run tag @s add {ns}.can_fly

# Add kart scoreboard
scoreboard players operation @s {ns}.max_engine = #default_max_engine {ns}.data
scoreboard players operation @s {ns}.collision_factor = #default_collision_factor {ns}.data
scoreboard players operation @s {ns}.restitution = #default_restitution {ns}.data
scoreboard players set @s {ns}.booster_timer 0

# Kart Visual
scoreboard players add #next_id {ns}.id 1
execute if score #model {ns}.data matches 0..1 run tag @s add {ns}.current_kart
execute if score #model {ns}.data matches 0..1 at @s summon item_display run function {ns}:kart/init_visual
execute if score #model {ns}.data matches 0..1 run effect give @s invisibility infinite 0 true
execute if score #model {ns}.data matches 0..1 run tag @s remove {ns}.current_kart
scoreboard players operation @s {ns}.id = #next_id {ns}.id
""")

	write_function(f"{ns}:kart/init_visual", f"""
# Add NBT
tag @s add {ns}.kart_visual
data modify entity @s transformation.translation[1] set value -0.38f
execute if score #model {ns}.data matches 1 run data modify entity @s transformation.scale set value [0.75f,0.75f,0.75f]
execute if score #model {ns}.data matches 1 run data modify entity @s transformation.translation[1] set value -0.07f
data modify entity @s teleport_duration set value 2

# Scoreboard + Model
scoreboard players operation @s {ns}.id = #next_id {ns}.id
item replace entity @s container.0 with golden_hoe[item_model="{ns}:{ns}"]

# Ride the kart
ride @s mount @n[tag={ns}.current_kart,sort=nearest]
""")

	write_function(f"{ns}:kart/kill_safely", f"""
# Unride passengers
execute on passengers if entity @s[tag={ns}.mount] run kill @s
execute on passengers run ride @s dismount

# Teleport to 0 -10000 0 and kill self
tp @s 0 -10000 0
kill @s
""")

	write_function(f"{ns}:kart/mount/clicked", f"""
# Each clicked interaction mounts the player who clicked it, so two clicks in the same tick are both handled
advancement revoke @s only {ns}:mount_kart
execute as @e[type=interaction,tag={ns}.mount,distance=..8] if data entity @s interaction run function {ns}:kart/mount/ride
""")

	write_function(f"{ns}:kart/mount/init", f"""
# A passenger sits 0.87 above a pig's feet, so this box covers the top of the kart
tag @s add {ns}.mount
data merge entity @s {{width:1.2f,height:0.4f}}
ride @s mount @n[tag={ns}.kart,tag={ns}.temp,distance=..0.01]
""")

	write_function(f"{ns}:kart/mount/ride", f"""
# The interaction's target is the last player who right clicked it
execute on target run tag @s add {ns}.clicker
execute on vehicle store success score #success {ns}.data run ride @p[tag={ns}.clicker] mount @s
execute if score #success {ns}.data matches 1 on target at @s run function #{ns}:signals/kart_mounted
execute on target run tag @s remove {ns}.clicker
kill @s
""")

	write_function(f"{ns}:kart/motion_from_input", f"""
# Push along the heading of the kart and to its left, and the number of keys held
scoreboard players set #forward {ns}.data 0
scoreboard players set #left {ns}.data 0
scoreboard players set #keys {ns}.data 0
execute if predicate {ns}:input/forward run scoreboard players add #forward {ns}.data 15000
execute if predicate {ns}:input/forward run scoreboard players add #keys {ns}.data 1
execute if predicate {ns}:input/backward run scoreboard players remove #forward {ns}.data 15750
execute if predicate {ns}:input/backward run scoreboard players add #keys {ns}.data 1
execute if predicate {ns}:input/left run scoreboard players add #left {ns}.data 15000
execute if predicate {ns}:input/left run scoreboard players add #keys {ns}.data 1
execute if predicate {ns}:input/right run scoreboard players remove #left {ns}.data 15000
execute if predicate {ns}:input/right run scoreboard players add #keys {ns}.data 1

# Normalize motion if 2 inputs (divide by 1.41421356237 = sqrt(2))
execute if score #keys {ns}.data matches 2 run function {ns}:kart/normalize_motion
""")

	write_function(f"{ns}:kart/normalize_motion", f"""
# Normalize motion (divide by 1.41421356237 = sqrt(2))
scoreboard players operation #forward {ns}.data *= #10000 {ns}.data
scoreboard players operation #forward {ns}.data /= #14142 {ns}.data

scoreboard players operation #left {ns}.data *= #10000 {ns}.data
scoreboard players operation #left {ns}.data /= #14142 {ns}.data

""")

	write_function(f"{ns}:kart/player_moving", f"""
tag @s add {ns}.temp

function {ns}:kart/motion_from_input
scoreboard players set #instant_engine_max {ns}.data 0

# The rotation is still the player's here, so the kart faces where they look
execute on vehicle if entity @s[tag=!{ns}.forced_acceleration,tag=!{ns}.no_steering] run rotate @s ~ ~
execute on vehicle if entity @s[tag=!{ns}.forced_acceleration] positioned as @s run function {ns}:kart/called_by_player

tag @s remove {ns}.temp
scoreboard players set #keys {ns}.data 0
""")

	write_function(f"{ns}:kart/stop_motion", f"""
scoreboard players set #collision_type {ns}.data 0
execute if score #collision_type {ns}.data matches 0 if score @s {ns}.engine matches 400.. if score @s {ns}.predicted_pos_x matches -2..2 unless score @s {ns}.predicted_pos_z matches -20..20 run scoreboard players set #collision_type {ns}.data 1
execute if score #collision_type {ns}.data matches 0 if score @s {ns}.engine matches 400.. if score @s {ns}.predicted_pos_z matches -2..2 unless score @s {ns}.predicted_pos_x matches -20..20 run scoreboard players set #collision_type {ns}.data 1
# tellraw @a [{{"text":"Collision detector : (","color":"yellow"}},{{"score":{{"name":"@s","objective":"{ns}.predicted_pos_x"}},"color":"aqua"}},{{"text":","}},{{"score":{{"name":"@s","objective":"{ns}.predicted_pos_z"}},"color":"aqua"}},{{"text":")"}}]

# Small collision
execute if score #collision_type {ns}.data matches 0 run scoreboard players operation @s {ns}.motion_x *= #99 {ns}.data
execute if score #collision_type {ns}.data matches 0 run scoreboard players operation @s {ns}.motion_x /= #100 {ns}.data
execute if score #collision_type {ns}.data matches 0 run scoreboard players operation @s {ns}.motion_z *= #99 {ns}.data
execute if score #collision_type {ns}.data matches 0 run scoreboard players operation @s {ns}.motion_z /= #100 {ns}.data
execute if score #collision_type {ns}.data matches 0 run scoreboard players operation @s {ns}.engine *= #99 {ns}.data
execute if score #collision_type {ns}.data matches 0 run scoreboard players operation @s {ns}.engine /= #100 {ns}.data
execute if score #collision_type {ns}.data matches 0 run particle smoke ~ ~1 ~ 1 1 1 0 10 force @a[distance=..50]
execute if score #collision_type {ns}.data matches 0 run playsound block.fire.extinguish block @a ~ ~ ~ .25 0.1

# Large collision
execute if score #collision_type {ns}.data matches 1 run scoreboard players operation @s {ns}.motion_x *= #10 {ns}.data
execute if score #collision_type {ns}.data matches 1 run scoreboard players operation @s {ns}.motion_x /= #100 {ns}.data
execute if score #collision_type {ns}.data matches 1 run scoreboard players operation @s {ns}.motion_z *= #10 {ns}.data
execute if score #collision_type {ns}.data matches 1 run scoreboard players operation @s {ns}.motion_z /= #100 {ns}.data
execute if score #collision_type {ns}.data matches 1 run scoreboard players set @s {ns}.engine 100
execute if score #collision_type {ns}.data matches 1 run particle lava ~ ~ ~ 1 1 1 0 50 force @a[distance=..50]
execute if score #collision_type {ns}.data matches 1 run playsound block.anvil.land block @a ~ ~ ~ 0.05 0.1
""")

	write_function(f"{ns}:kart/summon", f"""
# Tag the current player to ride the new kart
tag @s add {ns}.owner

# Summon the pig
scoreboard players set #model {ns}.data 0
data modify storage {ns}:data ForcedRotation set from entity @s Rotation
execute summon pig at @s run function {ns}:kart/switch_model/init_functions

# Remove the temporary player tag
tag @s remove {ns}.owner
""")

	write_function(f"{ns}:kart/title_actionbar", f"""
# Speed in tenths of a block per second: positions count 10000 per block, and a second has 20 ticks
scoreboard players operation @s {ns}.old_pos_x -= #new_pos_x {ns}.data
scoreboard players operation @s {ns}.old_pos_z -= #new_pos_z {ns}.data
execute store result score #t_first_digits {ns}.data run compute default float {ns}:kart/distance 0.02
scoreboard players operation #t_second_digits {ns}.data = #t_first_digits {ns}.data
scoreboard players operation #t_first_digits {ns}.data /= #10 {ns}.data
scoreboard players operation #t_second_digits {ns}.data %= #10 {ns}.data

scoreboard players operation #t_engine {ns}.data = @s {ns}.engine
execute on passengers if entity @s[type=player] run title @s actionbar [{{"text":"Engine: ","color":"yellow"}},{{"score":{{"name":"#t_engine","objective":"{ns}.data"}},"color":"aqua"}},{{"text":" rpm | Speed: "}},{{"score":{{"name":"#t_first_digits","objective":"{ns}.data"}},"color":"aqua"}},{{"text":","}},{{"score":{{"name":"#t_second_digits","objective":"{ns}.data"}},"color":"aqua"}},{{"text":" blocks/s "}}]

# Reset the old position
scoreboard players operation @s {ns}.old_pos_x = #new_pos_x {ns}.data
scoreboard players operation @s {ns}.old_pos_z = #new_pos_z {ns}.data
""")

	write_function(f"{ns}:kart/visual_passenger", f"""
## Conditions if the vehicle have a passenger
scoreboard players set #have_passenger {ns}.data 0
execute store success score #have_passenger {ns}.data on passengers if entity @s[type=player] run scoreboard players set #have_passenger {ns}.data 1
""")

