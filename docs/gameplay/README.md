# The coast in three iterations

The same beach has served three different purposes. These previews show the background sprites referenced by the production scene and its prefabs. Characters, collision shapes and event triggers are separate layers.

| Original beach | Neri beach | Wrecklight Beach |
| --- | --- | --- |
| ![Cave on the original beach](../media/original.jpg) | ![The second beach with a moored boat](../media/neri.jpg) | ![Wrecklight’s cave and waterfall](../media/wrecklight.jpg) |
| Preserved for comparison | Archived with its routes disabled | Current start of the coastal adventure |

## Seeker and Mango

![Seeker and Mango on the beach after the rescue](../media/mango.jpg)

Seeker wakes in Wrecklight Grotto and reaches the sand alone. Rescuing Mango brings a companion into the journey. The first Tide Core is traded for the red backpack. Brom supplies grenades for opening the path to Crown Pool.

## Reading a boss attack

![Recorded Pearl Beach encounter](../media/pearl.gif)

This silent clip comes from an earlier Pearl Beach playtest. The later encounters below each have their own attack warnings. The HUD banners come from preparing the test profile.

| Breaker Den | Crown Pool |
| --- | --- |
| ![Breaker Den attack](../media/breaker.jpg) | ![Crown Pool attack](../media/crown.jpg) |

## The offshore fight

![The dive circle at Veyr’s court](../media/veyr.jpg)

At Feather Bluff the skull appears once the breach and both offerings are ready. Dodge the bill and cut the stuck flask. Throw a grenade into the intake, avoid the two volleys and shelter from the wind on the refill pad. Leave the circle once the dive locks. A second grenade exposes the collector for the last sword strike.

| Guest test | Observed result |
| --- | --- |
| One missing offering | The portal stayed closed. |
| Normal victory | The refill gave 10 grenades. Two captures left 8. The flask broke once. |
| Forced save rejection | The door stayed closed. Retry saved the victory without a third grenade. |
| Lethal hit | Seeker returned to Feather Bluff with one heart. The next attempt started normally. |
| Return through Glasswater | The tree waited for inspection at Tidegate. |

These tests used the V3 Guest button in Unity Play Mode with prepared progress and scripted positioning. [Selected test records](evidence.txt) show the state changes.

## Where the water goes

![Waterfall on the coast](../media/flow.jpg)

The eastern current feeds the tree after Veyr. Releasing the water into the sea comes later, after Octavian and purification.

## Coast Playtest 01

![Seeker and Mango at Resting Beach with the First Steps banner](../media/resting-beach.jpg)

We tested the coastal changes through Opening V3 and the Guest button in the Unity Editor. We used disposable saves, prepared inventory and scripted positioning to isolate these cases.

| Player action | What happened |
| --- | --- |
| Approach a buried hunter, then enter Starfish Cove | The hunter spent its attempt. The previous patrol shut down as the cove archer and sandfish became active. |
| Try the shell puzzle before paying, then offer a core twice | The early turn failed. Only one core was spent. The route stayed locked until both shrines were solved. |
| Break a remedy jar at one of three hearts | A heart landed on the ground. Health stayed at one until Seeker picked it up, then rose to three. |
| Fight Veyr | Two grenade captures and three sword hits across the fight produced one flask break. The saved victory left eight grenades. |
| Collect the reward after Octavian | The save showed one Moonbag after Mango spoke. Purification waited for confirmation at the altar. |

For the last case we set Octavian to one health before the finishing strike. The next playtest covers the full battle. This playtest covers the development project. It does not certify an Android release or a wallet session.

## Fresh Guest run

On December 28, 2026 we started with an empty Guest save in the production scene in Unity 6000.3.9f1. The test drove the virtual stick, combat controls and dialogue actions. We paused the editor between input sequences and skipped cinematics on retries. Seeker walked the route with the gear earned during play. The save survived multiple deaths and editor restarts.

| Checkpoint | Observed result |
| --- | --- |
| Wrecklight to Crown Pool | Seeker started with three hearts and no weapon. The first core paid for the backpack. Brom supplied ten grenades. The first valid hit on the rocks survived a death. The third opened the pool. |
| Two shrines and Veyr | Each shrine consumed a core. Both puzzles stayed solved after death. Veyr captured two grenades, and the empty pouch refilled to ten in the arena. |
| Normal Octavian | The winning attempt began at full boss health. Four grenades opened four attack windows. Seeker swung the sword four times in each window. Seeker had one grenade left. |
| Recovery and rewards | Reopening Guest before purification preserved the victory and one Moonbag. The chest increased maximum health from three to four. Declining the altar left the spring unchanged. Confirming it restored the spring. The next death led to the city. |

We still need an uninterrupted device playthrough and a separate check of the optional marked arm reward. These observations apply to the private development project. The public source snapshot and the earlier Android package have their own test records.
