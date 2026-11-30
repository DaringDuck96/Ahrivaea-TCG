# Art prompt batches for ChatGPT: each prompt makes one 1536x1024 image.
# 'grid' = 2x2 card arts (each quarter is 3:2, the card art window); 'heroes' = side-by-side 3:4 portraits.
import json

STYLE = ("Style for every panel: a painterly, highly detailed dark-fantasy oil painting with dramatic, cinematic "
         "golden-hour lighting, rich colour and gritty texture, like a premium trading-card illustration.")
RULES = ("No text, letters, numbers, logos, signatures, borders or card frames anywhere. Each panel is its own complete "
         "painting that fills its panel edge to edge; keep the main subject centred with a little space around it.")

SETTING = {
 'Warbound': "Setting and palette: crimson war banners, embers and smoke, scorched mountain battlefields under a burning sunset; reds, oranges, iron and gold. Warbound warriors are humans, orcs and ogres.",
 'Farstrider': "Setting and palette: wind-swept skies, sailing airships, storm clouds and sea cliffs; deep blues, silver and white, with sunlight breaking through cloud.",
 'Wildborn': "Setting and palette: ancient overgrown forests, giant roots, moss and wild beasts; deep greens and earthy browns with shafts of warm amber light.",
 'Shadowmarked': "Setting and palette: rain-slick city alleys and rooftops at night, lanterns and fog, daggers and poisons; blacks and deep greys with sickly green and violet highlights. These are living rogues and assassins: no undead, no skeletons.",
 'Oathsong': "Setting and palette: sunlit cathedrals and white stone, dawn light, knights and winged guardians; white, ivory and gold with soft radiant light.",
 'Lorebound': "Setting and palette: candlelit ancient archives, floating books and scrolls, glowing violet runes and ink; purples and deep indigo with warm candle gold.",
}

