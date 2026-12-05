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

## Format partitions - Loop device
Format the parititions using a loop device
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

```sh

```

## TODO
* Make the ls/sgdisk optional
* Set-up boot loader

