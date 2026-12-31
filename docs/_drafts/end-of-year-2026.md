---
layout: post
title:  "End of year 2026"
date:   2026-12-30 13:00:00 +1030
---

Closing out the year 2024. An overview on some things I did, played and watched this year.

## Big Changes

Wife gave birth to our first child. This has resulted in less music, gaming
and programming overall.


## Coding
* Added triangulation for the NASADEM HGT reader.
* Started looking at converting Microsft world to a digital elevation model
    TIFF and to a block model in GeoH5 but didn't quite get as far as I
    hoped.
* Tweaked my vector tile drawing code to be able to use pmtiles as it
    originally used mbtiles.
* Improved by GOCAD TSurf reader to work with the colour properties.
* Python script to upload daily room temperatures to Google Sheets.
* Began rewriting my pdb2json program in Rust such that it doesn't depend on
    the DIA (Debug Interface Access) SDK which is Windows only.
* Python script for reading lcov output with Python with the goal to
    read the MCDC information and determine what conditions are missing.
* Started writing a Python module for the Tower of Hanoi puzzle. This was
    inspired by our baby's stacking cup set as they were perfect for
    replicating the puzzle, with the exception of the extra game mechanic of
    the baby seeing the towers and wanting them.
* Played around with text-to-speech using Kokoro open-weight TTS and going
    from speech-to-text with [CrispASR](https://github.com/CrispStrobe/CrispASR)
* Modified GitHub Runner to make it runnable on musl-based Alpine to run 
  a self-hosted instance for a private project.

## Work

* Started using `Codex` as a coding agent, wouldn't mind writing up more
    about this while its still fresh but the short version is. Works well for
    writing scripts, nice for writing once of dev tools etc. For greenfield
    projects (i.e. new things outside existing code base), it pretty handy
    for that and it is as if you hired a fresh graduate.
* Dived into the world of setting up GitLab Continuous Integration.

## Games

* Played Call of Duty - Black Ops 7 until child was board. I was 75%  through 
  a match when it was time to go to the hospital.
* Steam Replay imformed me I only played one game on Steam this year and that
  was only a demo, and happened in December. The game being `The Birdwatcher's
  Journal`.
* Diablo Immortals - mostly just do Warband raids and immortals and keep close
  to server level.
* lichess - I only played 10 atomic games (with 2 being computer), and won 5 of
  them. Total play time was 40 minutes with 178 moves.

## Television

* This year was my year of Anime, this is mainly due to the advantage of anime
  is subtiles so if the little one cries or makes a sound you don't miss what
  happened. Overall too many to list all but the key ones are
    * The Exiled Heavy Knight Knows How to Game the System - be warned, this
      was designed for commercial television and not designed to be binged
      watched as it contains lot repeated scenes (often the start of an episode
      is the scene that ended the previous episode, as well as part after
      advert break is same as before it, mainly only if it was mid-action).
    * Shangri-La Frontier - recommend this one, specially for someone that
      doesn't like being the one that plays the long RPG. The story and
      characters are great.
    * Overgeared
        *  Not as good as Shangri-La, but similar concept except takes a while
           to get in-game friends and main character is a bit more unlikely.
        * Special, mention is the English dub does change the tone a bit but is
          well worth it, specially the reference/spin on an old Australia news
          report.
    * So What's Wrong with Getting Reborn as a Goblin?
        * Great story, characters and visuals.
        * Takes a while to get used to the fact the goblins are blue and thus 
          look more like smurfs.
    * Campfire Cooking
        * 100% Recommend
        * If you waiting for next season, try `The Forsaken Saintess and Her
            Foodie Roadtrip in Another World` - not as much emphasis on food
            but nice feel good food-focused story.
* The Witcher - Season 4
* The Witcher: Blood Origin
* Boyfriend on Demand
    * Didn't have me as hooked as other KDramas
    * Shorter episode count (10 instead of 12) was right, could have even gone
      to 8.
* One Piece Season 2
* Alice in Borderlands Season 3
  * It season seemed more like it was filmed during the lockdowns of Covid as
    it seemed smaller scale and filmed in smaller groups.
  * While the season was shorter, it felt just right and any more episodes would
    have felt like them stretching it.
## Movies

* War Machine
    * Overall fell bit too long.
    * Up until the machine appeared it was interesting but did indeed lack a
      hook and/or any kind of payoff as it needed something to go wrong for it
      to work.
* No Time to Die (007)
    * Probably not one I would watch again, unlike Golden Eye, Casino Royal,
      etc.
* Parasite
    * I went into this one without knowing what it was about. I thought it was
      a alien/creature invasion but realised it not and must have got it
      confused for something else.
    * Felt a bit slow, but overall interesting video.
* Cosmic Princess Kaguya!
    * Good but clear it wasn't going to out perform KPOP Demon Hunters as it
      lacked the mass appeal (i.e. none of hte songs happened to had an English
      part for the English markets to repeat/sing along to)
* Per Aspera Ad Astra
    * Good science fiction movie.
    * It was change of pace seeing a Chinese lead not being super serious and 
      taking on more of a comic role that is often left to a side kick
      character.
* Jurassic World Rebirth
    * Felt very similar to the past movies of paying someone to take them to
       an island to recover.
    * Had the A plot and group and the B plot/group which made it feel longer
      then it needed to be but might have been needed so the main group was
      not alone.

## Music

Didn't realise Last.fm connection to Spotify had expired back in July so
haven't tracking much. I haven't been listening to much as rarely have
headphones or speaks.

### Sleep time Songs

The following songs were on the playlist to help get the little one for bed

* YUNGBLUD & Halsey cover Death Cab for Cutie 'I Will Follow You Into The Dark' [YouTube](https://www.youtube.com/watch?v=ZAYBCJGk07s)
* Gary Jules - "Mad World" [YouTube](https://www.youtube.com/watch?v=18YvjD9oH38)
* Major Lazer & Ellie Goulding - Powerful (feat. Tarrus Riley) [YouTube](https://www.youtube.com/watch?v=o6b9JpBFjd4)

The less often ones are
* Djo - 'End of Beginning' 
* The Dandy Warhols - We Used to Be Friends
* Gavin DeGraw - I Don't want to Be
* The White Stripes - Seven nation Army - mostly because I used to hum this
  previously.

Some others were shorts where they loop different songs.

## Talks

These are some technical talks that I watched this year.

* ["Plan 9 CPU command, in Go, for Linux"][0] by Ron Minnich at FOSDEM 2022.
* ["Internet Yellow Pages"][1] by Romain Fontugne at RIPE 86.
* ["Multiplayer Bloopers: Common networking pitfalls explained with painful examples"][2]
  by Jiří Starý and Erick Passos at Godot Fest 26.

## Future

With the introduction of a very young child into the household, I suspect many
of these will become dreams and won't make any noticeable progress on over the
next few years.

* Continue building out parts for my world building game
* Election counting software (i.e. mentioned in Weekend - AEC and RTMP).
    * Data Collection - During an election in Australia the data is published
      to an FTP server so it needs to be polled and new files downloaded.
    * Data Storage (Database / Parquet etc)
    * Visualisations - Show different views.
* Work towards building image for MicroVM - either from existing distro such
  as Debian or Alpine or build own packages .
    * Explore the OCI to EROFS / etc
* Try to make a EROFS or SquashFS for Alpine, almost atomic respin.
    * Put another way maybe build root FS using Containerfile then add tweaks
      on top to make it bootable - setup overlay fs and persistent storage.
    * Possibly need to consider making an apk package and thus writing a
      APKBUILD to bundle the set-up for the overlay.
* Finish the PBD2JSON project which was really the backbone for a frontend
  that shows the layout of structs.
* Try to come up with a project for atproto.
* Explore idea of using [GMN Head](6)
  with a text to speech and synchronise the lip movements, kind in a VTuber
  fashion. Idea, would be virtual news reader.
* See if [Sculta][7]) could be used to model an open-cut pit with mining solids.


[0]: https://archive.fosdem.org/2022/schedule/event/plan_9_cpu_cmd/
[1]: https://ripe86.ripe.net/archives/video/1073/
[2]: https://media.ccc.de/v/godotfest-26-67-multiplayer-bloopers-common-networking-pitfalls-explained-with-painful-examples
[5]: https://google.github.io/GNM/head/index.html
[6]: https://github.com/wrong-nebula/sculta