D = {
 # Warbound
 'war_drummer': "a young war drummer pounding a huge hide drum on a ridge, sticks raised, warriors charging past below",
 'firebrand_bolt': "a battle-mage hurling a crackling bolt of fire from an outstretched hand, sparks streaming",
 'raider_outrider': "a lightly armoured raider galloping at full speed on a lean horse, red scarf streaming, spear lowered",
 'shieldbreaker_brute': "a hulking orc brute smashing through a wooden shield wall with a heavy iron maul, splinters flying",
 'pit_fighter': "a scarred, bare-chested gladiator in a dusty fighting pit with twin short blades, a crowd in shadow behind",
 'battle_cry': "a crowd of warriors roaring with weapons raised beneath a huge crimson banner",
 'sudden_riposte': "a duelist twisting aside from a charging attacker and striking back with a flashing blade",
 'stand_and_fight': "a lone soldier planting her feet and raising her shield against an oncoming charge, dust swirling",
 'banner_sergeant': "a grizzled sergeant in heavy armour holding a tall red banner aloft, shouting orders",
 'ashblade_duelist': "a lithe swordswoman whose sword glows like hot coals, ash drifting around her",
 'warcallers_horn': "an ornate curved war horn of bone and bronze resting on a war table, red tassels, embers in the air",
 'flame_volley': "a wave of flaming arrows arcing across a darkening sky over a battlefield",
 'iron_tusk_charger': "a massive armoured boar with iron-capped tusks charging, an orc rider gripping its reins",
 'ravager_captain': "a brutal orc captain in spiked armour with a cleaver, standing before a burning gate",
 'warpath': "a column of warriors marching along a road of fire and smoke toward a distant fortress",
 'skyfire_wyvern': "a red-scaled wyvern diving through smoke with flame trailing from its jaws",
 'siegebreaker_ogre': "a giant ogre swinging a tree-trunk battering ram into a castle gate",
 'final_assault': "an army surging up a hill in a final charge, banners and fire, a vast sunset behind",
 'emberhorn_dragon': "a great dragon with horns glowing like embers, wings spread, breathing fire over a battlefield",
 'bloodfire_shard': "a glowing blood-red crystal shard pulsing with inner fire, resting on scorched black rock, embers rising",
 'ignara_dragon_queen': "a colossal crimson dragon queen with a crown of flaming horns, perched on a volcanic peak, wings blotting out the sun",
 'red_banner_unfurled': "an enormous tattered crimson war banner unfurling in the wind above a mountain fortress, warriors gathering below",
 'warlord_grimjaw': "a huge one-eyed orc warlord with an iron jaw and a massive cleaver, leading a horde across a battlefield",
 'phoenix_hatchling': "a small phoenix chick bursting from a cracked, glowing egg in a nest of embers",
 # Lorebound
 'apprentice_scribe': "a young scribe hunched over a desk writing by candlelight, faint visions of the future swirling in the ink",
 'glyph_of_hesitation': "a glowing violet rune hanging in the air, freezing a charging warrior mid-stride",
 'inkbound_familiar': "a small winged cat made of living ink perched on an open book, dripping ink",
 'wellspring_seeker': "a robed seeker kneeling at a glowing stone well that holds floating motes of light",
 'archive_sentinel': "a stone guardian statue covered in carved glowing runes, standing guard at a library door",
 'glimpse_the_pages': "the pages of a book flying open in a whirl of light, revealing glimpses of future scenes",
 'the_first_chapter': "an ancient leather-bound book opening for the first time, its first page glowing with violet script",
 'unwritten_answer': "a hand writing a glowing sigil in mid-air that stops a fireball cold",
 'runecarver_adept': "a focused adept carving glowing runes into a stone tablet with a silver chisel",
 'recall_the_lesson': "an elderly teacher pointing at a board of glowing symbols while memories swirl around a student",
 'tome_of_binding': "a heavy iron-clasped tome whose chains of violet light bind a shadowy beast",
 'well_drinker_sage': "an old sage drinking glowing water from a stone well, eyes shining with knowledge",
 'quillstorm': "a storm of hundreds of glowing quills spiralling through a great library hall",
 'glyphwarden_golem': "a towering golem built from stacked books and stone, runes glowing across its body",
 'saga_sunken_library': "a vast library sunken underwater, shelves and books drifting, shafts of light from above",
 'erase_from_history': "a warrior's figure dissolving into drifting letters and ink as a page is wiped clean",
 'stargazer_oracle': "a winged oracle on a tower balcony reading the stars, constellations glowing violet overhead",
 'keeper_of_pages': "an enormous robed keeper among towering shelves, thousands of pages orbiting around them",
 'chronicles_end': "the last page of an enormous chronicle burning with violet fire as the book closes",
 'living_codex': "a giant living book creature with pages like wings and runes for eyes, rising above a library",
 'runestone_shard': "a glowing violet crystal shard carved with runes, resting on an open ancient book in candlelight",
 'ninefold_eye': "a great floating eye made of nine rings of glowing runes, hovering in a dark archive",
 'librarian_oth': "an impossibly old librarian with a long white beard floating among endless shelves, books orbiting him",
 'the_final_page': "a single final page tearing free from a book and erupting with violet light that sweeps across a battlefield",
 # Farstrider
 'cloud_scout': "a young scout gliding through the clouds on a small kite-wing, spyglass in hand",
 'phantom_duelist': "a translucent, ghostly fencer made of mist, rapier raised, shimmering at the edges",
 'second_thoughts': "a gust of wind snatching a spell's sparks out of a mage's hands and scattering them",
 'windward_courier': "a messenger riding a large blue-feathered bird with a satchel of letters, soaring over sea cliffs",
 'skyhook_corsair': "a sky pirate swinging between airships on a grappling hook, cutlass drawn",
 'gust_of_return': "a sudden whirlwind lifting a surprised warrior off his feet and sweeping him away",
 'misdirect': "an illusionist sweeping a cloak as a charging knight strikes a mirage that dissolves into mist",
 'wandering_cartographer': "a traveller in a long coat with rolled maps, standing on a cliff edge sketching distant lands",
 'study_the_winds': "a scholar on a windy tower top reading streams of glowing wind currents",
 'veilstep_rogue': "a cloaked rogue stepping half out of a shimmering curtain of mist, turning invisible",
 'stormglass_seer': "a seer holding a glass orb with a tiny storm inside, lightning reflected in her eyes",
 'counterwind': "a mage throwing up a wall of howling wind that blows an incoming spell apart",
 'compass_far_roads': "an ornate brass and silver compass whose needle glows blue, resting on an old sea chart",
 'sky_sail_privateer': "a privateer captain at the helm of a sleek sailing airship among the clouds",
 'mistweaver': "a sorceress weaving threads of mist into a ghostly double of the warrior beside her",
 'tidal_displacement': "a giant wave sweeping two warriors off a rocky shore",
 'ponder_horizon': "a lone figure sitting on a cliff at dawn, gazing out over an endless sea and sky",
 'thunderhead_roc': "a gigantic roc with storm-grey wings crackling with lightning, flying through thunderclouds",
 'storm_of_leaving': "a vast storm with a spiralling vortex sweeping an army away across a plain",
 'leviathan_far_sky': "a colossal whale-like creature swimming through the clouds, tiny airships beside it",
 'skywind_shard': "a glowing pale-blue crystal shard with wisps of wind swirling around it, floating above a sea of clouds",
 'queen_endless_sky': "a regal winged queen in silver armour hovering above the clouds, storm winds swirling from her outstretched arms",
 'sky_citadel': "a gleaming white citadel floating high above the clouds, waterfalls spilling off its edges",
 'tidebreaker_wyrm': "a sea-blue serpent dragon bursting up out of crashing ocean waves into the sky",
 # Wildborn
 'mossling': "a small, round, moss-covered forest sprite with leaf ears, sitting on a mushroom",
 'thornpup': "a playful wolf pup with thorny vines growing along its back, in a sunlit glade",
 'wild_growth': "glowing golden sap surging up through the roots and trunk of a tree",
 'grove_tender': "a gentle druid watering glowing saplings in a forest clearing",
 'ironbark_bear': "a huge bear with bark-like armour on its hide, rearing up on its hind legs and roaring",
 'pack_stalker': "a lean grey wolf stalking low through ferns, eyes glowing, its pack behind it",
 'sudden_bloom': "flowers and vines exploding into bloom around a warrior, wrapping her in green light",
 'seed_the_earth': "a druid's hand pressing a glowing seed into dark soil, roots spreading outward",
 'hunters_pounce': "a great forest cat leaping from a branch onto its prey, claws out",
 'mossback_tortoise': "an enormous tortoise whose mossy shell carries small trees, plodding through a river",
 'thicket_stalker': "a leopard with leafy camouflage markings creeping through dense thicket",
 'deeproot_druid': "an old druid with roots for legs, grown into the forest floor, eyes closed in meditation",
 'snapping_vines': "thick thorny vines whipping up from the ground and snatching a flying griffin out of the air",
 'grizzled_mauler': "a scarred, massive grizzly bear charging through a forest stream",
 'oakheart_druid': "a tall druid with a staff of living oak, leaves growing from her hair",
 'heart_old_grove': "a giant ancient tree with a glowing green heart visible in its hollow trunk",
 'thornmaw_wyrm': "a huge serpent dragon covered in thorns and bark, its jaws full of wooden spikes",
 'call_of_the_wild': "a druid singing in a moonlit forest as animals gather around her, softly glowing",
 'ancient_of_thorns': "a colossal walking tree giant covered in thorns, towering above the forest canopy",
 'worldroot_colossus': "a mountain-sized colossus formed of roots and earth rising from the ground, a forest on its shoulders",
 'rootheart_shard': "a glowing emerald crystal shard nestled among roots and moss, soft green light",
 'yrsa_heart_wild': "a fierce, wild-haired druid queen with antlers, riding a giant elk, beasts surrounding her",
 'eternal_grove': "a timeless sacred grove of glowing white trees with wolves resting beneath them",
 'awakening_giants': "huge stone-and-moss giants waking up out of the hillsides, earth crumbling off them",
 # Shadowmarked
 'alley_cutpurse': "a nimble young thief slipping a coin purse off a passer-by in a crowded night market",
 'viper_handler': "a hooded figure with a hissing green viper wrapped around her arm",
 'poisoned_dart': "a blowgun dart with a green, dripping tip frozen mid-flight across a dark street",
 'black_market_deal': "two shadowy figures trading a glowing pouch over a crate in a candlelit cellar",
 'shadow_lurker': "a figure crouched motionless in deep shadow under a bridge, only the eyes visible",
 'hired_thug': "a burly thug with a cudgel leaning in a tavern doorway, scarred knuckles",
 'smoke_bomb': "a burst of thick grey smoke filling an alley as a rogue vanishes into it",
 'toxic_coating': "a gloved hand brushing glistening green poison along the edge of a dagger",
 'informant': "a nervous hooded informant whispering into someone's ear in a dim tavern corner",
 'guild_assassin': "an assassin in a dark leather mask crouched on a rooftop ledge with twin daggers",
 'leech_blade_duelist': "a pale duelist with a curved crimson blade that glows as it drinks blood",
 'kiss_of_the_viper': "a viper striking out of the darkness, fangs glinting with venom",
 'trapdoor': "a trapdoor springing open beneath a charging soldier on a cobbled street",
 'nightblade_stalker': "a cloaked stalker dropping from a balcony onto a target below, blade drawn",
 'thieves_guild_hall': "a hidden underground hall full of thieves, maps and stolen treasure, lit by lanterns",
 'toxic_fog': "a sickly green fog rolling through a city street at night, lanterns dimmed",
 'poisonmaster_varr': "an old alchemist poisoner surrounded by bubbling green vials and snakes",
 'assassination': "a single dagger thrust from the shadows behind a guard on a castle wall at night",
 'master_of_whispers': "a masked spymaster seated in shadow, surrounded by whispering cloaked figures",
 'guildmaster_unseen': "a tall guildmaster in a dark cloak whose face is hidden entirely in shadow, coins and daggers on the table",
 'nightglass_shard': "a glowing black glass crystal shard with violet sparks inside, resting on dark velvet",
 'vex_thousand_faces': "a shapeshifting assassin whose face shifts between many masks, daggers in hand",
 'crimson_contract': "a blood-red contract scroll with a wax seal and a dagger stabbed through it",
 'death_from_shadows': "dozens of hidden assassins leaping out of the shadows at once in a moonlit courtyard",
 # Oathsong
 'oathsworn_page': "a young page in a white tabard kneeling to swear an oath, holding a small shield",
 'temple_acolyte': "a robed acolyte lighting candles in a sunlit temple",
 'rally_the_faithful': "townsfolk and a squire gathering beneath a white and gold banner at dawn",
 'shieldmaiden': "a determined shieldmaiden in silver mail holding a large round white shield",
 'choir_cantor': "a singer in white robes leading a choir in a cathedral, golden light streaming in",
 'lancer_of_dawn': "a mounted knight with a long lance charging at sunrise",
 'sanctuary_ward': "a dome of golden light shielding a kneeling soldier from falling arrows",
 'healing_hymn': "a priestess singing over a wounded soldier as soft golden light heals his wounds",
 'call_to_arms': "a row of young squires stepping into line with spears and shields, a knight beside them",
 'knight_silver_oath': "a knight in shining silver armour with a squire at her side, sword held upright",
 'pegasus_rider': "a knight riding a white winged horse through bright clouds",
 'hymn_of_valor': "a golden harp glowing on a cathedral altar, light radiating from its strings",
 'judgment_light': "a beam of blinding white light striking down from the heavens onto a giant monster",
 'paladin_commander': "a paladin commander in gold-trimmed armour pointing his sword forward, leading knights",
 'sanctified_ground': "a circle of glowing holy runes on the ground of a stone courtyard, petals falling",
 'oathbound_guardian': "a towering armoured guardian holding a massive tower shield, soldiers sheltering behind it",
 'last_stand': "a small band of knights holding a castle gate against an overwhelming horde",
 'archon_of_mercy': "a serene winged warrior with outstretched arms, young squires kneeling beneath",
 'wrath_of_dawn': "a blazing sunrise exploding across a battlefield, its light sweeping armies away",
 'seraph_first_song': "a six-winged seraph singing in the sky, rays of light pouring from her voice",
 'dawnlight_shard': "a glowing white-gold crystal shard radiating soft sunlight on a marble altar",
 'solenne_avatar': "a radiant golden avatar of the dawn with wings of light, hovering above a cathedral",
 'eternal_oath': "an ancient stone oath tablet glowing gold, ghostly winged spirits rising around it",
 'dawn_resurrection': "fallen soldiers rising to their feet in golden dawn light on a battlefield",
}

