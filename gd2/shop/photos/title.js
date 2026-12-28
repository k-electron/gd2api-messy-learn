// What the listing title says about amount, set and size, so that no print in a picture contradicts it.
const UNIT = '(?:fl oz|oz|lb|gal|qt|cu ft|count|pieces?|servings?|tablets|softgels|sticks|sheets|varieties|colors|cans|bags|boxes|double rolls|rolls|jars|pairs|pack|doses|shades|vials|items|quarters|skeins|questions|cards|tubes|bottles|pods)';
const OF = new RegExp(`(\\d[\\d,.]*(?:-\\d+| x \\d[\\d,.]*)?)[ -]${UNIT}\\b`, 'i');
const SET = /(?:set of (\d+)|(\d+)[ -](?:pack|pieces?|pairs?|rolls|jars|tubes|bottles|bags|boxes|cans|skeins|pots|paddles)\b|(\d+) x [\d.]+ (?:oz|lb))/i;

/** "15 LB", "108 COUNT", or nothing when the title names no amount. */
export const quantity = (title) => (OF.exec(title)?.[0] ?? '').toUpperCase();
/** How many like things the set holds, or null. */
export function setCount(title) {
  const m = SET.exec(title); if (m) return Number(m[1] ?? m[2] ?? m[3]);
  return /\b(pair|duo)\b/i.test(title) ? 2 : /\btrio\b/i.test(title) ? 3 : null;
}
/** The length in inches that the title promises, or null. Heel, inseam and foam thickness are not the length of the thing. */
export function listedInches(title) {
  const m = /(?<![\d/.-])(\d+(?:\.\d+)?)(?: x \d+(?:\.\d+)?)? (in|ft)\b(?! (?:inseam|heel|foam|suede|pots|phones|lens))/i.exec(title);
  if (!m || /ft \d+ in|up to|for .*in phones/i.test(title)) return null; const n = Number(m[1]) * (m[2].toLowerCase() === 'ft' ? 12 : 1); return n >= 5 && n <= 120 ? n : null;
}
/** The pieces of a suit, costume or pajama set as [family, title], or null. */
export function outfit(family, title) {
  if (!['top', 'coat', 'pants', 'dress'].includes(family) || !/\b(set|suit|costume)\b/i.test(title)) return null;
  if (/costume/i.test(title)) return [['coat', ''], ['pants', ''], ['hat', ''], ['glove', ''], ['boot', '']];
  if (/tankini/i.test(title)) return [['top', 'tank'], ['dress', 'skirt']];
  return [[family === 'pants' ? 'top' : family, family === 'pants' ? 'short sleeve v-neck' : title], ['pants', '']];
}
// Titles that no drawing fits: they are shown as their labelled box. ONLY lists the titles a family's drawing does fit.
const MISFIT = {
  screen: /photo frame/i,
  mobility_aid: /rollator/i,
  keyboard: /mouse/i,
  cat_litter: /top-entry|self-cleaning/i,
  cage: /hard-sided/i,
  building_set: /stacking cups/i,
  board_game: /clock|teasers/i,
  appliance_box: /flat iron|can opener|sewing|die-cutting|jar opener|refrigerator|grinder|food processor|heater|ice maker|multi-styler/i, backpack: /carrier|vest/i, bag: /packing cubes|sling|belt bag/i, baking_tin: /banneton|stoneware/i, bed_linen: /mattress|sleeping bag/i,
  bike_part: /trainer|exerciser/i, blender: /immersion|stand mixer/i, bottle: /antiperspirant|cleaning starter|diffuser/i, cable: /antenna/i, camera: /prime lens|security|dash cam/i, cat_tree: /pads|shelves/i, chair: /kneeler|patio|recliner|high chair|camp/i,
  controller: /grip/i, decor: /balloon|wallpaper|ornament|nativity|vanity/i, dog_bed: /cot bed/i, dog_toy: /chews\b|rope|tug|ring|plush/i, dumbbell: /kettlebell/i,
  gadget: /charging stand|car charger|wall charger|mount\b|face mask|lens kit|fountain|grip|hearing|robot|outlets|smart plugs|chime|jump starter|console|sterilizer|deadbolt|meter kit|alarm|thermometer|trackers|phone with/i,
  glove: /exam|baseball/i, golf: /putting|rangefinder/i, grill: /gas|smoker/i, hat: /bonnet|swim cap|fedora|gloves set/i, headphones: /\bvr\b/i, kettle: /moka|watering/i, lamp: /menorah|diya|solar|strip/i, leash: /harness|collar/i, mat: /blocks|lick|cloths|seat covers/i,
  paint_craft: /canvas|embroidery|diamond|numbers|finger paint/i, pan: /cutting board/i, phone_case: /protector/i, pillow: /neck/i, planter: /grow light|raised|kit/i, pot: /dripper/i, racket: /volleyball|pickleball/i, shelf: /loft|wall shelves|coat rack|laundry|wardrobe/i,
  speaker: /surround|karaoke|radio|subwoofer kit|bookshelf/i, stationery: /marker|bundle/i, storage_box: /hangers|pill|caddy|bathtub|lunch|hamper|tackle|containers?\b|baskets/i, power_tool: /saw/i, swim: /paddle board|kickboard|goggles/i, table: /island|tv stand|ottoman/i, vacuum: /carpet|shop|canister/i,
};
const ONLY = { toy: /truck|car\b/i, tool: /ladder|knife|shears|lopper|pruner|mower|razor|\block\b|duct tape|brush|shovel|broom|mop|trekking|hammer|screwdriver|wrench|spanner|home tool kit/i };
export const boxed = (family, title) => Boolean(title?.trim()) && (MISFIT[family]?.test(title) || (family in ONLY && !ONLY[family].test(title)) || /paint roller|glue gun|staple gun|grabber/i.test(title));
