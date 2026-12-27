
#> shopping_kart:kart/tick/visual
#
# @executed	as @e[tag=shopping_kart.kart_visual]
#
# @within	shopping_kart:v1.6.4/tick [ as @e[tag=shopping_kart.kart_visual] ]
#

## Kill self if there is no vehicle, but face its back otherwise
execute unless predicate shopping_kart:has_vehicle run return run kill @s
execute on vehicle rotated as @s on passengers if entity @s[tag=shopping_kart.kart_visual] run rotate @s ~180 0

