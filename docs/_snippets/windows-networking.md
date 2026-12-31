---
---

## Local to Export
Say you ahve a service being hosted on 127.0.0.1:9931 and you want it accessible to another machine on your network.
Enter the "portproxy" feature:

```
netsh interface portproxy add v4tov4 listenaddress=0.0.0.0 listenport=9993 connectaddress=127.0.0.1 connectport=9931
netsh advfirewall firewall add rule name="Forward Port 9993" dir=in action=allow protocol=TCP localport=9993
```