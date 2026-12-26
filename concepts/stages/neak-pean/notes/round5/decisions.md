# Round 5: what the lead decided

Fresh judges held the repainted mission against the screens the owner approved (`../taste.md`, `../approved/`). Their reports lie beside this file, one for each part. All of them say the same three things: the water is too bright and glitters, the backgrounds are a second stage, there is too much on every screen. And a few things are still cut. The new paintings themselves are good: this round takes away, calms and joins. It adds little.

## The measure

`~/flux3-env/bin/python concepts/stages/neak-pean/notes/tools-look/calm.py <pictures>` gives for the back (y 48 to 120 of 216), the road (120 to 190) and the foot (192 to 216): mean value, share strong and bright, share of hard steps, share near white.

|                    | back: value, strong, hard, white       | road                            | foot                          |
| ------------------ | -------------------------------------- | ------------------------------- | ----------------------------- |
| approved, open sky | 0.62-0.69, 1-9 %, 5-10 %, **0 %**      | 0.47-0.52, 12-19 %, 7-12 %      | **0.31-0.36**, 12-17 %, 7 %   |
| approved, wood     | 0.40-0.47, 5-18 %, 8-16 %, 0 %         | 0.43-0.55, 12-25 %, 8-17 %      | **0.28-0.35**, 8-20 %, 5-14 % |
| approved, night    | 0.33, 3 %, 7-9 %, 0-2 %                | 0.29, 3-6 %, 10 %               | 0.16-0.23, 1-12 %, 2 %        |
| ours, edge         | 0.69-0.80, 3-5 %, 10-16 %, **28-37 %** | 0.50, 16-28 %, 16-19 %          | **0.46**, 3 %, 11 %           |
| ours, gallop       | 0.81, 0 %, 6 %, **47 %**               | 0.64, 5 %, 20 %                 | **0.49**, 5 %, 16 %           |
| ours, causeway     | 0.68-0.81, 0-3 %, 8-17 %, **22-27 %**  | 0.48-0.57, 5-8 %, 14-18 %       | 0.37-0.43, 3 %, 3-10 %        |
| ours, pools        | 0.61-0.69, 4-11 %, **22-26 %**, 0 %    | 0.43-0.48, 10-14 %, **19-28 %** | 0.40-0.44, 2 %, 11-14 %       |
| ours, conduit      | 0.35, 0-6 %, 8-9 %, 0 %                | 0.38, 1-4 %, 10-11 %            | **0.39-0.46**, 6-29 %, 3-6 %  |
| ours, island       | 0.62, 9 %, 19 %, 5 %                   | 0.53, 25 %, 17 %                | 0.39, 1 %, 6 %                |

It is a measure, not the goal: a screen may leave a range where the picture asks for it (noon on the island). But come near to the approved ranges, above all in four things:

1. **No white sky.** Sky and far lake have a real, soft mid tone (peach, straw, pale blue-green), nearly nothing near white. Clouds keep one lighter top.
2. **Calm back.** Two or three soft tones for each far plane, big simple shapes, few hard steps, no dashes. Glints only in one narrow path under the light.
3. **Dark, quiet foot.** The front water stands at about 0.30 to 0.36 (conduit 0.22 to 0.30, island 0.33 to 0.38), jade or olive, few lines, hardly moving but where something falls or wades.
4. **One main thing on a screen**, bare ground of 60 to 80 w between groups. Take out about one small prop in three, the weakest first. When you doubt, take it out.

## Whose is what

- The front water of every zone (`<look>-flood, -clear-*`, `np_water.py`) belongs to the **water** artist alone, who darkens and calms it now. Each zone's artist owns their own sky and far lake plates, planes and dressing.
- The rides (hoist, raft, well) belong to **rides**; bomber's pot and fire, knives, raiders' rules and waves to **crew**; the mermaid with her water, fish and tells to **boss**.
- Pictures nothing uses are taken away at the very end by one helper; do not hunt for them now.

## Single decisions

- The Prow Bearer's board stays gone once it has broken (the owner's word).
- No new raider figures now: the sheets of all missions together stand at 63.9 of 64 MB. The river crew (poler, oarsman, diver, Prow Bearer) carries this road; assassin and Red Cutter only on the Gallop, if anywhere; slinger and bomber seldom, with painted knife, pot and fire.
- Pot and fire: take over the way of commit d87f9fd73 (games/steel-and-dust-2 on origin/steel-and-dust-2) file for file, so that nothing clashes when this mission joins that game.
- The landing tree of the Gallop gets a new painting (order now, priority 1): this very tree is what the owner complained about on 22 December.
- The dead raiders' silt bucket on the hoist stays; no sack.
- The hoist's cradle goes up and out of the picture once everyone has stepped off it in the Conduit.
- The island gate is regraded toward worn brown-red, not repainted.
- Hints and tells of the mermaid are water and light on the stone, never red boards.
- Orders already open stay open, except `rides-sack` and `island-sky-b` unless their artist still wants them: say so in the order file's first line (`Priority: 1`, `2` or `3`, or `Cancelled`).
