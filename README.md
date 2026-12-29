# Plank door

An adjustable oak plank door for Blender, with its frame, strap hinges, thumb latch and lock plate, in the plain style of about 1800.

![The door from indoors](images/preview.jpg)

- **It opens,** on its own hinge pins
- **Any size:** the boards, battens and hinges follow
- **Really put together:** 67 separate pieces, including every nail, with nails bent over on the inside
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

Some parts come from other repositories, so those folders have to sit beside this one. This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/plank-door
python3 asset-format/asset_tool.py fetch plank-door
```

Then append the collection **Plank door** from the file you need:

| File | For | Faces |
|---|---|---|
| `Plank door - Hero.blend` | Close-ups | 9,568,805 |
| `Plank door - Standard.blend` | Normal shots | 302,608 |
| `Plank door - Background.blend` | Filling a scene | 5,023 |
| `Plank door.blend` | Changing its size and shape | |

Move or turn it with the empty called **Plank door**. Made and tested in Blender 5.3. Older versions haven't been tested.

## Changing it

Open `Plank door.blend`, select the empty called **Plank door**, and find these under **Custom Properties** in the Object tab. Everything follows as you change them.

| Control | What it does |
|---|---|
| Width, Height | The opening inside the frame |
| Wall thickness | How deep the frame is |
| Open | Swings the door into the room, up to 110° |

**In the ready-made files,** turn the empty called **Plank door, leaf** round Z, from 0 to -110°.

**The door always has four boards,** which get wider with it.

As built, the opening is 86 cm × 1.9 m, and the frame adds 4 cm on each side.

The design is original, based on plain American buildings of about 1800. It isn't a copy of a real one, and the sizes are estimates.

![From outdoors](images/outside.jpg)

![The latch, close up](images/latch.jpg)

![The handle and lock plate](images/handle.jpg)

## What it's made from

| Part | Repository |
|---|---|
| Door boards, battens, frame and trim | [Wooden board](https://github.com/StoryUniverseStudio/wooden-board), [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged) |
| Hinges | [Metal strap](https://github.com/StoryUniverseStudio/metal-strap), [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) |
| Latch | [Metal latch](https://github.com/StoryUniverseStudio/metal-latch) |
| Lock plate | [Metal lock](https://github.com/StoryUniverseStudio/metal-lock) |
| Nails | [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) |
| Iron | [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) |

## Getting the big files

`Plank door - Hero.blend` (242 MB) is attached to the [release](https://github.com/StoryUniverseStudio/plank-door/releases), and doesn't come with a clone. Either:

- **Use the tool:** put [Asset format](https://github.com/StoryUniverseStudio/asset-format) beside this folder and run `python3 asset-format/asset_tool.py fetch plank-door`. It downloads the file and checks it.
- **Or by hand:** download from the release, change the dots in the name back to spaces (`Plank door - Hero.blend`), and put it in this folder.

## Rebuilding it

`python3 asset-format/asset_tool.py fetch plank-door --build` gets everything needed, using [Asset format](https://github.com/StoryUniverseStudio/asset-format). Then, from this folder, run:

```
blender -b --factory-startup --python-exit-code 1 -P source/build.py
```

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The linked materials come from other repositories, and use the textures below.

They were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Oak | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Pine boards | Wood 098 | [ambientCG](https://ambientcg.com/a/Wood098) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-098) | [8K JPG](https://ambientcg.com/get?file=Wood098_8K-JPG.zip) |
| Board ends | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |
| Iron | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.0.1:** uses version 1.0.1 of [Aged pine](https://github.com/StoryUniverseStudio/wood-pine-aged), so cut ends are no longer too yellow. The models are the same
- **1.0.0:** first version
