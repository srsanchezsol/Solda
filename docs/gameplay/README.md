# The coast in three iterations

The same beach has served three different purposes. These previews show the background sprites referenced by the production scene and its prefabs. Characters, collision shapes and event triggers are separate layers.

| Original beach | Neri beach | Wrecklight Beach |
| --- | --- | --- |
| ![Cave on the original beach](../media/original.jpg) | ![The second beach with a moored boat](../media/neri.jpg) | ![Wrecklight’s cave and waterfall](../media/wrecklight.jpg) |
| Preserved for comparison | Archived with its routes disabled | Current start of the coastal adventure |

## Seeker and Mango

![Seeker and Mango on the beach after the rescue](../media/mango.jpg)

Seeker wakes in Wrecklight Grotto and reaches the sand alone. Rescuing Mango brings a companion into the journey. The first Tide Core is traded for the red backpack. Brom supplies grenades for opening the path to Crown Pool.

## Walking the coast

In Unity 6000.3.9f1, we opened the production scene through Guest mode and prepared a temporary profile with access to the coast. Each check started near a boundary. Seeker crossed it on foot with directional input at 30 simulation frames per second.

| Route | Result at 2160 × 1080 |
| --- | --- |
| Resting Beach ↔ Pearl Beach ↔ Brom’s Retreat | Four crossings, no position resets |
| Pearl Beach ↔ Bell Heights | Both directions, no position resets |
| Starfish Cove ↔ Lowwater Landing ↔ Coral Pass ↔ Windward Cliffs | Six crossings, no position resets |

On the first pass the camera jumped up to 5.85 world units in one frame between Lowwater and Coral Pass. After both sides used the same ground limits, the largest measured step there was 0.17 in each direction. Seeker moved at most 0.20 units per frame.

At Bell Heights, one notice stayed queued while the two plates played their notes. The puzzle finished with two matches and the Bell Heights notice appeared after the final swing. These checks cover the editor route. Device performance and other save profiles still need testing.

## Sword sweep and travel

The original forward rectangle could hit while the visible sword pointed elsewhere. The active edge now rotates through a 160-degree arc. Between frames, the game checks intermediate blade positions and retains the hit list for the entire swing. The north cut passes over the hood. A second tap can reverse the cut or aim the next attack in a new direction.

In Unity 6000.3.9f1 we used the production Guest entry and simulated mobile controls. The tests used two profiles.

- **Fresh start.** Seeker left the grotto with the wooden sword, performed two attacks in each direction at a simulated 60 fps, and defeated both rescue crabs. All 112 active frames showed an attack pose and a blade.
- **Prepared inventory and access.** At 30 fps, all 16 swings played the eight poses in alternating order. On 128 active frames the wooden sword tip matched the end of the collider within 0.015 world units. A queued north input during an east cut changed the following attack. All eight travel directions measured within 0.02 of the base speed of five units per second. A sword hit awakened each of the three coastal starfish bosses.

These checks cover the editor. They do not establish mobile frame rates, full campaign balance or a new Android build.

## Rapid attack check

A queued swing can start on the same frame the previous swing finishes. The renderer used to wait for a frame at rest. It now reads the start time of the accepted attack for both the body pose and the sword arc.

In Unity 6000.3.9f1, we launched the production scene through Guest mode and prepared a temporary save with the wooden sword, Mango and access to the three nests. On Wrecklight Beach, repeated mobile attack inputs produced four consecutive swings in each cardinal direction.

| Simulation rate | Swings showing all eight poses | Frames with active sword hitbox | Missing attack pose or blade |
| --- | ---: | ---: | ---: |
| 30 fps | 16/16 | 128 | 0 |
| 60 fps | 16/16 | 240 | 0 |

In Pearl Nursery, Breaker Den and Crown Pool, we checked overlapping sprites and triggered each awakening with the sword. The starfish body draws above both travelers and the backpack. The warning effects remain above the body. The test used simulated taps in the editor. It does not measure device performance or verify a new APK.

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

## Seeker Harbor

A confirmed voyage from Lowwater Landing brings Seeker to the pier. Walk north across the compass mosaic and canal bridge, pass between the shops and continue into the plaza. Walk south to reach the same pier and speak to the captain for the return trip.

