---
layout: post
title:  "Magnetic Tiles"
date:   2026-12-10 12:00:00 +1030
---

This is a dive into the magnetic building tiles capable of building 3D
structures. They are sold by various companies with the original one was
[Magna-Tiles](0) when it entered the American market, and originally sold as
Pythagoras in Japan around 1996. My experience circa 2026 is mainly wit
[CONNETIX](1) which seem equal quality but most big box stores seem to have
their own in-house version under their own brand or similar.

Essentially, they are plastic tiles where there are magnetics embedded in the
plastic along the edges. This enables the pieces to lock together, without the
stud and sockets as found in the well-known LEGO system. Since they are magnets
there still the north verses south pole, which mean it is possible for the
tiles to repel (rather than attract) but they generally pretty good at
self-correcting so its easy to find how they must go.

## Shapes

The way I think about them is the common piece, square, has 2 magnets long each
edge, thus why I'm calling it a 2x2, as there is a 2x1 where it is 1 magnet
high and 2 magnets across.

* 2x2 Square - The most common
* 2x2 Triangle (Right Angle) - Essentially the square divided along the
  diagonal such that putting their hypotenuse together forms the 2x2 square.
* 2x1 Rectangle - Could consider this a half height square.
* 2x2 Equilateral triangle - A the common square fits along all three edges.
* 2*4 Rectangle - Equivalent to two squares arranged in the form AB
* 2*6 Rectangle - Equivalent to two squares arranged in the form ABC
* 2*8 Rectangle - Equivalent to four squares arranged in the form ABCD
* 4*4 Square (large) - Equivalent to four squares arranged in a two-by-two.
* 4x2 Triangle (Right Angle) - Put two of these together along their hypotenuse they form the 2x4 rectangle.
* Isosceles Triangle - Base is 2 (common square fits there)
* 2x2 Square with centre circle - This has circle in the centre that is cut out.
  Typically, this is used for creating a "ball run" where there are plastic
  tubes that push/clip into the circle to form a half-pipe or pipe that a ball
  can travel along.
* VAV (or AVA if you turn it upside down) where V and A are simply Isosceles Triangle where the middle one is flipped.
* There is another single tile where its teh VAV pattern with a AVA stacked on top. such that the shame is convex
  rather than concave.

## Designs

It may be best to describe these as "visual variations" where the tiles are
functionally the same as one another and only change based on how they look.

* 2x2 Squares
    - Four triangle arrange where the centre point is slightly lower giving
      it some texture in additional to the visual pattern.
    - Flat - No tessellation pattern.
*  2x2 Equilateral triangle
    - Three triangles meeting at a centre point which is slightly lower
      giving it some extra texture.

## File Format

The motivation for this post was to discuss defining a format for expressing
models made up of the tiles. After, looking at [LDraw](2), I'm also interested
in defining the tiles themselves. Defining the tiles would be a good starting
point as it would help with generating some diagrams for this post.

### Tile

Features
- Practical - where the magnets are and thus how the tiles join together
- Visuals - how to render the tiles.
    - Translucency
    - Triangulation
    - Shading
    - Colouring - ideally the tile would essentially be colourless and that
      can be applied in the model. Typically the tile is a single colour and
      a set of the tiles have say five red 2x2 squares, five green 2x2 squares
      and so forth.
    - Glitter


A easy way to think about things are in terms of the 2x2 square as that is
the most common shape and almost all of the other pieces are related to it.
Rather than define one unit as the single edge of a 2x2 square, I'll try to
with a the common square being two units by two units.

### Format

* Header / Properties
    * ID
    * Name
    * Author - Who wrote/contributed the tile definition.
    * Licence - Licence of the tile definition in SPDX-License-Identifier.
* Instructions
    * To be determined.

Considerations
* Should the 2x4 rectangle simply be considered as a "composite tile" where
  it defines the repeating use of the basic tile (2x2 square)?


### Abandoned Ideas

#### Explicit Shape
Be explicit about the shape:
* `QUAD 0 1 2 4`
* `TRI 0 1 2 4`

After starting to implement it realised it easier to just derive that based on
the corners.

#### 2x2 Square

```
ID: 1000
Name: 2x2 Square
Author: Donno
Licence: CC0-1.0

CORNERS
0 0
0 2
2 2
2 0

MAG 2 0 1
MAG 2 1 2
MAG 2 2 3
MAG 2 3 0

QUAD 0 1 2 4
```

* Define the points which are been referred to as corners here for now.
* Define magnet placement  - essentially this is along each edge.
* Define how it should be structured
    * This may be changed to be implied based on the number of points. There
      The basic shapes give triangles or rectangles (including squares). More
      complex tiles can be thought of simply being the triangles merged
      together. That said that doesn't hold in general. if anything maybe
      it needs to be QUAD 0 0 2 2 (for X, Y, W, H).


#### 2x2 Right Angle Triangle
```
ID: 1001
Name: 2x2 Right Angle Triangle
Author: Donno
Licence: CC0-1.0

CORNERS
0 0
0 2
2 2

MAG 2 0 1
MAG 2 1 2
MAG 2 2 0
```

### Model

* Colouring
    - RGB
* Define which tiles.

# TODO:
* Rename corners to points.
* Generate some SVG art for this
    * The motivation for this post was to discuss defining a format for
      expressing the tiles similar to LDraw parts. As such it would be nice
      first step to take those definitions and produce the SVG art for them.

## Drawing
In order to be able to have images to include in this post, it provided extra
motivation to implement the drawing/rendering code from the part definition.

Basic for drawing
- The corner define the points in a filled polygon
- The magnets define the placement of the magnets along the edges of the
  polygon.
  - They are are offset inwards such that the magnets are parallel to each edge
    while remaining inside the polygon.
  - The shorter edge of the magnet is offset away form the edge.

Known limitation
- The magnets in right angle triangles overlap with the magnets in the
  hypotenuse. It may mean the offset needs to be encoded within the MAG entry.

[0]: https://magnatiles.com/
[1]: https://connetixtiles.com/
[2]: https://www.ldraw.org/