ORDER = {
 'Warbound': ['war_drummer','firebrand_bolt','raider_outrider','shieldbreaker_brute','pit_fighter','battle_cry','sudden_riposte','stand_and_fight','banner_sergeant','ashblade_duelist','warcallers_horn','flame_volley','iron_tusk_charger','ravager_captain','warpath','skyfire_wyvern','siegebreaker_ogre','final_assault','emberhorn_dragon','bloodfire_shard','ignara_dragon_queen','red_banner_unfurled','warlord_grimjaw','phoenix_hatchling'],
 'Farstrider': ['cloud_scout','phantom_duelist','second_thoughts','windward_courier','skyhook_corsair','gust_of_return','misdirect','wandering_cartographer','study_the_winds','veilstep_rogue','stormglass_seer','counterwind','compass_far_roads','sky_sail_privateer','mistweaver','tidal_displacement','ponder_horizon','thunderhead_roc','storm_of_leaving','leviathan_far_sky','skywind_shard','queen_endless_sky','sky_citadel','tidebreaker_wyrm'],
 'Wildborn': ['mossling','thornpup','wild_growth','grove_tender','ironbark_bear','pack_stalker','sudden_bloom','seed_the_earth','hunters_pounce','mossback_tortoise','thicket_stalker','deeproot_druid','snapping_vines','grizzled_mauler','oakheart_druid','heart_old_grove','thornmaw_wyrm','call_of_the_wild','ancient_of_thorns','worldroot_colossus','rootheart_shard','yrsa_heart_wild','eternal_grove','awakening_giants'],
 'Shadowmarked': ['alley_cutpurse','viper_handler','poisoned_dart','black_market_deal','shadow_lurker','hired_thug','smoke_bomb','toxic_coating','informant','guild_assassin','leech_blade_duelist','kiss_of_the_viper','trapdoor','nightblade_stalker','thieves_guild_hall','toxic_fog','poisonmaster_varr','assassination','master_of_whispers','guildmaster_unseen','nightglass_shard','vex_thousand_faces','crimson_contract','death_from_shadows'],
 'Oathsong': ['oathsworn_page','temple_acolyte','rally_the_faithful','shieldmaiden','choir_cantor','lancer_of_dawn','sanctuary_ward','healing_hymn','call_to_arms','knight_silver_oath','pegasus_rider','hymn_of_valor','judgment_light','paladin_commander','sanctified_ground','oathbound_guardian','last_stand','archon_of_mercy','wrath_of_dawn','seraph_first_song','dawnlight_shard','solenne_avatar','eternal_oath','dawn_resurrection'],
 'Lorebound': ['apprentice_scribe','glyph_of_hesitation','inkbound_familiar','wellspring_seeker','archive_sentinel','glimpse_the_pages','the_first_chapter','unwritten_answer','runecarver_adept','recall_the_lesson','tome_of_binding','well_drinker_sage','quillstorm','glyphwarden_golem','saga_sunken_library','erase_from_history','stargazer_oracle','keeper_of_pages','chronicles_end','living_codex','runestone_shard','ninefold_eye','librarian_oth','the_final_page'],
}

