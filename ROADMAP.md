# Road to the hackathon build

| Milestone | Evidence | Next check |
| --- | --- | --- |
| Guardian checkpoint | [Isolated campaign and Rift victories](docs/gameplay/README.md#a-guardian-checkpoint) | Connect the sailing route and walk the complete approach on a phone |
| Market supplies and crafting | [Mora’s shop and Brom’s equipment paths](docs/gameplay/README.md#the-jade-bell-and-broms-forge) | Test small screens and measure how often players need to sell crafting materials after defeat. |
| Reading and navigation | [Story controls and seven menu destinations](docs/gameplay/README.md#reading-on-the-move) | Check uninterrupted playback and touch targets on an Android phone. |
| Market conversations | [Four shop greetings and the new prompt](docs/gameplay/README.md#faces-of-market-avenue) | Check touch targets, type size and safe areas on Android hardware. |
| Capital walk | [Mango, the Mirador and the seven oaks](docs/gameplay/README.md#a-walk-through-the-capital) | Play the whole walk on an Android phone and check the bridge framing on a narrow display. |
| Kraken at Starfish Cove | [Deck combat](docs/gameplay/README.md#the-morning-star-deck) and [Grenade timing and the Rift rematch](docs/gameplay/README.md#the-kraken-rematch) | Compare first attempts on Android with standard gear. Check the warnings and sword pickup on a narrow screen. |
| Emerald Depths | [Guest route, save and expedition checks](docs/gameplay/README.md#below-the-emerald-forest) | Walk both routes on Android and tune encounter timing with unassisted play. |
| Cardan and the Emerald Tree | [Guest playthrough and Rift checks](docs/gameplay/README.md#cardan-and-the-emerald-tree) | Repeat the route on a phone and check combat timing without assistance. |
| Android opening | [City 1.0.54](docs/gameplay/README.md#returning-to-blue-bird-plaza) and [V3 captures](README.md) | Repeat a cold start on a physical Seeker |
| Eastern steps and coastal channel | [Guest crossing, rewards and camera checks](docs/gameplay/README.md#the-eastern-steps-and-the-coastal-channel) | Repeat the channel exit, altar controls and four-piece heart animation on Android hardware. |
| Sakura Gardens and Moonlit Cemetery | [Two-way Guest walk in Unity](docs/gameplay/README.md#sakura-gardens-and-moonlit-cemetery) | Repeat both river crossings on a phone and finish the side quests from a new save. |
| Daylight and local events | [Guest playtest in Unity](docs/gameplay/README.md#evening-in-the-kingdom) | Check a full cycle, frame time and nighttime combat on a physical Android device. |
| City continuity | [Guest checkpoint migration](docs/gameplay/README.md#returning-to-blue-bird-plaza) | Update an existing installation on a phone and finish the city quests without prepared checkpoints. |
| Rift expeditions | [Guest route and Android 1.0.53](docs/gameplay/README.md#the-rift-at-seeker-harbor) | Play the full encounter on a physical phone with two different loadouts and compare supplies spent. |
| Coastal progression | [One Guest save from the opening to Panda Garden](docs/gameplay/README.md#one-save-from-shipwreck-to-panda-garden) | Repeat on a physical phone, check the optional sword and inspect counterattacks while taking damage |
| City exploration | [Market and plaza playtests](docs/gameplay/README.md#blue-bird-plaza-and-fox-post) | Check dialogue layout, daily rotation and profile changes on device |
| Kingdom paths | [Ranch chase and Guest reloads](docs/gameplay/README.md#kingdom-paths-and-the-ranch-chase) | Repeat on an Android phone and confirm a campaign route to the full shrine requirements. |
| Gallery and garden | [Seeker Eden playtest](docs/gameplay/README.md#seeker-eden) | Verify the fourth and fifth victories when their encounters are playable |
| Sword school and spiral oaks | [Guest playtest](docs/gameplay/README.md#one-peace-and-the-spiral-oaks) | Check combat, touch input and memory use on a physical Android device. |
| Panda Garden | [Stillwater Step and the gallery](docs/gameplay/README.md#stillwater-step-and-the-gallery) | Connect the fourth and fifth distinct Normal victory records. Check two-finger rolling, tracing and pouring on a phone. |
| Astral inventory and city errands | [Guest inventory and reward checks](docs/gameplay/README.md#astral-inventory-and-city-errands) | Test touch targets and the return to gameplay on a physical Android device. |
| Royal Gardens and Blossom Bridge | [Companion checks](docs/gameplay/README.md#royal-gardens-and-blossom-bridge) and [the two royal courts](docs/gameplay/README.md#the-two-royal-courts) | Confirm the courtyard floor artwork and check framing and dialogue on a phone. |
| Residential district | [Public directory and bridge crossing](docs/gameplay/README.md#the-residential-district) | Test search with the phone keyboard. Private visits require a service that checks ownership and permissions. |
| After Six | [Album and Guest recovery](docs/gameplay/README.md#the-kingdom-album) | Check the doorways, cabinets, page turns and Album controls on a physical phone. |
| Solana Mobile | [Devnet adapter](docs/architecture/README.md) | Verify approval, rejection, timeout and reconnect on device |
| Build history | [Android manifest catalog](docs/development-history/README.md) | Pair the next signed package with its exact source revision |

## Before distributing a build

- [ ] Review redistribution rights and exclude signing material, debug symbols and private data.
- [ ] Restore the release source in a clean workspace and validate Unity package and scene references.
- [ ] Run the device checks above and verify save migration and recovery.
- [ ] Build from a clean commit. Record the version code, SHA-256, device results and known issues.
- [ ] Tag the tested revision and attach only the approved APK to its GitHub release.
- [ ] Record a continuous gameplay trailer from that revision.
