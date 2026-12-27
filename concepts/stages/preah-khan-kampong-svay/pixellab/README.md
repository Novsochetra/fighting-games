# PixelLab: how this mission uses it

PixelLab may paint, as ChatGPT does. Here it painted the small moving things: dust, dust devils, falling stone, a splash, birds, Krut's feathers, the chest.
The frames that scripts pack lie in the folders beside this file, and `orders.md` has the words, the seed and the job of each.

## The rule that stays

- A script never draws: no stone, dust, water, bird, feather. PixelLab (or a ChatGPT painting we have) paints. A script only cuts, moves, mirrors, stacks, reduces colours, clears stray pixels and packs.
- Nobody draws on an enemy, a boss or a hero. No gore, skulls, bones, flags, letters. No pink, purple, bright emerald, big black areas. The view is flat from the side: no round dark rim at the foot as if seen from above.
- What is new goes in only if it looks better than the old at 100 % and at 300 % in the real game. If the old is better, it stays, and you say so. That is a good answer too.

## Which tool

| job                                        | tool                                                                                                                            | what we learned                                                                                                                                                                                                                                                              |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| a still in our look                        | `create_image_pro_from_style` (10 to 15 generations a call, many candidates: 64 at 32 px, 16 at 64 px, 9 at 84 px, 4 at 128 px) | best results. Give 1 or 2 style pictures cut out of OUR painted art, at its own size, never scaled, on transparent, magenta cleared. The canvas is a square as large as the largest of them. Give `palette` (10 to 14 hex colours taken from the scene) and it keeps to them |
| the same still, mended                     | `create_image_pro` with the still as `style_image_url` and as labelled `reference_images`                                       | "keep all, change only ..." worked: dust that was cut straight at the picture's edge got torn ends. Ask for 12 free pixels at each side from the start                                                                                                                       |
| make a still move                          | `animate_image_pixminimax` (1 or 2 generations)                                                                                 | the newest and the best. A loop: the same picture as first AND last frame (the dust devil then really turned). Frames in fours. It gives count + 1 pictures, the first is yours; for a loop leave the last out                                                               |
| a burst, a fall, anything big that changes | key pictures first, then `animate_image_pixminimax` from one key to the next (first and last frame pinned)                      | from ONE picture and words alone it drew round balls and cartoon rays: bad. With a painted highest moment and a painted end it was very good                                                                                                                                 |
| a cheap second try                         | another `seed`                                                                                                                  | often better than a longer text                                                                                                                                                                                                                                              |

Not good for us: `animate_image` (v3) turned the devil's bands into lumps. `vfx_workbench` builds from parts by numbers: that is a script's look. Count half-clear pixels all the same (alpha only 0 or 255), and put every frame on the palette by the nearest colour.

Words that helped: "flat side view, standing on the bottom edge", "irregular chipped angular clods of three sizes, no two alike", "torn", "not symmetrical", "no round balls, no rays, no outline, no ground line, no shadow". Say size in pixels and what is around it: nothing.

## How to work with files

- Send a picture: `get_upload_url`, then `curl -sS -F "file=@x.png" "<url>"`; the `ref` (upload:...) goes where a URL is asked. Send only small pieces of our game's art, no names, no other data.
- Fetch a picture by its job, lay the frames side by side on brown and look at them at 300 %.
- Never buy credits. Delete nothing in the account.
- Keep what is used: the chosen stills and frames go to `pixellab/<thing>/`, and the words, tool, seed and job into `orders.md`.
- `../scripts/pk_pixellab_<thing>.py` packs the strip. No other script may write the same picture.
