
# ruff: noqa: E501
# Imports
from beet import Context
from stewbeet import write_function


# Setup kart tick functions
def setup_kart_tick_functions(ctx: Context) -> None:
	ns: str = ctx.project_id

	write_function(f"{ns}:kart/tick/calculations", f"""
tag @s add {ns}.temp
execute if score #instant_engine_max {ns}.data matches 1 run scoreboard players operation @s {ns}.engine = @s {ns}.max_engine

## Conditions if the vehicle have a passenger
function {ns}:kart/visual_passenger

## Water specification
function {ns}:kart/physics/water

## Physics calculation depending on engine speed, surface, old motion, booster, etc.
function {ns}:kart/physics/calculation

## Apply new motion & update old motion
function {ns}:kart/physics/apply_motion

## An empty kart at rest carries an interaction, so a right click mounts it again
scoreboard players set #mountable {ns}.data 0
execute if score #have_passenger {ns}.data matches 0 if score @s {ns}.motion_x matches -10000..10000 if score @s {ns}.motion_z matches -10000..10000 run scoreboard players set #mountable {ns}.data 1
execute if score #mountable {ns}.data matches 0 on passengers if entity @s[tag={ns}.mount] run kill @s
execute if score #mountable {ns}.data matches 1 unless predicate {ns}:has_mount_passenger summon interaction run function {ns}:kart/mount/init

## Try to predict position after 1 tick (new_pos = old_pos + new_motion)
function {ns}:kart/physics/predict_position

## Title actionbar
execute if score #refresh_title {ns}.data matches 1 if score #have_passenger {ns}.data matches 1 run function {ns}:kart/title_actionbar
scoreboard players operation @s {ns}.old_pos_x = #new_pos_x {ns}.data
scoreboard players operation @s {ns}.old_pos_z = #new_pos_z {ns}.data

# Remove temp tag & Add tag to avoid double calculation
tag @s remove {ns}.temp
tag @s add {ns}.calculated
""")

	write_function(f"{ns}:kart/tick/main", f"""
# Slow down, Speed up engine, refresh booster timer
execute if score @s {ns}.engine matches 1.. unless score @s {ns}.cruise_control matches 1.. run function {ns}:kart/effects/speed_down
execute if score @s {ns}.reactor_boost matches 1.. run particle flame ~ ~ ~ 0.4 0.4 0.4 0 5
execute if score @s {ns}.reactor_boost matches 1.. run scoreboard players remove @s {ns}.reactor_boost 1
execute if entity @s[tag={ns}.speed_up] unless score @s {ns}.cruise_control matches 1.. run function {ns}:kart/effects/speed_up
execute if entity @s[tag={ns}.speed_up] if score @s {ns}.cruise_control matches 1.. run tag @s remove {ns}.speed_up
scoreboard players remove @s[scores={{{ns}.booster_timer=1..}}] {ns}.booster_timer 1

# Forced acceleration
execute if entity @s[tag={ns}.forced_acceleration] run function {ns}:kart/effects/forced_acceleration

# Tick calculations
execute if entity @s[tag=!{ns}.calculated] run function {ns}:kart/tick/calculations
tag @s remove {ns}.calculated

# Add slowness effect
effect give @s slowness infinite 255 true
""")

	write_function(f"{ns}:kart/tick/visual", f"""
## Kill self if there is no vehicle, but face its back otherwise
execute unless predicate {ns}:has_vehicle run return run kill @s
execute on vehicle rotated as @s on passengers if entity @s[tag={ns}.kart_visual] run rotate @s ~180 0
""")

