
# ruff: noqa: E501
# Imports
import math

from beet import Advancement, BlockTag, ContextFloatProvider, EntityTypeTag, Predicate
from stewbeet import Context, JsonDict, set_json_encoder, write_tag


# Setup json resources (loot tables, predicates, tags, ...)
def setup_resources(ctx: Context) -> None:
	ns: str = ctx.project_id

	json_content: JsonDict

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"vehicle":{"minecraft:entity_tags":{"all_of":[f"{ns}.kart"]}}}}
	ctx.data[ns].predicates["has_kart_vehicle"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_scores","entity":"this","scores":{f"{ns}.id":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#predicate"},"score":f"{ns}.id"}}}
	ctx.data[ns].predicates["has_same_id"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"vehicle":{}}}
	ctx.data[ns].predicates["has_vehicle"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"vehicle":{"nbt":f"{{Tags:[\"{ns}.temp\"]}}"}}}
	ctx.data[ns].predicates["has_vehicle_with_tag"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"passenger":{}}}
	ctx.data[ns].predicates["have_passenger"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"passenger":{"minecraft:entity_type":"minecraft:player"}}}
	ctx.data[ns].predicates["have_player_passenger"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"passenger":{"minecraft:entity_tags":{"all_of":[f"{ns}.mount"]}}}}
	ctx.data[ns].predicates["has_mount_passenger"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"criteria":{"requirement":{"trigger":"minecraft:player_interacted_with_entity","conditions":{"entity":{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:entity_tags":{"all_of":[f"{ns}.mount"]}}}}}},"rewards":{"function":f"{ns}:kart/mount/clicked"}}
	ctx.data[ns].advancements["mount_kart"] = set_json_encoder(Advancement(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"passenger":{"minecraft:entity_type":"minecraft:player","nbt":f"{{Tags:[\"{ns}.temp\"]}}"}}}
	ctx.data[ns].predicates["have_temp_player_passenger"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:location_check","predicate":{"block":{"blocks":["minecraft:water"]}}}
	ctx.data[ns].predicates["in_water"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:any_of","terms":[{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"forward":True}}}},{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"backward":True}}}},{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"left":True}}}},{"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"right":True}}}}]}
	ctx.data[ns].predicates["input/any"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"backward":True}}}}
	ctx.data[ns].predicates["input/backward"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"forward":True}}}}
	ctx.data[ns].predicates["input/forward"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"left":True}}}}
	ctx.data[ns].predicates["input/left"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"type":"minecraft:entity_properties","entity":"this","predicate":{"minecraft:type_specific/player":{"input":{"right":True}}}}
	ctx.data[ns].predicates["input/right"] = set_json_encoder(Predicate(json_content), max_level=-1)

	json_content = {"values":["white_concrete","orange_concrete","magenta_concrete","light_blue_concrete","yellow_concrete","lime_concrete","pink_concrete","gray_concrete","light_gray_concrete","cyan_concrete","purple_concrete","blue_concrete","brown_concrete","green_concrete","red_concrete","black_concrete"]}
	ctx.data[ns].block_tags["kart_surfaces/fast"] = set_json_encoder(BlockTag(json_content))

	json_content = {"values":["ice","packed_ice","blue_ice"]}
	ctx.data[ns].block_tags["kart_surfaces/slippery"] = set_json_encoder(BlockTag(json_content))

	json_content = {"values":["dirt","coarse_dirt","rooted_dirt","farmland","grass_block","mycelium","podzol","sand","red_sand","gravel","clay","snow_block","snow","soul_soil","moss_block","suspicious_sand","suspicious_gravel"]}
	ctx.data[ns].block_tags["kart_surfaces/slow"] = set_json_encoder(BlockTag(json_content))

	json_content = {"values":["soul_sand","mud","mud_brick_slab","mud_brick_stairs","mud_brick_wall","honey_block","slime_block"]}
	ctx.data[ns].block_tags["kart_surfaces/very_slow"] = set_json_encoder(BlockTag(json_content))

	def score(target: str | JsonDict, objective: str) -> JsonDict:
		return {"type":"minecraft:from_int","input":{"type":"minecraft:score","target":target,"score":f"{ns}.{objective}"}}

	# Forward is (-sin, cos) of the yaw and left is (cos, sin)
	yaw: JsonDict = {"type":"minecraft:mul","inputs":[{"type":"minecraft:storage","storage":f"{ns}:temp","path":"kart.Rotation[0]"},math.pi / 180]}
	sin, cos = ({"type":f"minecraft:{function}","input":yaw} for function in ("sin", "cos"))
	forward, left = (score({"type":"minecraft:fixed","name":holder}, "data") for holder in ("#forward", "#left"))
	for name, json_content in (
		("push_x", {"type":"minecraft:sub","left":{"type":"minecraft:mul","inputs":[left,cos]},"right":{"type":"minecraft:mul","inputs":[forward,sin]}}),
		("push_z", {"type":"minecraft:add","inputs":[{"type":"minecraft:mul","inputs":[left,sin]},{"type":"minecraft:mul","inputs":[forward,cos]}]}),
		("distance", {"type":"minecraft:length","inputs":[score("this", "old_pos_x"),score("this", "old_pos_z")]}),
	):
		ctx.data[ns].context_float_providers[f"kart/{name}"] = set_json_encoder(ContextFloatProvider(json_content), max_level=-1)

	for signal in ("kart_spawned", "kart_mounted", "kart_collision", "player_hit"):
		write_tag(f"{ns}:signals/{signal}", ctx.data.function_tags)

	json_content = {"replace":True,"values":["camel","chicken","donkey","happy_ghast","horse","llama","mule","ravager","spider","strider","trader_llama","zombie_horse"]}
	ctx.data["minecraft"].entity_type_tags["dismounts_underwater"] = set_json_encoder(EntityTypeTag(json_content))

