# Lesson 6 lab: SNMP commands (tested on CML, December 2026)

Lab: R1 and R2 (IOL-XE 26.2, OSPF area 0 on 10.1.2.0/24) and NMS (Ubuntu 24.04, net-snmp) at 192.0.2.50. R1 E0/1 is 192.0.2.1.

## 1. Check the lab first (R1)
```
show ip ospf neighbor
ping 192.0.2.50
show snmp
```
`show snmp` answers "%SNMP agent not enabled".

## 2. SNMPv2c on R1
New IOS-XE releases run in secure mode and refuse v2c ("Insecure configurations are not permitted in secure mode"), because the community string travels in clear text. For the lab only:
```
conf t
system mode insecure
snmp-server community NL-RO RO
snmp-server location Lab-Rack-1
snmp-server contact noc@example.com
snmp-server host 192.0.2.50 version 2c NL-TRAP
snmp-server enable traps snmp linkdown linkup
end
show snmp community
show snmp host
```

## 3. Poll R1 from the NMS (Get and Walk)
Ubuntu ships without the standard MIB files, so we use numeric OIDs and turn MIB loading off:
```
echo "mibs :" | sudo tee /etc/snmp/snmp.conf
snmpget -v2c -c NL-RO 192.0.2.1 1.3.6.1.2.1.1.5.0 1.3.6.1.2.1.1.3.0 1.3.6.1.2.1.1.6.0
snmpwalk -v2c -c NL-RO 192.0.2.1 1.3.6.1.2.1.2.2.1.2
snmpget -v2c -c WRONG 192.0.2.1 1.3.6.1.2.1.1.5.0
```
| OID | Name | What R1 returned |
|---|---|---|
| 1.3.6.1.2.1.1.5.0 | sysName.0 | R1 |
| 1.3.6.1.2.1.1.3.0 | sysUpTime.0 | uptime in hundredths of a second |
| 1.3.6.1.2.1.1.6.0 | sysLocation.0 | Lab-Rack-1 |
| 1.3.6.1.2.1.2.2.1.2 | ifDescr (walk) | every interface name |

The wrong community gets no reply at all, just a timeout.

On R1, `show snmp` shows the Get-request and Response counters going up.

## 4. Receive a trap (NMS listens on UDP 162)
On the NMS (Ubuntu's own trap socket already holds port 162, so stop it first):
```
sudo systemctl stop snmptrapd.socket
sudo snmptrapd -f -Lo
```
On R1:
```
conf t
interface e0/0
 shutdown
 no shutdown
end
```
The NMS prints a linkDown trap, then a linkUp trap.

## 5. SNMPv3 authPriv
On R1:
```
conf t
snmp-server group NL-V3 v3 priv
snmp-server user nladmin NL-V3 v3 auth sha Auth-Pass-1 priv aes 128 Priv-Pass-1
end
show snmp user
show run | include snmp-server user
```
The v3 user does not appear in the running config. That is by design, because it holds the keys.

On the NMS:
```
snmpget -v3 -l authPriv -u nladmin -a SHA -A Auth-Pass-1 -x AES -X Priv-Pass-1 192.0.2.1 1.3.6.1.2.1.1.5.0
```

## 6. Clean up: remove v2c and go back to secure mode (R1)
```
conf t
no snmp-server host 192.0.2.50 version 2c NL-TRAP
no snmp-server community NL-RO
no system mode insecure
end
```
(`system mode secure` isn't a command; use `no system mode insecure`.)

Lab passwords only. Use your own strong passwords in a real network.
