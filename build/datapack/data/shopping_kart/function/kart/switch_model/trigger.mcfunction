
#> shopping_kart:kart/switch_model/trigger
#
# @executed	as @a & at @s
#
# @within	shopping_kart:v1.5.0/tick [ as @a & at @s ]
#

# A trigger enabled before the lock still fires once
execute if score #lock_model shopping_kart.data matches 1 run return run scoreboard players reset @s shopping_kart.trigger_model

## Manage trigger value
# If trigger == -1, add 1 to current_model
# If trigger == -2, subtract 1 from current_model
# If trigger == -3, ride the nearest vehicle
# If trigger == -4, get a random value between 0 and 55
# If trigger > 0, set current_model to trigger - 1
execute if score @s shopping_kart.trigger_model matches -1 run scoreboard players add @s shopping_kart.current_model 1
execute if score @s shopping_kart.trigger_model matches -2 run scoreboard players remove @s shopping_kart.current_model 1
execute if score @s shopping_kart.trigger_model matches -3 store success score #success shopping_kart.data run ride @s[predicate=!shopping_kart:has_vehicle] mount @n[tag=shopping_kart.kart]
execute if score @s shopping_kart.trigger_model matches -3 if score #success shopping_kart.data matches 1 run function #shopping_kart:signals/kart_mounted
execute if score @s shopping_kart.trigger_model matches -4 on vehicle store result score #random shopping_kart.current_model run data get entity @s UUID[0]
execute if score @s shopping_kart.trigger_model matches -4 run scoreboard players set #56 shopping_kart.data 56
execute if score @s shopping_kart.trigger_model matches -4 run scoreboard players operation #random shopping_kart.current_model %= #56 shopping_kart.data
execute if score @s shopping_kart.trigger_model matches -4 run scoreboard players operation @s shopping_kart.current_model = #random shopping_kart.current_model
execute if score @s shopping_kart.trigger_model matches 1.. run scoreboard players operation @s shopping_kart.current_model = @s shopping_kart.trigger_model
execute if score @s shopping_kart.trigger_model matches 1.. run scoreboard players remove @s shopping_kart.current_model 1

## Correct model values
execute if score @s shopping_kart.current_model matches ..-1 run scoreboard players set @s shopping_kart.current_model 55
execute if score @s shopping_kart.current_model matches 56.. run scoreboard players set @s shopping_kart.current_model 0
scoreboard players operation #temp shopping_kart.current_model = @s shopping_kart.current_model
scoreboard players add #temp shopping_kart.current_model 1
tellraw @s ["",{"nbt":"ShoppingKart","storage":"shopping_kart:main","interpret":true},{"text":" Current Model: ","color":"dark_green"},{"score":{"name":"#temp","objective":"shopping_kart.current_model"},"color":"green"},{"text":"/","color":"dark_green"},{"text":"56","color":"green"}]

## Change current vehicle
execute if score @s shopping_kart.trigger_model matches -2.. run function shopping_kart:kart/switch_model/main
execute if score @s shopping_kart.trigger_model matches -4 run function shopping_kart:kart/switch_model/main

## Reset trigger value
scoreboard players reset @s shopping_kart.trigger_model

