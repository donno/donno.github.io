---
name: Moonray Snap to Container
---

1. Download snap
2. Unpackage the snap

```
snap download openmoonray
unsquashfs ~/openmoonray_23.snap
```


Notes
-----

### snap.yaml

This defines bunch of metadata
* title
* version
* description
* licence
* commands
* enviroment 

## Contents

```
$ ls ./squashfs-root/opt/MoonRay/installs/bin/
akepreview  exrmultipart  exrstdattr  idiff  iinfo  maketx    testtex       usdrecord
exrenvmap  exrinfo    exrmaketiled    exrmultiview  iconvert    igrep  ispc   oiiotool  usdGenSchema

$ ls ./squashfs-root/opt/MoonRay/installs/openmoonray/bin/
affinityMapTool  arras_render     hd_render    moonray_gui     numaInfo            rdl2_localize  rdla_gui          run_minicoord  shmFootmarkDump    threadPoolExecutorTest
arras4_node      breakpadProcess  hd_usd2rdl   moonray_gui_v2  rdl2_compare        rdl2_migrate   rdla_wedge        run_node       shmUtilTool        usd_mipmap_images
arras4_router    denoise          infoRecDump  msgInfo         rdl2_convert        rdl2_print     runComp           shmFbDump      snapshotDeltaDump  verifyMcrtFeedback
arras4test       execComp         moonray      msgPlay         rdl2_json_exporter  rdla_filter    run_arras_render  shmFbTool      sockTest
```


Library paths:
* ./squashfs-root/opt/MoonRay/installs/lib/
  * Thsi one had libusd, libOpenmImageIO.
* ./squashfs-root/opt/MoonRay/installs/openmoonray/lib/
  * This one has libapplication.so


## Experimenting

Run `./squashfs-root/opt/MoonRay/installs/openmoonray/bin/moonray` resulted in:
`./squashfs-root/opt/MoonRay/installs/openmoonray/bin/moonray: error while loading shared libraries: libapplication.so: cannot open shared object file: No such file or directory`

This is where honouring the snap.yaml would work.

```
export SNAP=$(pwd)/squashfs-root/
export PATH=$SNAP/usr/bin:$SNAP/bin:/usr/bin:/bin
export LD_LIBRARY_PATH=$SNAP/opt/MoonRay/installs/openmoonray/lib:$SNAP/opt/MoonRay/installs/lib:$SNAP/usr/lib:$SNAP/usr/lib/x86_64-linux-gnu:$SNAP/usr/lib/x86_64-linux-gnu/lapack:$SNAP/usr/lib/x86_64-linux-gnu/blas:$SNAP/opt/MoonRay/installs/openmoonray/rdl2dso

"$SNAP/opt/MoonRay/installs/openmoonray/bin/moonray"
```

Now it works.

If I was going to make this a regular thing, I would be tempted to write a little script (likely Python) that could take the snap.yaml and handle the defined apps.
