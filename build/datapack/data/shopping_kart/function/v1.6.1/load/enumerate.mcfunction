
#> shopping_kart:v1.6.1/load/enumerate
#
# @within	#shopping_kart:enumerate
#

# If current major is too low, take this whole version, so an older version's minor and patch do not stay
execute unless score #shopping_kart.major load.status matches 1.. run scoreboard players set #shopping_kart.patch load.status 1
execute unless score #shopping_kart.major load.status matches 1.. run scoreboard players set #shopping_kart.minor load.status 6
execute unless score #shopping_kart.major load.status matches 1.. run scoreboard players set #shopping_kart.major load.status 1

# If current minor is too low, take this minor and its patch (only if major is correct)
execute if score #shopping_kart.major load.status matches 1 unless score #shopping_kart.minor load.status matches 6.. run scoreboard players set #shopping_kart.patch load.status 1
execute if score #shopping_kart.major load.status matches 1 unless score #shopping_kart.minor load.status matches 6.. run scoreboard players set #shopping_kart.minor load.status 6

# If current patch is too low, set it to the current patch (only if major and minor are correct)
execute if score #shopping_kart.major load.status matches 1 if score #shopping_kart.minor load.status matches 6 unless score #shopping_kart.patch load.status matches 1.. run scoreboard players set #shopping_kart.patch load.status 1

