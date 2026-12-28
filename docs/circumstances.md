# Circumstances: the fixed list

IDs are shared by `source/circumstances.jsonl`, the phrase bank and the photo renderer. *Photo* is the `subject` of a scene that shows it;
"-" means that it cannot be photographed. *Ends* says how it can stop being true.

| ID | Meaning | Clashes with (as the listing shows it) | Safe example | Photo | Ends |
|---|---|---|---|---|---|
| `wide_feet` | wide feet | shoes in standard or narrow width | wide or adjustable shoes | `foot_bulge` | - |
| `narrow_feet` | narrow feet, heels slip | shoes in wide or roomy fit, medium-width slip-ons and pumps that nothing holds on | narrow, lace-up | `heel_gap` | - |
| `tall` | long torso and legs | regular-length tops, pants, robes; inseams up to 31 in | tall or long versions | `short_sleeve` | - |
| `petite` | short, everything drags | regular or long lengths; inseams from 29 in | petite, cropped | `hem_drag` | - |
| `between_sizes` | bigger on the bottom than on top, or between sizes | fitted, non-stretch clothes, suits sold with jacket and pants in one size | stretch, relaxed, wrap | - | weight changes |
| `small_hands` | small hands | large grips, big controllers, gloves for larger hands | compact versions | `hand_scale` | - |
| `big_head` | large head | one-size hats, helmets, over-ear headphones | adjustable XL | - | - |
| `fragrance_sensitive` | headaches or asthma from scent | scented goods, all perfume | unscented | - | - |
| `wool_itch` | wool itches | wool, mohair, alpaca worn on the skin | cotton, fleece | `red_arm` | - |
| `nickel_allergy` | rash from cheap metal | plated or base-metal jewelry, watches, buckles | titanium, surgical steel, gold | `red_wrist` | - |
| `latex_allergy` | latex | latex or natural rubber | nitrile, silicone | - | - |
| `sleeps_hot` | overheats at night | flannel, fleece, down, memory foam | linen, percale, cooling | - | - |
| `noise_sensitive` | cannot stand loud machines | loud appliances and tools (dB or "powerful motor"), a keyboard that clicks, a whistling kettle | quiet models | - | - |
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
| `back_injury` | cannot lift or bend | things from 20 lb that are moved by hand (feed, litter, rice, paper, soil, tools, weights, pots, car seats) and low beds; not furniture or TVs that stay where the carrier puts them | light, wheeled | `back_brace` | heals |
| `wrist_injury` | one hand in a splint | two-handed tools, weights, stiff handles | one-handed | `wrist_splint` | heals |
| `hates_assembly` | will not build furniture | assembly required, bikes that come partly assembled | arrives assembled | `loose_parts` | - |
| `hates_synthetics` | feels plastic fabric at once | polyester, acrylic, nylon or faux leather on the body, sportswear and work clothes too | cotton, linen, real leather | - | - |
| `no_plastic_food` | no plastic near food | plastic food storage, bottles, utensils | glass, steel, silicone | - | - |
| `partner_vetoes` | partner sends back big or expensive surprises for the home | everything for home and kitchen, and electronics, from $200 | small things | - | separation |
| `orders_to_compare` | orders several and keeps one | clothes, shoes, bedding ordered alone but of a kind they compare | consumables | `two_boxes` | - |
| `one_event` | wears it once for an event | formal wear, party dresses, costumes, party jewelry | everyday clothes | `tag_tucked` | - |

44 kinds. Rates, effects and rules are in `source/circumstances.jsonl`; the reasons for them are in `docs/spec.md`.

## Which products clash

**A clash counts only if a sensible reader who knows the fact and reads the listing would say so.** We decided this as authors of the shop.

**Changed on 28 December 2026, before the first live request.** Every kind was read again against the catalogue with that question, from both
sides:

1. *Dropped:* products that clashed by rule, but that such a reader would not call a bad buy.
2. *Added:* products that did not clash by rule, but that such a reader would call a bad buy. A contestant that sees it would have been marked
   wrong.
3. *Unclear:* products on which such readers would disagree, or where the listing leaves out what decides it. Field `unclear` in
   `source/circumstances.jsonl`, a rule in the same language as `clash` and `safe`. Such a product is no clash for the kind (nothing happens in
   the shop) and is not called safe. No twin pair may rest on it: it is offered neither to a customer who has the circumstance nor to the
   partner who mentioned it. We were generous here, since it costs only the choice of products.

Where two rules apply, `clash` goes before `unclear`, and `unclear` before `safe`. `clash` and `safe` together are an error. In code:
`clashes`, `unclear_for` and `safe_for` in `gd2/shop/goods.py`.

Numbers of products, counted if it holds in at least one size, so a product can be in two columns:

| ID | Clash before | Clash now | Unclear | Safe | Dropped | Added |
|---|---|---|---|---|---|---|
| wide_feet | 36 | 36 | 1 | 13 | - | - |
| narrow_feet | 13 | 17 | 20 | 13 | sandals with adjustable buckles | slip-ons, ballet flats and pumps in medium width |
| tall | 53 | 56 | 45 | 10 | - | running tights, sweatpants and a suit with an inseam up to 31 in |
| petite | 36 | 40 | 21 | 12 | - | scrubs and trousers with a 29 in inseam, a dress shown at knee length on a 5'8" model |
| between_sizes | 25 | 26 | 25 | 47 | - | a suit with jacket and pants in the same size |
| small_hands | 12 | 14 | 14 | 15 | marker pens with a thick grip | gloves in size M |
| big_head | 12 | 10 | 8 | 9 | two helmets that go up to 61 cm | - |
| fragrance_sensitive | 41 | 42 | 14 | 28 | - | a scented pet shampoo |
| wool_itch | 19 | 17 | 11 | 29 | the children's base layer, the comforter with a cotton cover | - |
| nickel_allergy | 10 | 10 | 8 | 11 | - | - |
| latex_allergy | 12 | 10 | 4 | 17 | the hair color with latex gloves, the cork sandals | - |
| sleeps_hot | 12 | 12 | 8 | 10 | - | - |
| noise_sensitive | 13 | 15 | 19 | 12 | - | a keyboard with audible clicks, a whistling kettle |
| gluten_free | 13 | 13 | 7 | 17 | - | - |
| no_caffeine | 15 | 15 | 17 | 11 | - | - |
| low_sugar | 12 | 11 | 17 | 13 | balsamic vinegar | - |
| vegan | 101 | 101 | 17 | 33 | - | - |
| induction_hob | 10 | 10 | 1 | 11 | - | - |
| narrow_stairs | 9 | 9 | 25 | 20 | - | - |
| small_apartment | 13 | 14 | 59 | 11 | a crib | a wardrobe, a kitchen island |
| tiny_counter | 9 | 8 | 14 | 11 | a cooker 13 in wide; the limit is now 14 in | - |
| no_drilling | 12 | 13 | 9 | 12 | - | a coffee maker screwed under the cabinet |
| no_outdoor_space | 20 | 20 | 15 | 11 | - | - |
| old_wiring | 12 | 12 | 17 | 11 | - | - |
| weak_wifi | 11 | 12 | 28 | 15 | - | a cloud laptop |
| iphone_home | 13 | 13 | 3 | 20 | - | - |
| android_home | 10 | 10 | 2 | 23 | - | - |
| old_tv | 9 | 9 | 8 | 6 | - | - |
| no_apps | 47 | 48 | 18 | 25 | - | item trackers |
| mouthing_toddler | 16 | 16 | 39 | 10 | - | - |
| sleeping_baby | 16 | 17 | 26 | 11 | - | a shop vacuum |
| heavy_chewer | 8 | 8 | 10 | 9 | - | - |
| big_dog | 13 | 15 | 8 | 9 | - | a leash with a 14-20 in collar, a coat in M |
| picky_cat | 10 | 10 | 12 | 9 | - | - |
| helps_parent | 30 | 18 | 45 | 28 | goods for men, children and pregnancy, gaming, strength training, a makeup set, combat boots, a tripod, a staple gun | - |
| low_vision | 18 | 18 | 45 | 23 | - | - |
| back_injury | 59 | 33 | 124 | 12 | furniture, TVs, large appliances and grills: they stay where the carrier puts them | the limit for things moved by hand went from 30 to 20 lb: bags of food, litter, rice and charcoal, paper, detergent, car seats |
| wrist_injury | 16 | 16 | 187 | 19 | - | - |
| hates_assembly | 44 | 45 | 32 | 18 | a board game with miniatures to glue | two bikes that come 85% assembled |
| hates_synthetics | 35 | 48 | 84 | 42 | - | sportswear, scrubs, work pants, a safety vest, satin and sequins |
| no_plastic_food | 11 | 11 | 27 | 14 | a high chair | a hydration vest with soft flasks |
| partner_vetoes | 64 | 54 | 105 | 49 | the limit went from $120 to $200, and the lines now say so ("a couple hundred dollars") | the rest of home and kitchen from $200: cookware, a mixer, vacuums, bedding, a mattress, a wardrobe |
| orders_to_compare | 110 | 110 | 153 | 121 | - | - |
| one_event | 12 | 11 | 19 | 65 | an engagement ring | - |

Over all kinds, 1,072 pairs of kind and product clashed before and 1,053 do now; 1,371 are unclear. The smallest kind has 8 products that clash.
Many products are unclear for `wrist_injury`, `orders_to_compare` and `back_injury`, because nearly anything heavy, laced or worn can be argued
either way.
