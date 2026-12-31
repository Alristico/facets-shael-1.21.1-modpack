// Every Compat 2.11.66 emits legacy Botany Pots crops after shael-compat.
// Replace only the audited hedge IDs after the dynamic datapacks load.
ServerEvents.generateData('last', event => {
  const hedges = [
    ['aether', [
      'crystal', 'crystal_fruit', 'decorated_holiday', 'golden_oak', 'holiday', 'skyroot'
    ]],
    ['allthemodium', [
      'ancient', 'demonic', 'soul'
    ]],
    ['ars_nouveau', [
      'blue_archwood', 'green_archwood', 'purple_archwood', 'red_archwood'
    ]],
    ['chipped', [
      'apple_acacia', 'apple_birch', 'apple_dark_oak', 'apple_jungle', 'apple_oak', 'apple_spruce',
      'cherry_acacia', 'cherry_birch', 'cherry_dark_oak', 'cherry_jungle', 'cherry_oak',
      'cherry_spruce', 'dead_acacia', 'dead_birch', 'dead_dark_oak', 'dead_jungle', 'dead_oak',
      'dead_spruce', 'frosted_acacia', 'frosted_birch', 'frosted_dark_oak', 'frosted_jungle',
      'frosted_oak', 'frosted_spruce', 'golden_acacia', 'golden_apple_acacia', 'golden_apple_birch',
      'golden_apple_dark_oak', 'golden_apple_jungle', 'golden_apple_oak', 'golden_apple_spruce',
      'golden_birch', 'golden_cherry_acacia', 'golden_cherry_birch', 'golden_cherry_dark_oak',
      'golden_cherry_jungle', 'golden_cherry_oak', 'golden_cherry_spruce', 'golden_dark_oak',
      'golden_jungle', 'golden_oak', 'golden_spruce', 'magenta_flower_acacia',
      'magenta_flower_birch', 'magenta_flower_dark_oak', 'magenta_flower_jungle',
      'magenta_flower_oak', 'magenta_flower_spruce', 'orange_acacia', 'orange_birch',
      'orange_dark_oak', 'orange_jungle', 'orange_oak', 'orange_spruce', 'red_acacia', 'red_birch',
      'red_dark_oak', 'red_jungle', 'red_oak', 'red_spruce', 'white_flower_acacia',
      'white_flower_birch', 'white_flower_dark_oak', 'white_flower_jungle', 'white_flower_oak',
      'white_flower_spruce'
    ]],
    ['deep_aether', [
      'blue_roseroot', 'conberry', 'cruderoot', 'flowering_blue_roseroot', 'flowering_roseroot',
      'roseroot', 'sunroot', 'yagroot'
    ]],
    ['deeperdarker', [
      'echo'
    ]],
    ['iceandfire', [
      'dreadwood'
    ]],
    ['rats', [
      'pirat'
    ]],
    ['silentgear', [
      'netherwood'
    ]],
    ['twilightforest', [
      'beanstalk', 'canopy', 'dark', 'mining', 'rainbow_oak', 'sorting', 'thorn', 'time',
      'transformation', 'twilight_oak'
    ]],
    ['undergarden', [
      'grongle', 'smogstem', 'wigglewood'
    ]],
  ]

  const seen = { recipes: {}, tables: {}, hedges: {}, leaves: {} }
  const expected = 104

  // Give each crop its own function scope in Rhino, including the ID strings.
  function generateCrop(mod, name) {
    const path = mod + '/' + name
    const hedge = 'everycomp:q/' + path + '_hedge'
    const leaves = mod + ':' + name + '_leaves'
    const table = 'crops/' + path + '_hedge'
    const lootFile = 'shael:loot_table/' + table + '.json'
    const recipeFile = 'everycomp:recipe/q/' + path + '_from_quark_hedge_crop.json'
    if (!Item.exists(hedge) || !Item.exists(leaves)) {
      console.warn('Shael skipped missing hedge or leaves for ' + path)
      return
    }
    if (seen.recipes[recipeFile] || seen.tables[lootFile] || seen.hedges[hedge] || seen.leaves[leaves]) {
      console.error('Shael duplicate hedge pair ' + recipeFile + ' / ' + lootFile + ' / ' + hedge + ' / ' + leaves)
      return
    }

    event.json(lootFile, {
      type: 'minecraft:generic',
      pools: [{ rolls: 1, entries: [{ type: 'minecraft:item', name: leaves }] }]
    })
    event.json(recipeFile, {
      type: 'botanypots:block_derived_crop',
      block: hedge,
      input: { item: hedge },
      soil: { type: 'bookshelf:block_tag', tag: 'minecraft:dirt' },
      grow_time: 1800,
      drops: [{ type: 'botanypots:loot_table', table_id: 'shael:' + table }]
    })
    seen.recipes[recipeFile] = true
    seen.tables[lootFile] = true
    seen.hedges[hedge] = true
    seen.leaves[leaves] = true
  }

  hedges.forEach(group => group[1].forEach(name => generateCrop(group[0], name)))
  Object.keys(seen).forEach(kind => {
    const count = Object.keys(seen[kind]).length
    const message = 'Shael hedge crops submitted ' + count + '/' + expected + ' unique ' + kind
    if (count === expected) console.info(message)
    else console.error(message)
  })
})
