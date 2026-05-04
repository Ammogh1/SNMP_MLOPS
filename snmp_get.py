import asyncio
import config
from pysnmp.hlapi.asyncio import *

async def snmp_get_request(ip, port, community, oids):
    """
    Perform an SNMP GET request for the given OIDs using PySNMP 7.x asynchronous API.
    """
    print(f"--- Initiating SNMP GET Request ---")
    print(f"Target: {ip}:{port}")
    print(f"Community: {community}")
    print("-" * 35)

    try:
        # Prepare OID identities
        object_types = [ObjectType(ObjectIdentity(oid)) for oid in oids]

        transport_target = await UdpTransportTarget.create((ip, port), timeout=2.0, retries=1)

        # Execute the GET command
        errorIndication, errorStatus, errorIndex, varBinds = await get_cmd(
            SnmpEngine(),
            CommunityData(community, mpModel=0), # mpModel=0 means SNMPv1. Can be 1 for SNMPv2c
            transport_target,
            ContextData(),
            *object_types
        )

        if errorIndication:
            # Handle connection errors (e.g. timeout)
            print(f"[!] Error Indication (Connection issue): {errorIndication}")
            return False
            
        elif errorStatus:
            # Handle agent-side errors (e.g. invalid OID)
            print(f"[!] Error Status (Agent-side issue): {errorStatus.prettyPrint()} "
                  f"at {errorIndex and varBinds[int(errorIndex) - 1][0] or '?'}")
            return False
            
        else:
            # Success, process results
            print("[+] Request Successful! Results:\n")
            for varBind in varBinds:
                oid_received = varBind[0].prettyPrint()
                value_received = varBind[1].prettyPrint()
                
                # Map OID to a human-readable label based on config
                label = "Unknown"
                if config.OID_SYS_NAME in oid_received:
                    label = "System Name"
                elif config.OID_SYS_UPTIME in oid_received:
                    label = "System Uptime"
                else:
                    label = f"OID: {oid_received}"
                    
                print(f"  * {label}: {value_received}")
            print("\n" + "-" * 35)
            return True

    except Exception as e:
        print(f"[!] An unexpected error occurred during execution: {e}")
        return False

def main():
    # List of OIDs we want to retrieve
    oids_to_query = [
        config.OID_SYS_NAME,
        config.OID_SYS_UPTIME
    ]
    
    # Run the async request
    asyncio.run(snmp_get_request(
        config.TARGET_IP, 
        config.PORT, 
        config.COMMUNITY_STRING, 
        oids_to_query
    ))

if __name__ == '__main__':
    main()
