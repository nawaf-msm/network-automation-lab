"""Simulation-based network automation lab (no physical devices)."""
import ipaddress
def vlan_plan(vlans):
    return [{"vlan":v,"name":n,"subnet":str(ipaddress.ip_network(f"192.168.{v}.0/24"))} for v,n in vlans]
def route_table(routes):
    return sorted(routes, key=lambda r: ipaddress.ip_network(r["network"]).prefixlen, reverse=True)
def troubleshoot(symptom):
    steps={"no_connectivity":["Check link/interface state","Verify IP/mask/gateway","Ping gateway","Check VLAN/trunk","Review routing table"],
           "high_latency":["Measure baseline latency","Check packet loss","Inspect interface errors","Check QoS/congestion"],
           "dns_failure":["Ping by IP","Check DNS server config","Test resolver"]}
    return steps.get(symptom,["Define symptom","Isolate layer","Test hypothesis","Document fix"])
SNMP_OIDS={"sysDescr":"1.3.6.1.2.1.1.1.0","sysUpTime":"1.3.6.1.2.1.1.3.0","ifInOctets":"1.3.6.1.2.1.2.2.1.10"}
