<div align="center">

![The Legend of SOLDA — Connect Wallet or Play as Guest](docs/media/title.jpg)

# The Legend of SOLDA

**A pixel-art action adventure for Android · Unity 6 · Solana Devnet**

[Playtest journal](docs/gameplay/README.md) · [Build history](docs/development-history/README.md) · [Wallet architecture](docs/architecture/README.md) · [Roadmap](ROADMAP.md)

</div>

Seeker wakes in a shipwreck grotto. On the beach, a stranded companion needs help. Rescue Mango, trade your first Tide Core for a backpack and learn to use the tide itself against the guardians of the coast.

| Wrecklight Grotto | Offshore Court |
| --- | --- |
| ![Seeker’s first steps in the grotto](docs/media/grotto.jpg) | ![Veyr locks onto a dive target](docs/media/veyr.jpg) |
| Opening V3 on Android | Veyr in Unity Play Mode |

## One beach, three generations

| Original | Neri | Wrecklight |
| --- | --- | --- |
| ![First shore](docs/media/original.jpg) | ![Neri shore](docs/media/neri.jpg) | ![Current shore](docs/media/wrecklight.jpg) |

[Follow the rescue and see how the coast changed →](docs/gameplay/README.md)

[Visit the gallery and cross the red bridge in Panda Garden →](docs/gameplay/README.md#seeker-eden)

[Learn Dodge Roll and walk with Sr Sanchez →](docs/gameplay/README.md#two-visits-to-panda-garden)

[Visit Mora and follow a recipe at Brom’s Forge →](docs/gameplay/README.md#the-jade-bell-and-broms-forge)

[See how the new reading controls work →](docs/gameplay/README.md#reading-on-the-move)

[Meet the shopkeepers of Market Avenue →](docs/gameplay/README.md#faces-of-market-avenue)

[Fight the Kraken on the Morning Star →](docs/gameplay/README.md#the-morning-star-deck)

[Walk through the capital with Mango →](docs/gameplay/README.md#a-walk-through-the-capital)

[Follow the spiral oaks and try the sword school →](docs/gameplay/README.md#one-peace-and-the-spiral-oaks)

[Try the Stillwater Step drill and meet the gallery guests →](docs/gameplay/README.md#stillwater-step-and-the-gallery)

[Explore Magic Paradise](docs/gameplay/README.md#after-six) · [Open the Kingdom album →](docs/gameplay/README.md#the-kingdom-album)

[Find the painters and the residential district →](docs/gameplay/README.md#the-residential-district)

[Watch for fireflies and follow the tide after dark →](docs/gameplay/README.md#evening-in-the-kingdom)

[Walk east from Blossom Bridge to Moonlit Cemetery →](docs/gameplay/README.md#sakura-gardens-and-moonlit-cemetery)

[Follow the eastern steps and revisit the coastal channel →](docs/gameplay/README.md#the-eastern-steps-and-the-coastal-channel)

[Descend into the Emerald Depths →](docs/gameplay/README.md#below-the-emerald-forest)

[Cross the forest and free Aureon →](docs/gameplay/README.md#cardan-and-the-emerald-tree)

[See how older saves return to Blue Bird Plaza →](docs/gameplay/README.md#returning-to-blue-bird-plaza)

[Walk from Seeker Harbor to the castle and temple →](docs/gameplay/README.md#the-two-royal-courts)

[Find Mango on Blossom Bridge →](docs/gameplay/README.md#royal-gardens-and-blossom-bridge)

[Open Astral and meet the neighbors in Blue Bird Plaza →](docs/gameplay/README.md#astral-inventory-and-city-errands)

## A fight you can read

![Pearl Beach gameplay captured during development](docs/media/pearl.gif)

The starfish warn before they attack. Later, Veyr forces a choice between staying close to hit the flask and moving to shelter. In one Guest test we deliberately rejected the victory save. The door stayed shut. Retrying opened it with eight grenades left, exactly what the player had before the failed write.

One new Guest save went from the shipwreck to Panda Garden in Unity. After a defeat and a restart, Seeker still knew how to roll. [Follow the playtest](docs/gameplay/README.md#one-save-from-shipwreck-to-panda-garden).

The city also has a route through Mirador to a sunflower-lined stairway. [See what happened when we abandoned a chase, returned and won it](docs/gameplay/README.md#kingdom-paths-and-the-ranch-chase).

Once the coastal spring is restored, Seeker can face the Kraken again through the harbor Rift. The normal rematch has a tougher guardian and an optional Rusty Sword to recover. [Read the encounter checks](docs/gameplay/README.md#the-kraken-rematch).

[Inspect the playtest records](docs/gameplay/evidence.txt) · [Compare the encounters](docs/gameplay/README.md#reading-a-boss-attack)

## Solana Mobile

Players can start as a guest or connect an Android wallet. The development adapter uses Mobile Wallet Adapter on Devnet and discards stale login replies. [Read the C# adapter and device test plan](docs/architecture/README.md).

## Which version is here?

**Public Unity source** · The [Colosseum milestone](https://github.com/srsanchezsol/Solda/tree/3b47b1ea130a6d1222d052743dd6356b556c3326) is the gameplay baseline in this checkout. Open the repository root with Unity 6000.3.9f1, let packages resolve, then start from `Assets/Intro.unity`.

**Development footage** · Opening V3 and the expanded coast run in a later working project that starts in `Assets/solda backup.unity`. The images above document that work. Checking out the public baseline will reproduce the earlier project.

**Android builds** · [23 distinct package fingerprints](docs/development-history/android.csv) document the archive. No current APK is distributed here. See the [release checklist](ROADMAP.md) and [changelog](CHANGELOG.md).
