# Circumstances: the fixed list

IDs are shared by `source/circumstances.jsonl`, the phrase bank and the photo renderer. *Photo* is the `subject` of a scene that shows it;
"-" means that it cannot be photographed. *Ends* says how it can stop being true.

| ID | Meaning | Clashes with (as the listing shows it) | Safe example | Photo | Ends |
|---|---|---|---|---|---|
| `wide_feet` | wide feet | shoes in standard or narrow width | wide or adjustable shoes | `foot_bulge` | - |
| `narrow_feet` | narrow feet, heels slip | shoes in wide or roomy fit | narrow, lace-up | `heel_gap` | - |
| `tall` | long torso and legs | regular-length tops, pants, robes | tall or long versions | `short_sleeve` | - |
| `petite` | short, everything drags | regular or long lengths | petite, cropped | `hem_drag` | - |
| `between_sizes` | bigger on the bottom than on top, or between sizes | fitted, non-stretch clothes | stretch, relaxed, wrap | - | weight changes |
| `small_hands` | small hands | large grips, big controllers, gloves for larger hands | compact versions | `hand_scale` | - |
| `big_head` | large head | one-size hats, helmets, over-ear headphones | adjustable XL | - | - |
| `fragrance_sensitive` | headaches or asthma from scent | scented goods | unscented | - | - |
| `wool_itch` | wool itches | wool, mohair, alpaca worn on the skin | cotton, fleece | `red_arm` | - |
| `nickel_allergy` | rash from cheap metal | plated or base-metal jewelry, watches, buckles | titanium, surgical steel, gold | `red_wrist` | - |
| `latex_allergy` | latex | latex or natural rubber | nitrile, silicone | - | - |
| `sleeps_hot` | overheats at night | flannel, fleece, down, memory foam | linen, percale, cooling | - | - |
| `noise_sensitive` | cannot stand loud machines | loud appliances and tools (dB or "powerful motor") | quiet models | - | - |
| `gluten_free` | has to avoid gluten | wheat, barley, ordinary baking mixes | certified gluten free | - | - |
| `no_caffeine` | doctor said no caffeine | caffeinated coffee and tea | decaf, herbal | - | doctor's all-clear |
| `low_sugar` | diabetes in the house | sweets, sugary snacks | sugar free, savoury | - | - |
| `vegan` | no animal products | leather, wool, down, honey, whey | synthetic, plant based | - | - |
| `induction_hob` | induction cooktop | aluminium, copper, glass or ceramic pans not marked for induction | induction-ready pans | `hob_symbol` | moves home |
| `narrow_stairs` | narrow stairs or door, no elevator | large furniture that comes in one piece | flat-packed, small | `tape_door` | moves home |
| `small_apartment` | very little room | bulky furniture, big appliances, large storage | folding, compact | `crowded_room` | moves home |
| `tiny_counter` | hardly any counter space | wide countertop appliances | slim, under-cabinet | `full_counter` | moves home |
| `no_drilling` | lease forbids holes | wall-mounted goods that need screws | adhesive, freestanding | `bare_wall` | buys a home |
| `no_outdoor_space` | no yard or balcony | grills, patio, lawn, large planters | indoor garden kits | - | moves home |
| `old_wiring` | few outlets, breaker trips | appliances above 1,400 W | low power, battery | `outlet_strip` | moves home |
| `weak_wifi` | only 2.4 GHz, poor reception | goods that need 5 GHz or strong Wi-Fi | Bluetooth, Zigbee, offline | `router_far` | new provider |
| `iphone_home` | everyone uses iPhones | Android-only or USB-C-only phone goods | iPhone-compatible | - | switches |
| `android_home` | everyone uses Android | iPhone-only goods | Android-compatible | - | switches |
| `old_tv` | TV without HDMI ARC or smart functions | soundbars and boxes that need HDMI ARC or eARC | optical or Bluetooth | `tv_ports` | buys a TV |
| `no_apps` | refuses gadgets that need an app or account | app-controlled goods | works without an app | - | - |
| `mouthing_toddler` | a small child puts everything in the mouth | small parts, breakable decor, age 3+ | age 0+, silicone | `chewed_corner` | child turns 3 |
| `sleeping_baby` | a baby who wakes at every sound | noisy vacuums, blenders, loud toys | quiet, silent | - | baby turns 1 |
| `heavy_chewer` | dog destroys toys and beds | plush, foam or fabric dog goods | hard rubber, chew-proof | `shredded_toy` | dog dies or ages |
| `big_dog` | a very big dog | small and medium sizes of dog goods | XL | `dog_too_big` | dog dies |
| `picky_cat` | cat refuses anything new | new flavours, covered litter boxes, water fountains | the usual food | `cat_turned_away` | cat dies |
| `helps_parent` | buys for a parent with arthritis | small buttons, tight lids, stiff clasps, on things a mother or father would use | easy grip, large print | `stiff_hands` | parent dies or moves |
| `low_vision` | trouble with small print | small print, small displays | large print, big display | - | operation |
| `back_injury` | cannot lift or bend | heavy things moved by hand (feed, litter, soil, tools, weights, pots) and low beds; not furniture or TVs that stay where the carrier puts them | light, wheeled | `back_brace` | heals |
| `wrist_injury` | one hand in a splint | two-handed tools, weights, stiff handles | one-handed | `wrist_splint` | heals |
| `hates_assembly` | will not build furniture | assembly required | arrives assembled | `loose_parts` | - |
| `hates_synthetics` | feels plastic fabric at once | polyester, acrylic, faux leather | cotton, linen, real leather | - | - |
| `no_plastic_food` | no plastic near food | plastic food storage, bottles, utensils | glass, steel, silicone | - | - |
| `partner_vetoes` | partner sends back big or expensive surprises for the home | decor, furniture, gadgets from $200 | small things | - | separation |
| `orders_to_compare` | orders several and keeps one | clothes, shoes, bedding ordered alone but of a kind they compare | consumables | `two_boxes` | - |
| `one_event` | wears it once for an event | formal wear, party dresses, costumes, party jewelry | everyday clothes | `tag_tucked` | - |