In Unity 6.3 LTS, temporary Guest profiles with the voyage unlocked exercised this route in the production scene. The original playtest measured an orthographic size of 7.2 in both directions. The [later camera pass](#city-and-coast-camera) widened that view. All four market counters offered their respective interactions. Reloading the recorded checkpoint restored the promenade position. The shore loop paused, resumed and stopped on departure.

These checks used landscape Game views at 1920 × 1080 and 2160 × 1080. Device performance, wallet sessions and purchases remain untested.

## Market Avenue

The walk north from Seeker Harbor now passes through Market Avenue. Seven interactions are available along the street. The general store sells bread and ammunition and buys coastal materials. The first city visit changes where ordinary defeats return the player.

In the production scene on Unity 6.3 LTS with the Android target, an isolated Guest profile walked from the pier to the plaza and back. A bomb, three arrows, bread and a material sale changed the balance from 45 to 36 shards. The checkpoint kept the new balance. Separate defeat checks returned the player with two hearts before reaching town and one heart in town after visiting it.

The coast checks covered shallow-water feedback in seven areas, the archer's ranged attack, a sandfish dodge, a returning crab and the shell channels opening one section at a time. The water now travels away from the roots. Landing after a boss fight kept the camera wide until movement resumed.

The checks used a 2160 × 1080 Game view, temporary Guest saves, staged progression and a mix of game input and direct calls to gameplay handlers. A continuous device playthrough, wallet sessions and final balance still need testing. This entry covers the private development scene and does not certify an Android build.

## Blue Bird Plaza and Fox Post

From the pier, Seeker can walk through the market, cross the plaza and continue north into the civic district. The first Fox Post delivery sends the player across the square and back. The journal follows each handoff.

In Unity 6.3 LTS with the Android target, we reopened the production scene and walked the Guest route in both directions. The route check reached 25 markers from the pier with the visiting character's collision enabled. In Play Mode, all 13 interaction points across the avenue and square offered their intended conversations or services.

Cancelling each handoff left the delivery at its previous step. Completing it advanced the journal and save together. We restored all three checkpoints and reopened a completed Guest save from the title screen. Cancelling deletion preserved an isolated copy. Confirming deletion on test data let a new Guest start at step zero.

We simulated six local days and saw one active crier each day. When the day changed during a speech, the next crier waited for the conversation to finish. A visitor's collision stayed off until Seeker moved clear.

These checks used temporary saves, staged progress and a 2160 × 1080 landscape Game view. Physical Android controls, six real days of rotation and wallet profile changes still need testing. This entry records editor playtests only.

## Seeker Eden

From the harbour, walk through the market to Lina in Blue Bird Plaza, then follow the paving west. Sr Sanchez has three portraits to restore. The loan mirror prepares each match, and a switch outside the gallery completes it. A separate invitation leads north to Solana Sensei.

### What we checked

We reopened the production scene in Unity 6.3 LTS with the Android target and entered Guest mode through Opening V3. We used isolated saves and a 2160 × 1080 landscape Game view. We walked the route in sections and positioned Seeker at individual interaction points for some checks.

- With staged Normal victories, each cancelled switch kept its match. Confirming consumed it once. The third switch opened the gallery and awarded one cap. A saved gallery without the gift receipt also received one cap on return.
- The window display appeared whether the letter arrived before or after the opening. We equipped the cap, reloaded a save and switched back to the hood.
- We completed the Stillwater Step lesson, crossed the red bridge in both directions and resumed at the reading terrace. A collision from Royal Bridge had stopped the first crossing. Each bridge now uses its own district’s collision.
- Rift wins alone left the invitation locked. A single Normal chess win made it available while the gallery was still closed. Deleting a test copy and loading a separate Guest adventure kept their rewards separate.

We staged the victory records instead of replaying each boss. Three distinct Normal wins are currently available. We simulated the fourth and fifth records to check the later reward logic. Physical Android controls and wallet switching still need a device test. This entry documents editor testing and has no associated APK.

## Normal progression

The previous gallery test started with the wins already recorded. This follow-up began in the city with zero wins and followed the quest through all three available Normal encounters in one isolated Guest session.

- We declined a trade, checked the balance, accepted it once and handed out three invitations. The protest sign cycled through three frames and changed at the story cue without any exceptions.
- We checked that the plaza pickup appeared after its clue and disappeared on collection. The journal now points to landmarks players can see and updates as they advance through town.
- After the first encounter, we opened the chest and waited for the first-find animations to finish. We played through the chessboard and town encounters, used all three gallery switches and walked through the open door. The save contained one opening gift.

In a separate session we loaded the earned save, completed the garden lesson and collected the third reward once. A second conversation left its count at one. We also moved a storefront in the editor and checked that its interaction point followed after saving and reopening. We restored the original placement.

All 119 automated checks in the city run passed in the production scene through Opening V3 and Guest mode in Unity 6.3 LTS, with Android selected and a 2160 × 1080 Game view. The test positioned the player between districts and used scripted combat inputs with damage protection in the first encounter. It checks quest progression and persistence. It does not measure combat difficulty, physical touchscreen input or wallet switching. The two later reward thresholds still need their encounters. No APK accompanied this check.

## After Six

Seeker and Mango can walk into Magic Paradise from the same street as the gallery. Its 18 machines use only adventure Shards and free turns. Players can finish restoring the gallery without using a machine or following the new storyline.

We tested the production scene in Unity 6000.3.9f1 with Android selected and a 2160 × 1080 Game view. Opening V3 started Guest mode with isolated copies of earlier saves. The checks placed Seeker near selected interactions, used directional input across both doorways and exercised the automatic walk to each machine.

| Check | Observed in Play mode |
| --- | --- |
| Return with an earlier Normal win | Seeker entered the ruins before accepting the restoration quest. |
| Open the gallery without a spin | The last mirror match armed the third switch. The player received one cap and could switch back to the hood. |
| Interrupt two spins in separate sessions | The story credit survived a restart. A paid result reopened with the same symbols and balance. Closing it caused no second debit. |
| Start with zero Shards | All 18 machines blocked paid spins. The free story turn remained available. |
| Read the Archive | Six entries opened. Replaying both illustrations left the player position, balance and chapter progress unchanged. |
| Start a new Guest adventure | Seeker woke in the grotto without the previous credits, chapters or cap. |

The return visit used a prepared chase outcome. Physical touch controls, audio on a Seeker and switching live wallet profiles remain device checks.

## City and coast camera

In the production scene, Unity 6.3 LTS at 2160 × 1080 loaded separate Guest checkpoints through the title screen. The camera held its arrival view while Seeker stood still and settled after movement. The table gives orthographic half-heights in world units.

| Location | Earlier walking view | Updated walking view |
| --- | ---: | ---: |
| Wrecklight coast | 7.80 | 9.36 |
| Seeker Harbor and market | 7.20 | 9.72 |
| Seeker Eden, gallery and Magic Paradise | 7.20 | 9.72 |

The city uses its own 35% increase. The general increase is 20%. The painted boundary limits the view in smaller rooms. At Tidegate, the camera held 14.115 during a walk away from and back to the starting point. The Guest exit control cleared the star above the doorway.

After saving and reopening the production scene, both street facades shared the same baseline. The first return check stopped walking short of the threshold. A timed walk crossed the Magic Paradise entrance and returned to the street. The original city checkpoint resumed separately. These checks cover the Editor. Physical phone testing remains open.

## Harbor and city artwork

In Unity 6000.3.9f1 with Android selected, we saved and reopened the production scene. We entered Guest from the opening menu at 2160 × 1080 using an isolated city checkpoint. The route started at Captain Oren, crossed the compass and canal, passed between the workshops, and continued through Market Avenue to the Blue Bird podium and Fox Post. We walked back around the koi fountain to Oren using the on-screen stick. The walking camera returned to 9.72.

| Check | Observed in the editor |
| --- | --- |
| Connected streets | The walking grid reached 25 markers with 93 solid obstacles, including the additional guest. |
| Fountain | All 16 water frames played. Pausing held the frame and resuming advanced it. Seeker passed behind the fish and appeared in front of the rim. |
| Harbor | Both boats moved normally and held still with reduced motion enabled. Equipping and removing a companion changed the follower. |
| Interactions | Separate checks at 13 contact points opened and closed dialogue, including the workshops, Fox Post, the bench and the daily speaker. |
| Editing | Reapplying the artwork preserved the placement of a moved orange tree and its collider. We then restored its original location. |

The art pass changed 59 visuals, combined 51 older details into larger illustrations and added 56 supporting layers. The connected district retained its 143 box colliders. The generated images occupy about 115 MiB as raw RGBA. Device memory use and frame rate still need an Android hardware check.

## Royal Gardens and Blossom Bridge

From the Blue Bird podium, walk north between the balconies to reach the Royal Gardens. Follow the road east for Blossom Bridge. Mango offers tips along the way. You can turn them off in the Archive and still meet him at the lookout.

We saved and reopened the production scene in Unity 6000.3.9f1 with Android selected. We used the opening menu to enter Guest at 2160 × 1080. These checks used separate copies of saves at different stages of the adventure.

| Route | What we saw in Play Mode |
| --- | --- |
| Blue Bird Plaza | Seeker and all six rotating speakers fit in the camera frame. The view followed Seeker again on departure. |
| Palace approach | We walked to the fountain, spoke with the visitor and both guards, tried the closed gate and walked back to the plaza. |
| Blossom Bridge | We reached the lookout without taking the tour, reloaded the saved memory and checked both return paths from the residential district and Sakura Grove. |
| Companions | We tried Mango, a hen and an empty slot. Replaying the memory twice returned us to the Archive with the same balance. |
| Gallery | The closed and restored gallery showed different facades. An unavailable reader left the chapter unfinished. After retrying, all six entries were readable and both illustrations replayed. |
| Coast | We crossed between Starfish Cove and Lowwater Landing in both directions at three positions along the path. Movement stayed continuous on all six crossings. |

A second city rebuild preserved the same 1,488 transforms and 204 box colliders. The art revision replaced the former blank layers by retiring 44 redundant details and restoring seven animated lights. The housing system is still pending. Device testing and a new Android build remain separate checks.

## Astral inventory and city errands

Tap the red backpack to see Seeker’s equipment in Astral. **Backpack** opens the full menu, including the Archive. **Close** returns to play from the main Astral screen.

In Blue Bird Plaza, Nell has a problem with a whistle. A second errand sends Seeker to the market fountain. Both are optional. Players can leave a conversation or try another answer.

We tested these changes in the production scene through Opening V3 and Guest in Unity 6000.3.9f1 on macOS. An ammunition grant brought the arrow count from three to four while the inventory was open. The new count and equipped companion survived a restart. With a separate Guest save, both errands paid once and remained complete after a reload. These checks used isolated saves and scripted interaction in the Editor. Physical Android testing remains open.

## Pearl Beach and saved hearts

The Guest playtest used the production scene in Unity 6000.3.9f1 with Android selected. Each run used its own local save. These are Editor observations, with a device run still pending.

| Check | Observation |
| --- | --- |
| Arrive at Pearl Beach | With a 2:1 view, the camera held a wide shot while Seeker stood still. Both edges stayed inside the beach art. Walking brought the camera closer. |
| Climb toward Bell Heights and return | The stairway is narrower than the summit. On the way up and back down, the right edge stayed within the painted strip. |
| Resume a Guest adventure | After the save loaded, the health component used to refill the meter on its first active frame. Returning with one heart now preserves one heart. A separate half-heart fixture kept half a heart. |
| Start a new adventure | Seeker woke in the grotto with three hearts. |

## Tidegate retries

In the normal encounter, follow the rim cue, throw a Star Grenade when the mouth opens and strike while Octavian is stunned. The bar fills during the warning and drains during the action window. The two ink attacks now start their initial delays when combat begins, so breaking jars on the bridge will not use up that time.

The tentacles have two separate contact checks. Seeker can reach a tentacle with a sword from the stone rim. Brushing its invisible sword target used to cost half a heart even on clear stone. Body contact now follows the rendered tentacle. A sideways cut can also reach a smaller enemy without bouncing off the edge of the pool first.

We used the production scene in Unity 6000.3.9f1 on macOS with Android selected, automated inputs and isolated Guest saves.

| Check | Observation |
| --- | --- |
| Walk from the grotto after clearing the coastal gates | Seeker reached Tidegate on foot and entered the shrine. |
| Stop Play while defeated and resume through Opening V3 | Revive returned Seeker and Mango to the tree with two hearts. Nine shards and two grenades remained. |
| Retry with no grenades in the backpack | A shrine pickup supplied a throw. Four sword hits reduced Octavian’s health from 16 to 12. |
| Leave two half hearts uncollected on the bridge | Both were still there on the next visit. Walking over them restored one full heart. |

The final retry started with a wooden sword and zero stored grenades. Seeker defeated both small enemies, used four arena charges and finished with two hearts. We left before collecting the main reward. The chest and Moonbag were still present on re-entry and the boss stayed defeated. The first heart container increased capacity to four. After purifying the spring, Seeker walked back to Captain Oren, declined the first trip and accepted the next one. The ferry reached Seeker Harbor and control returned after the arrival dialogue.

We reopened that save at the harbor, checked the Moonbag icon in Astral and applied lethal damage in a separate copy. The city rule took priority. Seeker returned to Solda Plaza with one heart and 15 of 16 shards. The game rounds the ten percent loss down to whole shards.

In a separate older Guest save, the spring had been restored but the journal still sent Seeker back to Two Rivers. The completed list now reflects the recorded victory. A Window Seat and A Smith on Holiday use portraits of Penny and Brom. Opening the map from either the Tidegate or Octavian entry highlights the shrine entrance. Returning restores the selected quest.

This completed a Guest journey started from a new save across multiple Editor sessions. It included pauses, failed attempts and reloads. Touch controls, uninterrupted play and frame pacing still need a physical Android run.

## The two royal courts

From the pier, cross the canal and head up Market Avenue. Pass the Blue Bird podium on the left. The flower beds mark the walk north to the Sol Tree. Turn west at the roots and cross the footbridge to the fountain. The castle is up the central stairs. For the temple, walk down the east side of the fountain and follow the southern railing west. The rocks on the west side block a direct approach.

We used the production scene in Unity 6000.3.9f1 with Android selected. The Editor session started through the opening menu with a copy of a Guest save that had reached the harbor. Automated joystick input took Seeker to the two courts and back past the opposite side of the podium.

| Check | Result in the Editor |
| --- | --- |
| Wait on the pier, then walk | At 2160 × 1080, the arrival view stayed at an orthographic size of 16.72 with no black side strips. Walking brought it to 9.72. |
| Talk to the visitor and both guards | Each had a separate prompt and portrait. The castle and temple doors stopped Seeker without offering a transition. |
| Check the daily speakers | All six fit in the shot with Seeker. The Moon Show guest collider was active only on Quicks’ turn. |
| Check the six shop contacts | Both tailors responded separately. Buying bread at the general store reduced the balance from 16 shards to 11. |

The speaker and shop checks used separate setups to select each day and position the player at each counter. We tested one purchase. The initial shop layout and the two courts were reapplied to check for duplicates, then the scene was reopened. All 115 city art bindings and ten garden destinations passed the Editor checks.

The existing courtyard floor has the expected dimensions and crop, but its file hash differs from the art manifest. We kept that floor. The supplied source check still flags it. A physical Android playthrough remains pending.

## The residential district

From the blue bird, walk east onto Blossom Bridge and take the north turn. The directory stands between the registry and the gate. Choose **Find**, enter **Lantern** and select **Lantern Cottage** for directions. All four houses are closed. The street and public directory are available to guests. Private visits still require a housing service that can confirm the destination and the visitor’s access.

We started from the opening in Unity 6000.3.9f1 at 2160 × 1080, using a copy of a Guest save that had reached Seeker Harbor. We saved and reopened the production scene and checked it again after a second installation.

| Route | What we checked in Play Mode |
| --- | --- |
| West from Blue Bird Plaza | Seeker crossed the street in both directions with held input and short taps, with and without Mango. Lina responded in the plaza and at her studio. Magic Paradise returned Seeker to the street. |
| North from the plaza | The path reached the Sol Tree, both guards, the visitor and the two sealed gates. Seeker returned to the blue bird by the stairs. |
| North from Blossom Bridge | Seeker reached the four house fronts, used the directory, checked the registry and gate, and walked back to the plaza. The gate stayed closed for a guest without a registered home. |

In a separate check, we set the garden invitation and gallery restoration flags on an isolated save. After a restart, the garden welcome did not repeat. A second gallery visit left exactly one cap in the inventory. Earning those unlocks through the full quest chain and testing touch controls on a physical Android device remain open.

## Walking from Coral Pass to Tidegate

At the north end of Coral Pass, the original camera changed its orthographic half-height by 4.29 world units in one frame. Seeker kept walking. The camera now follows a continuous corridor and eases into the puzzle view. Two strips of the existing paving cover the lower edge of the approach to the tree.

We saved and reopened the production scene in Unity 6000.3.9f1 and launched three isolated Guest runs through the title screen. The checks placed Seeker near each route, then used the movement stick to cross the boundaries. We sampled 3,176 frames at 30 simulated frames per second, including 34 crossings in both directions and quick reversals.

| Check | Result |
| --- | --- |
| Hammock, Pearl Beach and Brom’s Retreat | The neighbouring crab or clam stayed visible. Only enemies in the occupied stretch could attack. |
| Coral Pass to Windward Cliffs | On the repeated 18:9 northbound approach the largest single-frame zoom change was 0.161 world units. Seeker moved at most 0.20 units per frame. |
| Windward Cliffs to Tidegate | The camera stayed within the painted ground at 16:9, 18:9 and 20:9. The settled view included the tree in all three projections. |

The Android player scripts compiled. These were Editor checks with simulated camera aspects. A physical Android playtest remains open.

## Two visits to Panda Garden

Walk north between the shops on Artists’ Lane. The Ancient Bamboo Scroll opens the training route even before Seeker wins a Rug Seller match. Sr Sanchez offers a separate walk after the first Normal win. You can learn Dodge Roll before accepting his invitation, or leave the lesson for another day.

### Guest playtest

We reopened the production scene in Unity 6.3 LTS with the Android target and started Guest mode through Opening V3. We used isolated adventures with prepared encounter and inventory states.

| Check | What happened |
| --- | --- |
| First Normal chest | Opening the chest twice produced one scroll. The heart and crystal remained available. Mango pointed Seeker toward Sensei. |
| Return to practice | Missing a swing earned no progress. We saved after one successful roll, reopened the adventure and finished the remaining two. The fourth control stayed available after another restart. |
| Rapid input | Eight rapid presses produced one roll of 114 design pixels and spent no magic. A wall stopped a second roll early, and taking damage interrupted another. |
| Returning player | A prior shield receipt restored one scroll. Loading the same adventure again kept the count at one. A different equipped skill stayed in place. |
| Walk and replay | We walked to the bridge before learning the roll. In a separate adventure with the roll unlocked, we deferred the invitation, accepted it later and restarted at the painting. Both characters walked back to the stand. Opening the picture from the Archive left the save revision unchanged. |

The original chest check began with a prepared victory. The next playtest covered the fight and the journey to the garden together.

## From Octavian to Panda Garden

We started the production scene in Unity 6.3 LTS with Android selected and resumed a Guest adventure at Tidegate. The playtest used automated movement, combat and dialogue inputs. Seeker lost once, tried again and beat Normal Octavian with one heart left. In the same session, Seeker opened the chest, sailed to the harbor, ran city errands and learned Dodge Roll at Panda Garden with zero Rug Seller victories.

### What changed for the player

- The scroll appears in Key Items. After three successful practice rolls, Astral lists Dodge Roll under Skills → Techniques. The roll spends no magic and leaves the equipped skill alone.
- The journal keeps the local destination when the world map points to a larger region. The tracker has a dark background. Mango’s inventory portrait uses the travelling companion’s blink frames.
- The apothecary displays prices in shards. In a follow-up check, cancelling kept the ingredient. Trading spent one tentacle. After Seeker drank the potion, two quick refill presses spent 16 shards once.

### A spare Tide Core

The trade described here was part of an earlier build. See [A new carnival ticket](#a-new-carnival-ticket) for the current price.

The three coastal cores pay for the backpack and two altars. A starfish rematch could previously succeed on its reward roll and leave nothing to collect. The game now saves a successful drop with the daily victory and credits it on pickup.

For the rematch check we moved the previous nest dates back one day in an isolated Guest copy. We fought at Crown Pool, reopened the save before pickup and found one core on the ground and zero in the bag. Collecting it raised the balance to one. In separate interaction checks we positioned Seeker near the city residents. Cancelling the offer kept the core. Accepting it consumed one and the cart issued three invitations.

We delivered all three invitations, collected the pass from the paving beside the flowerpot and entered the Balloonsville arena. A second check confirmed that the pass stayed hidden until the clue. At 2:1, the Guest exit and Pause buttons left the boss instructions and health bar clear. This check stopped during the first phase.

The fight-to-garden run began at a checkpoint. A fresh adventure in one sitting, wallet profiles and physical Android controls remain to be tested.

## The Kingdom album

The collector now turns through eight hand-drawn views on the walk to Panda Garden. The gallery and Blue Bird Plaza use illustrated papers with separate controls to turn a page or pin a note. In Astral, **Archive** opens the reading room. **Album** shows the paintings earned in that adventure. The Archive keeps the fictional story, historical material and source links on separate tabs.

### What survived a restart

We ran the production scene in Unity 6000.3.9f1 with Android selected. Opening V3 loaded isolated Guest saves. The checks used automated inputs and positioned Seeker near some encounters between segments.

- **Combat and rewards.** We defeated Normal Balloonsville with the wooden sword using movement and attack inputs. After picking up one of four rewards, we restarted and returned to the chest. Only the three remaining rewards appeared. Collecting them left one recorded win. We then accepted the invitation, crossed the red bridge and walked back to the stand.
- **Training.** A separate save had the scroll and zero successful rolls. Three successful dodges unlocked Dodge Roll independently of the invitation.
- **Gallery and plaza.** An existing Guest save had already earned all three gallery restorations. We played the conversations, interrupted the final reading after two notes and confirmed the story was still unfinished on reload. Completing it made the noticeboard readable. We opened all six Archive entries and cycled through the ten paintings.

The runs cover separate checkpoints. A continuous fresh adventure, on-device touch controls and wallet profiles still need testing. This update ships documentation only.

## Stillwater Step and the gallery

Ben’s original guide stays on the board beside his signed correction. In the gallery, Seeker can invite three people back for another show. The first spot goes to the one who chased him.

In Panda Garden, follow the leaf to the koi and try the training post. Each swing gives you one attempt. A miss leaves your earlier success intact. Two successful steps finish the lesson. Dodge Roll keeps its own control.

### What we checked in Unity

We reopened the production scene in Unity 6000.3.9f1 with Android selected. Opening V3 loaded separate Guest saves. Automation positioned Seeker at the interaction points and used the game’s dialogue, combat and inventory controls.

| Check | Result |
| --- | --- |
| Blue Bird Plaza | We advanced through Ben’s workshop ledger, receipt, departure and speech, then read the signed notice on the board. |
| Gallery | With no completed chase the ledger stayed blank. With a completed chase the pursuer came first. We lifted the painting and opened the new Album entry. |
| Practice | One Normal seller left the lesson locked. The drill accepted two steps on different swings. Repeating an input on the same swing produced no extra success. |
| Skill | A sidestep kept Seeker facing north. Magic fell from 20 to 15. A second immediate attempt failed and left 15. |
| Jade Reed | At three wins we resumed the pocket interaction, rolled across the bridge and equipped the tunic. Sensei required another distinct Normal win for the next visit. |

### Later visits under test

The current campaign records three distinct Normal Rug Seller victories. We supplied two more records in isolated test saves to exercise the later visits. These tests do not establish a route to those rewards in a fresh campaign.

We interrupted the drawing after two strokes and resumed at the third. We also stopped Play after pouring the right cup. On restart it remained full. Pouring the left cup completed the pair. A second tea visit left one copy of each reward. Astral opened all 21 Album entries in that test save. Removing the cloak revealed the tunic underneath.

Android player scripts compiled. A continuous new adventure, physical Android touch controls and wallet profiles remain untested in this pass.

## The Jade Bell and Brom’s Forge

Mora remembers the sound of Seeker’s footsteps. Stop at the general store on Market Avenue for bread, ammunition and magic. The stock follows the abilities Seeker has unlocked. The Witch still handles bottled potions.

After a city revival, arrive with at most one heart and fewer than five shards. Mora offers one glass of milk for that defeat. Seeker drinks it there and recovers one heart. Selling spare materials takes a separate confirmation. Mark a recipe at Brom’s Forge and the shop highlights how many of each ingredient Brom needs.

### Checks in the production scene

We saved and reopened the scene in Unity 6000.3.9f1 with Android selected. We used isolated Guest saves, staged inventory and health conditions, and exercised the in-game controls.

| Check | Observed result |
| --- | --- |
| Drink the milk and reload | Seeker kept two hearts and three shards. Returning to one heart without another defeat did not unlock a second glass. |
| Return after another defeat | Two separate revivals with four shards each unlocked a new glass. A third revival with 90 shards did not. |
| Sell two boss drops | The balance went from 3 to 11. Replaying the confirmation did not pay out twice. A sale over the 999-shard limit was refused. |
| Restock | Seeker refilled magic, bought one arrow and one grenade, then ate bread. The balance went from 80 to 51. |
| Restore a sword | The missing material blocked restoration. With the recipe complete, the balance went from 74 to 24. Only the next form became visible. |
| Craft boots | Brom used the required materials once and offered to equip the new pair. |
| Forge Popblade | The initial mold took four latex and two thread. The next upgrade took three latex and one thread. |

These checks cover the editor. Physical Android input and a full campaign playthrough remain unverified.

### Mora at the counter

On Market Avenue, look for the red ponytail and the little bell. Mora holds a bottle in both hands when she offers milk. After Seeker drinks, her usual smile returns and the free serving leaves the list.

We reopened the working scene in Unity 6000.3.9f1 and entered through Play as Guest. The checks used a separate city save, staged positions, health and supplies, and automated button presses.

- The gift restored one heart. The balance stayed at four shards. Reloading and returning with one heart preserved the receipt.
- Cancelling a sale left the inventory intact. Confirming two Kraken’s Tentacles paid eight shards once, even when the confirmation was repeated.
- Restocking magic, an arrow, a grenade and bread took the balance from 80 to 51 shards. Closing the shop restored control of Seeker.

We checked the market sprite beside Seeker and both expressions at 2160 × 1080 in the editor. Physical phone input and display quality still need a device test.

## Reading on the move

On a small screen, the art needs room around the dialogue. We carried the same compact frame, ivory lettering and fine gold trim into the notice board, archive, item pages and travel screens. The title menu also uses the new type. Skip sits at the top right inside the safe area.

We reopened the production scene in Unity 6000.3.9f1 with Android selected. An automated Guest session used isolated saves, opened selected screens directly and sent pointer events to their controls.

| Interaction | Editor result |
| --- | --- |
| Open the notice board and turn the page | The second page displayed its own text and navigation. |
| Move between seven menu destinations | Each destination had one selected tab. |
| Use Back in the archive, districts and supplies | The three controls responded and returned to their parent views. |
| Hide a memory caption and touch the art | The memory stayed open. Skip remained available. |
| Press Submit or touch the middle of the prologue | The title stayed closed. Pressing Skip opened the title. Cancel dismissed the save confirmation. |

The Mac editor intermittently held the opening movie at its first frame. The button checks covered a moving passage and a stalled start. A complete uninterrupted screening and a physical Android pass are still open. These results describe the private working game.

## Faces of Market Avenue

The Witch leans across the lower edge of the screen as she tells Seeker about a sailor’s potion order. Brom still has his hammer over his shoulder. Each portrait now appears at the first greeting, while the street stays visible behind the conversation.

The production scene ran in Unity 6000.3.9f1 Play Mode through Opening V3 and Guest. An automated run placed Seeker at each contact using an isolated city save, then pressed the contextual button and advanced the conversation.

| Check | Result |
| --- | --- |
| Four Market Avenue counters | The Witch, Brom, Stella and Celeste each opened one reading panel with the matching portrait. The sisters kept their outfit through the next prompt. |
| Confirmation | An outside tap left the decision open. Cancel recorded zero callbacks. A double activation of Buy recorded one callback in a controlled check. |
| Layout | A long heading and text spanning two pages were exercised with up to eight choices at three simulated safe widths. The short Aureon decision used about a quarter of the screen height. |
| Other views | The editor run also inspected the potion counter, the tailor catalog, inventory, key items, a two-page notice and a pickup receipt. |

These checks cover the private game in the editor. Touch comfort on a phone and an end-to-end purchase in each shop remain open. This documentation update includes no APK.

## The Morning Star deck

The deck is wide enough to dodge. The opening is small enough to reach the Kraken. Follow its head as it turns, throw a grenade into the open mouth, then step to the rim and swing. The Kraken leans toward the side where the grenade came from.

Watch the boards as well as the water. Each arm gets a sector of the ship, and it can disappear and emerge elsewhere with a fresh warning. The broken boards left behind are safe to cross.

### Deck playtest

We used isolated Guest profiles in the production scene in Unity 6000.3.9f1 on macOS with Android selected. The test supplied gear, progression and extra health. The directional checks positioned Seeker, selected the attack direction and used the mobile sword control.

- Joystick input moved Seeker onto the reclaimed deck from the west, east and south. The inner boundary stopped each approach. The outer hull kept its original dimensions.
- A sword swing connected at each of the three openings after a successful grenade. A swing from the opposite rim left the boss at 12 health.
- The campaign and normal Rift each started with eight distinct breaches. The crimson arm moved twice. The game ignored repeat hits as it submerged. Three strikes with the mobile control freed the Rusty Sword. Two pickup attempts left one sword in the collection.
- A separate campaign run used the joystick, three grenades and twelve sword hits to win in 29 seconds. The test steered Seeker automatically during combat.
- A separate assisted Rift victory put three Tasty Tentacles from severed arms into the saved chest. The normal campaign dropped materials on the deck.
- The new boss bar displayed a portrait and a readable title for each of the three Tide Stars, the campaign Kraken and both phases of the Abyssal Kraken. The campaign bar cleared after victory.

A physical Android playthrough with starting health is still needed to judge difficulty and readability.

## A walk through the capital

Follow Mango from the pier to the forge and apothecary. The walk takes you through the market and past Magic Paradise. At the Mirador, take the stairs through the sunflowers to Cock Ranch. Head east from Blue Bird Plaza to see what Mango remembers at the lookout.

To wake a spiral oak, equip the blade you received in the cave. Face the spiral and swing close enough for the blade to touch it. Speaking to the tree gives a hint. Choose your first tree carefully because the game remembers which one you woke first.

### Guest checks in the capital

We used the production scene in the Unity 6000.3.9f1 Editor with Android selected. We used separate Guest saves, positioned Seeker near landmarks, supplied equipment and magic, and sent movement, attacks and dialogue input. These were assisted checks of individual stretches. A continuous playthrough on a physical phone is still pending.

- Walked both ways across the royal footbridge and between the avenue and the Mirador. Entered Magic Paradise using its action prompt and returned through the interior exit.
- Followed Mango at the market and ranch. Tested both reading the bridge memory to the end and pressing Skip. Returning to the bridge kept the memory available for replay.
- Checked that talking, using Tideguard, facing away and swinging too far from a stump left it asleep. Seven successful strikes on different trees unlocked the gate. Reloading preserved the first tree, all seven restorations and the evolved blade.
- Fired Dragon Heads at the six sprouts in Sakura Gardens using the secondary control. Each hit spent ten magic. The path opened after the sixth hit.

## One Peace and the spiral oaks

Solana Sensei gives Seeker a steel blade after three clean rolls. Try a swing as the falling leaf crosses the ring. Switch back to the gift from the cave to follow the spiral oaks. The first one you restore becomes home, so take a look around before you choose.

### What the Guest playtest showed

We used automated inputs in the production Unity scene with Android as the build target. For the city checks we loaded separate Guest saves and positioned Seeker at selected landmarks. These checks cover individual encounters and walks. A continuous run on a phone is still ahead.

- **Early training.** A save with no Normal wins and no scroll earned Dodge Roll. A mistimed swing left the counter at zero. Three clean cuts earned the next blade.
- **The oaks.** Two adventures began restoring trees in different districts. Returning to the first adventure preserved its home and the result of its optional challenge.
- **Arena.** A loss left all seven oaks intact. The retry started at full arena health and finished in 16.90 seconds without damage.
- **Companions.** After three successful throws we tested staying home and traveling together. The pair walked through Blue Bird Plaza to visit Sensei.

The campaign currently has three distinct Normal Rug Sellers. We used a separate simulated record with the drawing completed to test the last two school ranks. The four- and five-victory requirements still apply.

## The walk from Tidegate to sword school

We used automated inputs in the production scene in Unity 6000.3.9f1, with Android selected as the build target. Two Guest saves covered different stretches of the journey.

**A second chance on the beach.** A new guest lost the first fight against the crabs. Seeker woke in the grotto with two hearts. On the next attempt the player rescued Mango, chose a reply and walked away with a companion.

**A trip inland.** A separate save began at Tidegate with two hearts, no bombs and no Dodge Roll. Seeker broke a supply pot, recovered a heart and beat Octavian. A second interaction at the chest left a single victory receipt. After purifying the spring, Seeker sailed with Oren and walked to Panda Garden. A small step sideways helped clear the landing at the harbor. We will check that approach again on a phone.

**After reloading.** The save retained four hearts, the scroll, three successful dodges and Dodge Roll. Luffa’s Promise stayed equipped, and the original cave weapon remained in the inventory.

The combat driver could read the boss phase. This test checks progression and saves. A complete run from the opening with touch controls is still on the device checklist.

### Kingdom on Android

On an Android 15 ARM64 emulator we installed Kingdom 1.0.51 (code 10) from scratch. A system dialog for Digital Wellbeing interrupted the first launch. After we dismissed it, tapping the movie left it playing and the Skip button opened the title screen.

We used touch commands to start a new Guest game, collect the sword, talk to Toly twice and break two pots. One dropped a heart. Seeker defeated both crabs on the beach. We chose the banana reply, finished the conversation and closed the process. On the next cold start, Guest resumed on the beach with Mango and the sword. The rescue stayed complete. Back in the grotto, Toly was gone.

The emulator ran without sound. Audio, performance on a physical Seeker and the full trip to the city on a single save still need a device test.

## One save from shipwreck to Panda Garden

**December 30, 2026 · Unity 6000.3.9f1 · production scene · Android target**

We began with an empty local Guest profile. The editor driver chose Guest in Opening V3, used movement and action inputs, and advanced conversations. We paused between sections and resumed from disk after a defeat. The run used one save across sessions.

| Stop | Observation |
| --- | --- |
| Wrecklight | Seeker took the sword, fought two crabs, rescued Mango and traded the first core for a backpack. Brom supplied ten bombs. |
| The two altars | Three blasts opened Crown Pool. We solved both puzzles and saw the restored channel run toward the sea. |
| Tidegate | The exit after Veyr returned to the current coast. Losing to Octavian put Seeker back at the gate with two hearts. We won the normal encounter on a later attempt. |
| The ferry | We took the scroll, purified the spring and reached Captain Oren on foot. |
| Panda Garden | Three clean rolls unlocked the dodge. We triggered lethal damage for the city recovery check. The balance went from 15 to 14 and Seeker returned to the plaza with one heart. Reopening Guest restored that balance, the scroll, the dodge and its completed quest. |

On the first run, Mango's farewell interrupted a straight walk partway down the street. The first step now brings up the conversation at the dock. If Seeker waits, the arrival title has time to play. Once the conversation ended we walked straight into town on the same horizontal line. We also returned to the shrine on a checkpoint copy, recovered a missed Soul Crystal and verified that it unlocked 50 magic.

## Counterattacking after a hit

An incoming hit used to blink the player sprite off. In a crowded fight at Starfish Cove, the sword collider stayed active for two sampled frames with the blade hidden. We switched to a color flash, tied the contact window to the visible swing and cleared queued input when the inventory interrupts an attack.

At 30 simulated frames per second we sent 52 quick presses per direction. Each direction produced eight visible cuts including four return swings. All 258 sampled frames with an active sword collider showed the blade. Opening and closing Astral during a buffered attack left Seeker idle. In a separate damage test, ten of the 40 active frames overlapped the flash. The blade remained visible throughout. A lethal hit can still interrupt a wind-up before it makes contact.

The complete route and the focused replays used different revisions of the editor code. The harbor and combat changes came after Android build 1.0.51. A physical phone run and the optional marked-arm sword route remain open.

## Kingdom paths and the ranch chase

December 30, 2026 · Unity 6 Play Mode · Android target

We started the regular game in Guest mode with isolated saves. We used checkpoints between tests. The walks below used movement input across the boundaries.

| Check | Result |
| --- | --- |
| Walk down Sunflower Lane to Mirador and return | Seeker crossed the steps in both directions. We also walked between Mirador and the Coliseum forecourt. |
| Cross Blossom Bridge, then walk into the oak | The eastern path stayed continuous. The oak led inside. The south exit returned to the grove. |
| Start the ranch chase and leave before victory | The search stayed active. The next encounter began at 12 enemy health. |
| Repeat the encounter using movement and sword input | Seeker won, returned to the grove with the escort objective and could take the reward to the incubator. |
| Reload a completed ranch save | One companion, its name, its equipped slot, the selected title and the pasture settings survived. |
| Replay the performance in the forecourt | The wallet read 35 before and after the encore. Registration and arena entry are still closed. |

We tested the shrine with prepared progression. Six successful Dragon’s Head shots cleared six separate obstacles. The chest could be opened while the sword was locked. With the three-tree and ten-heart conditions supplied in the test save, the draw succeeded. A reload showed one weapon and an open chest. Earning all the prerequisites from a new save remains unverified.

These results cover the working Unity project. The public Android build catalog predates this test. Physical phone controls, screen framing and the full campaign route still need a separate pass.

## The Rift at Seeker Harbor

In the working Unity project, walking up the pier and east past the crane leads to the portal. Restoring the spring opens Starfish Cove in Normal Rifts and Corrupted Rifts. Cardan keeps its own tree requirement.

We used isolated Guest saves and the regular opening in Unity 6000.3.9f1. Our first run exposed a bug. Seeker entered the room, but the harbor still checked every step against its street map. We resumed the same expedition after the fix, walked north, turned the temple wheel and reloaded. The water stayed down. We crossed the temple, cleared the crabs and returned to the harbor after the second depth.

Separate checkpoints let us test both encounters before Cardan. With the starter weapon and base defense the Abyssal damage calculation gave one point per hit dealt and two taken. The upgraded blade and an extra defense point gave three dealt and one taken. A separate simulation ran the compiled combat cycle with successful stuns and sword strikes alone. Even with four hits per opening, the starting blade needed eleven grenades against 42 HP. The first pouch holds ten. With the upgraded blade the same test took four grenades, or seven at two hits per opening.

We triggered the marked arm drop and attempted two pickups. The save contained one sword. We also used an assisted finishing blow to verify the blade upgrade and the reward receipt. A full unassisted Abyssal victory remains a playtest goal.

On an Android 15 ARM64 emulator we installed the private 1.0.53 package, checked the installed file against the export and started a fresh Guest game. The first launch showed a black screen for about 30 seconds before the prologue. We picked up the first weapon in the cave.

Using separate coastal saves, we entered both Rift modes before Cardan, walked to Coral Hall and resumed a normal expedition at the same position with all nine grenades. Prepared depth-two checkpoints let us enter each boss fight. An earlier build kept showing nine grenades after we spent two. In this build the display changed from nine to eight to seven before taking damage. Seven remained after revival in the city. We still need a physical phone test and an uninterrupted playthrough from the cave.

## Returning to Blue Bird Plaza

The east path out of Blue Bird Plaza used to open a separate map. We removed the old town and the detached plaza, then moved residents and quest interactions onto the connected streets. The Elder now shares a bench in Market Avenue, leaving Nell free to introduce the BONK errand under the orange tree.

In Unity 6000.3.9f1 we saved and reopened the production scene, started in Guest mode and walked across the former boundary twice. We also tested a defeat after the first city visit. Seeker returned to the main square with one heart and the shard count dropped from 14 to 13.

A separate checkpoint placed us at the next clue in the Backstage Pass quest. We spoke to security and the protester outside Magic Paradise. We picked up the pass and reloaded the save. One pass remained in the inventory and the street pickup stayed gone.

We installed the signed Android 1.0.54 QA build on a clean Android 15 ARM64 emulator. We checked the archive, signature and alignment and compared the installed APK with the export by SHA-256. We then loaded a copy of a Guest save from 1.0.53 in the retired plaza. The game saved the new location in Blue Bird Plaza with the same inventory, equipment, balance and quest flags. We also moved east with the on-screen stick from a prepared position at the former gate. The saved location advanced across the boundary within the same area. A physical phone update and a complete playthrough from a new save remain open.

## Evening in the Kingdom

Return to Blue Bird Plaza at dusk. The lanterns come on as daylight fades and the market windows turn gold. Follow the path east to Sakura Grove to see fireflies, or visit Wrecklight Beach for a pulse of light in the surf. In daylight, wait by the right edge of the main pier to see a small sailboat pull in.

One full cycle takes 30 minutes of active play with the default settings. Daily rewards keep their separate schedule. Reduced motion suppresses the passing events while retaining the time of day.

### Guest playtest

We saved and reopened the production scene in Unity 6000.3.9f1 with Android selected. We entered through Opening V3 using isolated Guest checkpoints, advanced the clock to each phase and crossed the boundary back to dawn. Reloading a nighttime save restored its phase. The clock held steady during a conversation and while the inventory was open. Wrecklight Grotto and the indoor bazaar kept their own lighting.

We observed the boat and its wake at the pier, birds and neighbors in the square, fireflies at Sakura Grove and glowing plankton off the coast. Turning on reduced motion stopped the swarm. The Android player scripts compiled. These checks ran in the Editor with prepared positions and a controlled clock. A continuous full cycle and device performance still need a phone test. The previous Android build predates this change.

## Sakura Gardens and Moonlit Cemetery

Three shallow steps lead from Blossom Bridge into Sakura Gardens. Take the red bridge or cross the river on stepping stones. The northern path leads to a pond. Follow the trail south to read the memorials in Moonlit Cemetery.

On December 30, 2026, we opened the production scene in Unity 6000.3.9f1 with Android selected. In Guest mode, we started on an advanced save and drove the movement stick from the bridge through the lower crossing to the cemetery, then back to the bridge. All 44 sampled positions kept the same exploration zoom. We also walked the red bridge and the pond path separately.

A fresh Guest game started in the cave. With isolated checkpoints, we checked that progress survived a reload, a unique reward stayed collected and taking damage cleared a combat streak. This run covered the Unity Editor. A full playthrough from the cave and testing on a physical Android device remain open.

## The eastern steps and the coastal channel

The eastern path now reaches the clearing on foot. The camera follows Seeker across the steps while the companion stays on the trail. The chest uses the same heart fragment as the coast. When a fourth piece increases maximum health, the pieces come together and the new heart flies to the life bar.

In Octavian’s channel the camera was looking at an older room. It now follows the playable room as the water rises. Back outside, the camera settles when the player releases the stick. Nearby actions appear above Seeker. Core rewards and offerings share one name, and loading an eligible save accounts for victories, purchases, offerings and any uncollected rewards.

### How we checked it

- Started the production scene in Unity 6000.3.9f1 on macOS with isolated Guest saves. The runs used prepared progress and scripted controls to reach specific encounters.
- Walked the steps in both directions. Checked 9,675 foot positions across the 43 open rows separately from the movement test.
- Tried both reward orders, interrupted pickups and reloaded a saved visit. A fourth fragment took maximum health from nine to ten. A separate run held at twenty.
- Checked the channel before and after flooding, exited on foot and stopped moving. Activated each altar from its on-screen action and completed both puzzles.

These checks cover the private Unity project. A physical Android playtest is still pending. This documentation update contains no game build.

## Below the Emerald Forest

At Seeker Harbor, take the Starling and choose Cardano V2. The stairs in the Ancient Ruins lead underground. Watch the floor as you explore. The markings change when you solve a puzzle, and water from two side chambers opens the way forward.

We checked the working scene in Unity 6000.3.9f1 with Android selected. The automated sessions used Play as Guest, a separate save, staged positions, seeded expeditions, assisted combat inputs and extended damage protection for part of the route.

| Check | What happened |
| --- | --- |
| Passage gates | The north exit stayed closed before the channels opened. The next locked exit opened after the key was collected. |
| Persistence | Restarting in the forge kept both channels open, the key, the vault pickup and the two miniboss rewards. |
| Expeditions | Standard and Hard both returned to the campaign. A repeated purchase was rejected. Leaving a third expedition preserved both clears. |
| Collection | We spent three available Cores on a furnishing. Its position and rotation survived a restart. Reloading before the Hard chest preserved its pending drop. |

These checks cover the private working project. Continuous movement, difficulty and touch controls still need a full run on an Android phone.

## Cardan and the Emerald Tree

Take the Starling from Seeker Harbor to Cardan Landing. After beating Emberfang, pick up the helmet and aim Dragon Heads at the brambles on the north path. In the sanctuary, burn the three roots. Walk back to the southern stairs to recharge. Watch for Aureon to fall, then strike.

In the Guest campaign we opened the optional chests on the island and in Secret Glade. We declined the encounter once, approached again and freed Aureon with three casts and three sword swings. The first chest awarded Stag’s Stride even on an empty shard roll. Purifying the tree unlocked the Rift. A return visit found the guardian gone and the chest still open.

A shard from the normal Rift rematch raised the balance from 25 to 45. Reloading the Guest save preserved the balance, both optional chests and the open gate. The Withered encounter took 27 sword attempts and three Dragon Heads casts using the magic meter in an assisted run. We saw the healing buds, the three shielded charges and the final burst. The reward record went from one pending pickup to zero on contact.

We checked 32,768 seeds per mode for connections in both directions and access to the sanctuary. The generator changes the order of two rooms, so those seeds cover two layouts.

These checks ran in Unity 6000.3.9f1 on macOS with Android selected. We used an isolated Guest save, assisted positioning, water boots for the island check and damage protection during boss checks. The runs exercise progression and rewards. Combat difficulty and an unassisted Android playthrough remain open.

## Kraken at Starfish Cove

The campaign encounter takes place on the deck of the Morning Star. The Abyssal rematch uses a separate stone ring at the Sunken Astrolabe. The guardian's new name and art keep the existing save identifiers.

We reopened the production scene in Unity 6000.3.9f1 and ran Guest mode with isolated checkpoints. We supplied equipment, moved Seeker to specific test positions and accelerated the grenade and sword cycles in the first fight.

| Check | Observed result |
| --- | --- |
| Morning Star | The marked arm released one optional sword. A separate victory let Seeker recover the Moonbag, open the chest and purify the spring. The guardian stayed gone on reentry. |
| Abyssal encounter | Defeating the emerald head started the reveal. The attack control cut both chains and damaged the exposed target over multiple cycles. |
| Recovery | Four checks covered missed strikes, expired contacts, cancellation and reentry. A pending reward survived a reload. Claiming it again left one receipt. The roll contained no items. |

These checks used the private working game. A full unassisted run and a physical Android playtest remain open. The public Unity snapshot predates this encounter.

## The Kraken rematch

These earlier results predate the [three-hit sword chase](#the-morning-star-deck).

The first fight teaches the three mouth directions. In the normal Rift, cracks in the planks warn Seeker where the next arms will emerge. Only the crimson arm carries the Rusty Sword. Cutting it drops the blade on the deck. Picking it up saves it to the adventure, even if Seeker falls on the expedition.

We reopened the production scene in Unity 6000.3.9f1 with Android selected and started Guest mode with isolated saves.

| Check | Observed result |
| --- | --- |
| Campaign | The guardian had 12 health. Three openings with four hits each led to victory. Cutting the former reward arm yielded no sword. |
| Grenade timing | Shots reached the west, east and forward mouths. Both side throws still worked with less than a fifth of a second left. An early throw and a shot from the wrong side spent no grenades. |
| Normal Rift | The guardian had 16 health. An ordinary arm reappeared on another part of the deck after a warning. Its hit area stayed off during the warning. |
| Collection | Five attacks through the mobile attack control released the sword with the test equipment. A second pickup attempt left one sword. After a defeat and a reload the sword was still in the collection and the marked arm was gone. |
| Abyssal Rift | The fight reached its second phase. All four chain checks passed. |

We supplied equipment and extra health, moved Seeker to test positions and selected the mouth directions. The grenades flew in real time. We accelerated the campaign victory cycles and skipped the transition cinematic in the Abyssal check. We did not finish the second phase. An unassisted playthrough and physical Android testing remain open. The public Unity snapshot predates these changes.

## A guardian checkpoint

The next encounter pairs two courtyard waves with a guardian. Each wave ends when both guards fall and a timed seal breaks. The arch opens on foot. A spring restores health and sets a checkpoint.

We reopened the production scene in Unity 6000.3.9f1 with Android selected. The test started through the opening and Play as Guest. We supplied equipment on isolated saves and entered the encounter directly. The journey by ship is still pending.

| Check | What happened |
| --- | --- |
| Courtyard | Editor checks covered all 36 orders of the two guards and one seal in each wave. Simulated touch controls cleared both waves in Play Mode. |
| First meeting | A tap outside Skip left the scene running. We watched the full sequence and tested Skip on another save. Reopening a save made during the entrance restarted the sequence safely. |
| Retry | After a defeat Seeker returned to the chamber with one heart. The guards and introduction stayed cleared. |
| Victory | With a ten-heart test profile, we completed the fight and walked out to the spring. Reloading the victory kept the guardian defeated and the campaign count at one. |
| Rift | A separate run went straight to combat. The win recorded once, and reusing the same expedition ID was rejected. |

These checks cover Play Mode and the Android script assemblies. The sailing route and physical phone controls still need a playtest.

## A new carnival ticket

The Balloonsville ticket costs 100 Shards. Existing ticket holders keep their place. Seeker keeps the equipped sword and crafting materials throughout the encounter.

We saved and reopened the production scene in Unity 6000.3.9f1 with Android selected. We started through Play as Guest on an isolated save, positioned Seeker at the relevant stops and supplied the story prerequisites. The checks used simulated taps for the offer and direct combat inputs to the encounter controller.

| Check | Result |
| --- | --- |
| Ticket | Cancelling left 337 Shards. Accepting left 237. Separate checks rejected 99, accepted exactly 100 without a Core and honored an existing ticket. |
| Inventory | The first pickup caption fit on one line. For stacks from zero to ten, the player kept the extra unit on odd counts. Materials, potions and equipment stayed intact. |
| Recovery | We reloaded between the story event and the fight. All five Normal phases completed. The held balance returned once. A separate full-bag check preserved the excess for later collection. |
| Chest and forge | The chest granted Popblade once. With test materials supplied, all four upgrades persisted, and a repeat request at each previous level spent nothing. |

The complete walk from the first clue, linked profiles and physical Android controls still need a playtest.

## Mango at the carnival

Mango explains a piece of crypto slang when Seeker first encounters it. A later conversation depends on how a chase ends.

In Unity 6000.3.9f1 we saved and reopened the production scene and selected Play as Guest. On an isolated profile, we staged the quest prerequisites, advanced the first conversation and used Skip to leave the following cutscene. The chase checks supplied the starting conditions and triggered both outcomes directly. Eight dialogue lines each had one active reading panel and a portrait. The extra exchange appeared only on capture. Neither outcome allowed a second settlement.

The checks covered dialogue and saved outcomes. We still need a continuous run through both encounters and a phone playtest.
