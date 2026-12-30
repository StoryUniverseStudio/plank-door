# Plank door: notes for AI agents

An adjustable oak plank door for Blender, with its frame, strap hinges, thumb latch and lock plate, in the plain style of about 1800. It's put together from other repositories. `README.md` explains it to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. If `asset-format` is beside this folder, it's `../asset-format/AGENT_GUIDE.md`. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Plank door.json` | The recipe: every setting, part and position. **This is the master** |
| `Plank door.blend` | The adjustable assembly, built from the recipe. Don't edit it by hand |
| `asset.json` | The version, its settings, and which other repositories it needs |

## What to rely on

- **Collection:** `Plank door`. Its empty has the same name, and every piece is its child.
- **Origin:** the middle of the threshold's top, in the middle of the wall's thickness. X runs across and Z is up.
- **Outdoors is +Y,** and the door opens into the room, towards -Y. The hinges are at -X.
- **To open it,** use `Open`. In a ready-made version, turn `Plank door, leaf` round Z, from 0 to -1.92 radians. Nothing stops it going further.
- **Objects:** `Plank door, <piece>`. For example, `Plank door, board 1`, `Plank door, latch bar` and `Plank door, nail 12`.
- **Identical pieces share a mesh** in ready-made versions. Make one single-user before editing it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.

## Known traps

- **The latch doesn't lift by itself.** Animate **Lift** on the bar and thumb press in the adjustable file.
- **The keyhole is cut with a Boolean** in the adjustable file, using a hidden object called `Plank door, keyhole cutter`. Don't delete it.
- **Ready-made versions aren't stored here.** Build them with `--make`, and don't commit them.

## Change it

Edit `Plank door.json`, then follow the shared guide. Try the settings at both ends of their ranges, and look for gaps and collisions.
