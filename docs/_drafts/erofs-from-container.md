
Follow-up to the [Linux microvm post][0], where instead of putting Valkey from
a container into the inital RAM filesystem it put ito a [EROFS][1].

## Kernel

* Device Drivers  -> Block devices > Virtio block driver
    * The config name for this setting is [CONFIG_VIRTIO_BLK][3]
* Device Drivers  -> Block devices > Virtio block driver
    * Not required yet, but wanted option for NBD at the kernel level without
      relying on QEMU doing it.
* Device Drivers  -> Block devices > Loopback device support 
    * BLK_DEV_LOOP
* File Systems -> Miscellaneous filesystems -> EROFS filesystem support
    * EROFS_FS
    * There is also option for LZMA, DEFLATE, Zstdard.
    * Default is LZ4 so will leave it as that.

Plan 9 Resource Sharing Support (9P2000)   
                                           
## Create image


Creating the image uses:
* `skoepo` - Copy from registry to local
* `umoci` - unpack the image
* `mkfs.erofs` - create a EROFS image and is provided by erofs-utils.

```sh
fetch_tools()
{
    if [ ! -f umoci.linux.amd64 ]; then
        wget https://github.com/opencontainers/umoci/releases/download/v0.6.0/umoci.linux.amd64
    fi
    if [ ! -f skopeo-linux-amd64 ]; then
        wget https://github.com/lework/skopeo-binary/releases/download/v1.20.0/skopeo-linux-amd64
    fi
    chmod +x umoci.linux.amd64 skopeo-linux-amd64
}

build()
{
    work_area=$(mktemp -d)
    start=$(pwd)
    image_with_tag=$(echo "$1" | awk -F'/' '{n=$NF; split(n,a,":"); name=a[1]; tag=(a[2]?a[2]:""); print name (tag?":"tag:"") }' -)
    image=$(echo "$image_with_tag" | sed 's/:.*//')
    tag=$(echo "$image_with_tag" | sed 's/.*://')
    (cd $work_area && "$start/skopeo-linux-amd64" --insecure-policy copy "docker://$1" "oci:$image_with_tag")
    ./umoci.linux.amd64 unpack --image "$work_area/$image_with_tag" "$work_area/unpacked"
    mkfs.erofs "${image}_${tag}.${ext}" "$work_area/unpacked/rootfs/"
}

fetch_tools
build "$repo" "$ext"
```

### Listing
```sh
dump.erofs valkey_9.0.0.erofs --ls --path=/usr/local/bin/
```

```
Path : /usr/local/bin
Size: 369  On-disk size: 369  directory
NID: 1947762   Links: 2   Layout: 2   Compression ratio: 100.00%
Inode size: 64   Xattr size: 0
Uid: 0   Gid: 0  Access: 0755/rwxr-xr-x
Timestamp: 2025-12-04 22:35:33.000000000

       NID TYPE  FILENAME
   1947762    2  .
      5708    2  ..
   2116818    1  docker-entrypoint.sh
   1710589    7  redis-benchmark
    686589    7  redis-check-aof
   1979133    7  redis-check-rdb
    702205    7  redis-cli
    703613    7  redis-sentinel
    692605    7  redis-server
   3180928    1  valkey-benchmark
   2011773    7  valkey-check-aof
   2062973    7  valkey-check-rdb
   3181056    1  valkey-cli
    693501    7  valkey-sentinel
   3181000    1  valkey-server
```

## Usage

### Device Setup

Legacy argument
```sh
-drive file=valkey_9.0.0.erofs,format=raw,media=disk,if=virtio
```

New
```sh
-blockdev driver=file,node-name=app_image,filename=valkey_9.0.0.erofs -device virtio-blk-device,drive=app_image
```

#`-blockdev driver=file,node-name=disk,filename=disk.img`


## Mounting

```sh
mkdir /mnt/app
mount /dev/vda /mnt/app
```

## Run
```sh
chroot /mnt/app
/usr/local/bin/valkey-server
```

Issue: 
> `102:M 01 Jan 1970 03:57:57.772 # Failed opening the temp RDB file temp-102.rdb (in server root dir /) for saving: Read-only file system`

Fix:
- Mount writable directory
- Mount overlay FS with write to another volume.

## TOOD

* Look at setting up overlay FS
* Look at handling bind mount equivalent -> i.e store data.
    * For the VM case it might be a case of kernel + initrd + 

[0]: previous-post
[1]: https://erofs.docs.kernel.org/en/latest/
[3]: https://www.kernelconfig.io/CONFIG_VIRTIO_BLK