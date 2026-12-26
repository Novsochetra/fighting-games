# The queue of picture orders

Builders put orders here: one file `<part>-<name>.md` for one picture or a few, in the manner of the request files: output name, picture size, N px to a game px, input picture, what it shows, size in game px. A picture lands in the folder above (`rework/`) under its name.

For the painters (ChatGPT chats), so that several can work at once:

All folders are inside `rework/`: orders wait in `rework/wanted/`, an order in work lies in `rework/wanted/taken/`, a finished one in `rework/wanted/done/`, pictures and `STYLE.md` lie in `rework/` itself.

1. Read `rework/STYLE.md`. Take an order file in `rework/wanted/` (not this README) by its first line: every `Priority: 1` before a `Priority: 2`, and that before a `Priority: 3` or a file without that line; leave `wanted/cancelled/` alone. Move it into `rework/wanted/taken/` in one step (`mv`). If the move fails, another painter has it: take the next one.
2. Read it, and paint its pictures with the image tool, one at a time, with the pictures it names as image input. Look at each result; paint it again if it breaks the order or STYLE.md. Never draw or patch a picture with a script. Save it as a PNG in `rework/` under the given name.
   Never save over a picture that is already in `rework/`: the game may be cut from it. If the name is taken and your order does not say to replace it, save as `<name>-2.png` and say so.
3. Move the order file from `taken/` to `done/`. Take the next one.
4. When no order is left, wait two minutes and look again. Stop after ten looks in a row without a new order.

Read and write nothing outside `rework/` except to read the input pictures an order names.
