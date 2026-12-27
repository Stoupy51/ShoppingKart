
#> shopping_kart:kart/effects/forced_acceleration
#
# @executed	at @s
#
# @within	shopping_kart:kart/tick/main
#

# If not no_steering tag, get rotation from player, else keep rotation
execute if entity @s[tag=!shopping_kart.no_steering] on passengers if entity @s[type=player] rotated as @s on vehicle run rotate @s ~ ~

function shopping_kart:kart/effects/full_ahead
function shopping_kart:kart/called_by_player
scoreboard players set #keys shopping_kart.data 0

