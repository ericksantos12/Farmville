ServerEvents.recipes(event => {
    event.shaped(Item.of("minecraft:scaffolding", 4), ["SLS", "S S", "S S"], {
        S: "minecraft:stick",
        L: "minecraft:string"
    }).id("kubejs:construction/scaffolding_from_sticks")
})
