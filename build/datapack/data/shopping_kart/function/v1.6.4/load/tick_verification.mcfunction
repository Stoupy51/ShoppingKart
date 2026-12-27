
#> shopping_kart:v1.6.4/load/tick_verification
#
# @within	#minecraft:tick
#

execute if score #shopping_kart.major load.status matches 1 if score #shopping_kart.minor load.status matches 6 if score #shopping_kart.patch load.status matches 4 run function shopping_kart:v1.6.4/tick

