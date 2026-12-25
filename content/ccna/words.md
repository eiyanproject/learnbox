Words the CCNA lessons use again and again. Every lesson shows these meanings on hover; a lesson's own Chapter 0 wins.

| Term | Meaning |
|---|---|
| **router** | passes traffic between networks |
| **switch** | joins the devices of one network and passes frames between its ports |
| **host** | a device at the end of a network, such as a PC or server |
| **topology** | how the devices and cables are laid out |
| **interface** | a network connection on a device, such as a router port |
| **subinterface** | one physical router port split into several logical ones, one for each VLAN |
| **packet** | one unit of IP traffic |
| **frame** | one unit of Ethernet traffic, which carries a packet over one link |
| **Ethernet** | the usual technology for wired local networks |
| **LAN** | local area network: the devices in one place |
| **WAN** | wide area network: links between distant places |
| **OSI model** | seven layers that describe the jobs of a network |
| **layer 2** | the level of frames and MAC addresses, inside one network |
| **layer 3** | the level of packets and IP addresses, between networks |
| **IP address** | a device's address on a network, such as `192.168.1.10` |
| **IPv4** | addresses of 32 bits, written as four numbers |
| **IPv6** | addresses of 128 bits, written in hexadecimal |
| **MAC address** | the hardware address of a network connection |
| **ARP** | finds the MAC address that belongs to an IP address |
| **subnet** | a range of addresses that reach each other without a router |
| **subnet mask** | shows which part of an address names the network: `255.255.255.0` |
| **wildcard mask** | the opposite of a subnet mask: 0 means "must match", 1 means "any" |
| **network address** | the first address of a subnet; it names the subnet itself |
| **broadcast address** | the last address of a subnet; it reaches every device in it |
| **CIDR** | writing the mask as a number after a slash: `/24` |
| **default gateway** | the router a device sends traffic to when the target is in another network |
| **ping** | a test message that asks a device to answer |
| **broadcast domain** | every device that a broadcast reaches |
| **VLAN** | a separate network inside a switch |
| **native VLAN** | the VLAN whose frames cross a trunk without a tag |
| **access port** | a switch port that belongs to one VLAN |
| **trunk** | a link that carries several VLANs, with a tag on each frame |
| **802.1Q** | the standard for the VLAN tag in a frame |
| **inter-VLAN routing** | passing traffic from one VLAN to another through a router |
| **spanning tree**, **STP** | blocks spare links so that frames do not circle for ever |
| **root bridge** | the switch that spanning tree measures every path from |
| **EtherChannel** | several cables between two switches used as one link |
| **routing table** | the list of networks a router knows and where to send traffic for each |
| **static route** | a route you type in yourself |
| **default route** | the route used when no other one fits: `0.0.0.0/0` |
| **longest prefix match** | the most exact route wins |
| **next hop** | the next router on the way |
| **administrative distance** | how far a router trusts the source of a route; lower wins |
| **metric** | how a routing protocol compares its own paths; lower wins |
| **OSPF** | a protocol by which routers tell each other about their networks |
| **neighbour** | a router next to this one that talks to it directly |
| **DHCP** | gives addresses to devices automatically |
| **DNS** | the system that turns names into IP addresses |
| **NAT** | changes the address on a packet, usually from private to public |
| **PAT** | NAT that lets many devices share one public address, told apart by port numbers |
| **ACL** | access control list: rules that let traffic through or drop it |
| **implicit deny** | whatever no rule allows is dropped |
| **SSH** | a way to log in to a device over an encrypted connection |
| **NTP** | keeps the clocks of devices the same |
| **SNMP** | lets a monitoring system read values from devices |
| **syslog** | messages that devices send to a log |
| **QoS** | quality of service: letting urgent traffic go first |
| **IOS** | the operating system of Cisco devices |
| **port security** | limits which devices may use a switch port |
| **TCP** | a connection that delivers every byte, in order |
| **UDP** | single messages sent with no check that they arrive |
| **bandwidth** | how much data a link can carry each second |

| Command | What it does |
|---|---|
| `enable` | goes to the mode in which you may see and change everything |
| `configure terminal` | goes to the mode for changing the configuration |
| `no shutdown` | switches an interface on |
| `show ip route` | shows the routing table |
| `show ip interface brief` | shows every interface with its address and state |
| `show vlan brief` | shows the VLANs and their ports |
| `show running-config` | shows the configuration in use now |