HEROES = [
 [('farstrider', "Selene Windward", "a confident sky-sailor captain with windswept hair and a long blue coat, standing at the prow of an airship, storm clouds and sunlight behind her, blues, silver and white"),
  ('wildborn', "Mother Bramblewood", "an ancient, motherly druid with bark-textured skin and a crown of branches and flowers, holding a gnarled staff, deep green forest and amber light around her")],
 [('shadowmarked', "Nyra Vesk, the Quiet Knife", "a calm, dangerous assassin in a dark hooded cloak, half her face in shadow, a slender dagger held low, rainy rooftops at night behind her, blacks with violet highlights"),
  ('oathsong', "Dame Aurelle, First Oath", "a veteran paladin dame in white and gold plate armour, greying hair, holding a longsword upright before her, warm cathedral light behind her")],
 [('lorebound', "The Archivist Ninefold", "a mysterious robed archivist whose face is hidden under a deep hood, nine floating rings of glowing violet runes circling them, an endless candlelit library behind")],
]

POS = ['Top-left', 'Top-right', 'Bottom-left', 'Bottom-right']

def batches(names):
    out = []
    n = 0
    for fac, ids in ORDER.items():
        for g in range(0, len(ids), 4):
            n += 1
            cells = ids[g:g + 4]
            body = " ".join(f"{POS[k]} panel: {D[c]}." for k, c in enumerate(cells))
            prompt = (f"Create one wide landscape image, 1536 x 1024 pixels, divided into a 2 x 2 grid of four separate "
                      f"fantasy card illustrations with thin, straight black lines between the panels. {STYLE} "
                      f"{SETTING[fac]} {RULES} {body}")
            out.append({'batch': n, 'kind': 'grid', 'faction': fac, 'cells': cells, 'names': [names[c] for c in cells], 'prompt': prompt})
    for pair in HEROES:
        n += 1
        if len(pair) == 2:
            prompt = ("Create one wide landscape image, 1536 x 1024 pixels, split down the middle into two separate tall portrait "
                      f"paintings with a thin, straight black line between them. Each is a heroic character portrait from the waist up. {STYLE} {RULES} "
                      f"Left panel: {pair[0][2]}. Right panel: {pair[1][2]}.")
        else:
            prompt = ("Create one tall portrait image, 1024 x 1536 pixels: a heroic character portrait from the waist up. "
                      f"{STYLE} {RULES} The portrait: {pair[0][2]}.")
        out.append({'batch': n, 'kind': 'heroes', 'faction': 'Heroes', 'cells': ['hero:' + h[0] for h in pair], 'names': [h[1] for h in pair], 'prompt': prompt})
    return out

if __name__ == '__main__':
    import sys
    names = json.load(open(sys.argv[1]))
    b = batches(names)
    json.dump(b, open(sys.argv[2], 'w'), indent=1)
    print(len(b), 'prompts;', sum(len(x['cells']) for x in b), 'images;', max(len(x['prompt']) for x in b), 'longest prompt chars')
