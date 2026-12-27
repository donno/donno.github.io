---
name: Make Bootable Linux Image
---

This is a work in progress

```sh
apk add gptfdisk dosfstools e2fsprogs

image_name=linux-image-x86_64.img

truncate -s 4G "$image_name"
ls -lh "$image_name"

sgdisk --clear \
  --new=1:1MiB:+512MiB --typecode=1:EF00 --change-name=1:EFI \
  --new=2:0:0 --typecode=2:4f68bce3-e8cd-4db1-96e7-fbcaf984b709 \
  --change-name=2:Linux-root \
  "$image_name"

# Confirm it worked.
sgdisk --print "$image_name"
```

* `4f68bce3-e8cd-4db1-96e7-fbcaf984b709` is the Partition Type UUID for root parition `amd64`
  from the [The Discoverable Partitions Specification (DPS)](0).

## Format partitions - Loop device
Format the parititions using a loop device.
```sh
# Create loop device with the image.
losetup -d /dev/loop0
losetup -P /dev/loop0 "$image_name"
ls -l /dev/loop0*

# Format the loop device
mkfs.fat -F 32 /dev/loop0p1
mkfs.ext4 -L alpine-root /dev/loop0p2
```

## Format partitions - Offsets
Format the parittions in-place.
```sh
# EFI: offset 1 MiB; size 512 MiB
mkfs.fat --offset=2048 -F 32 "$image_name" 524288

# Root: offset 537 MiB; size 3.5 GiB
mkfs.ext4 -L linux-root \
  -E offset=537919488 \
  "$image_name" 917248
```

## TODO
* Make the ls/sgdisk optional
* Set-up boot loader


[0]: https://uapi-group.org/specifications/specs/discoverable_partitions_specification/