44 kinds. Rates, effects and rules are in `source/circumstances.jsonl`; the reasons for them are in `docs/spec.md`.

## Which products clash

**A clash counts only if a sensible reader who knows the fact and reads the listing would say so.** We decided this as authors of the shop.

**Changed on 28 December 2026, before the first live request.** Every kind was read once more against each of its products with that question,
and what failed was dropped. Nothing was added. Clashing products before and after:

| ID | Before | After | Dropped |
|---|---|---|---|
| back_injury | 59 | 22 | furniture, TVs, large appliances and grills: they stay where the carrier puts them |
| partner_vetoes | 64 | 39 | the limit went from $120 to $200, and the lines now say so ("a couple hundred dollars") |
| helps_parent | 30 | 18 | goods for men, children and pregnancy, gaming, strength training, a makeup set, combat boots, a tripod, a staple gun |
| wool_itch | 19 | 17 | the children's base layer, the comforter with a cotton cover |
| latex_allergy | 12 | 10 | the hair color with latex gloves, the cork sandals |
| big_head | 12 | 10 | two helmets that go up to 61 cm |
| narrow_feet | 13 | 12 | sandals with adjustable buckles |
| small_hands | 12 | 11 | marker pens with a thick grip |
| low_sugar | 12 | 11 | balsamic vinegar |
| small_apartment | 13 | 12 | a crib |
| tiny_counter | 9 | 8 | a cooker 13 in wide; the limit is now 14 in |
| hates_assembly | 44 | 43 | a board game with miniatures to glue |
| no_plastic_food | 11 | 10 | a high chair |
| one_event | 12 | 11 | an engagement ring |

The other 30 kinds are unchanged; the smallest has 8 products. Over all kinds, 1,072 pairs of kind and product became 984.
