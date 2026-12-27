
#> shopping_kart:kart/title_actionbar
#
# @executed	positioned as @s run
#
# @within	shopping_kart:kart/tick/calculations
#

# Speed in tenths of a block per second: positions count 10000 per block, and a second has 20 ticks
scoreboard players operation @s shopping_kart.old_pos_x -= #new_pos_x shopping_kart.data
scoreboard players operation @s shopping_kart.old_pos_z -= #new_pos_z shopping_kart.data
execute store result score #t_first_digits shopping_kart.data run compute default float shopping_kart:kart/distance 0.02
scoreboard players operation #t_second_digits shopping_kart.data = #t_first_digits shopping_kart.data
scoreboard players operation #t_first_digits shopping_kart.data /= #10 shopping_kart.data
scoreboard players operation #t_second_digits shopping_kart.data %= #10 shopping_kart.data

scoreboard players operation #t_engine shopping_kart.data = @s shopping_kart.engine
execute on passengers if entity @s[type=player] run title @s actionbar [{"text":"Engine: ","color":"yellow"},{"score":{"name":"#t_engine","objective":"shopping_kart.data"},"color":"aqua"},{"text":" rpm | Speed: "},{"score":{"name":"#t_first_digits","objective":"shopping_kart.data"},"color":"aqua"},{"text":","},{"score":{"name":"#t_second_digits","objective":"shopping_kart.data"},"color":"aqua"},{"text":" blocks/s "}]

# Reset the old position
scoreboard players operation @s shopping_kart.old_pos_x = #new_pos_x shopping_kart.data
scoreboard players operation @s shopping_kart.old_pos_z = #new_pos_z shopping_kart.data

