---
layout: post
title:  "Magnetic Tiles"
date:   2026-12-12 13:00:00 +1030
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

### Abandoned Ideas
These ideas are ones that didn't work out.

#### Explicit Shape
Be explicit about the shape:
* `QUAD 0 1 2 4`
* `TRI 0 1 2 4`

After starting to implement it realised it easier to just derive that based on
the corners.

### Model

* Colouring
    - RGB
* Define which tiles.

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
  - Essentially, to handle `MAG 4 0 1`, it matter of computing `1/4`, `2/4` and
    `3/4` and using that to find the point quarter, half and a three quarters
    along the edge formed by 0 and 1 and account for hte offset between and
    that where the magnets are.

Known limitation
- The magnets in right angle triangles overlap with the magnets in the
  hypotenuse. It may mean the offset needs to be encoded within the MAG entry
  or simply account for the angle between the two edges.
- Te definition of MAG doesn't allow for the interior magnets to be
  defined, as there are no points along the right divisions along the long
  edge.

I focused on getting the drawing working so I had some SVG art to include in
this path.

## 2x2 Square

{::nomarkdown}
<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
  <polygon points="10,10 10,110 110,110 110,10" fill="green" stroke="black" stroke-width="2" />
  <polygon points="15.0,20.0 15.0,55.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="15.0,65.0 15.0,100.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="20.0,105.0 55.0,105.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="65.0,105.0 100.0,105.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="105.0,100.0 105.0,65.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="105.0,55.0 105.0,20.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="100.0,15.0 65.0,15.0" fill="black" stroke="black" stroke-width="2" />
  <polygon points="55.0,15.0 20.0,15.0" fill="black" stroke="black" stroke-width="2" />
</svg>

{:/}

## Right angle triangle

{::nomarkdown}
<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
<polygon points="10,10 10,110 110,110" fill="green" stroke="black" stroke-width="2" />
<polygon points="15.0,20.0 15.0,55.0" fill="black" stroke="black" stroke-width="2" />
<polygon points="15.0,65.0 15.0,100.0" fill="black" stroke="black" stroke-width="2" />
<polygon points="20.0,105.0 55.0,105.0" fill="black" stroke="black" stroke-width="2" />
<polygon points="65.0,105.0 100.0,105.0" fill="black" stroke="black" stroke-width="2" />
<polygon points="99.39339828220179,106.46446609406726 60.0,67.07106781186548" fill="black" stroke="black" stroke-width="2" />
<polygon points="52.928932188134524,60.0 13.535533905932738,20.606601717798213" fill="black" stroke="black" stroke-width="2" />
</svg>
{:/}


# Follow-up

* Improve placement of magnets when the angle between two edges is acute (less
  than 90 degrees).
* Rename corners to points.
* Handle the interior magnets on the 
* Define 2D shapes made up of tiles
* Define 3D model made up of the tiles
** Expand the drawing to output for some ray tracer like POV-Ray

[0]: https://magnatiles.com/
[1]: https://connetixtiles.com/
[2]: https://www.ldraw.org/