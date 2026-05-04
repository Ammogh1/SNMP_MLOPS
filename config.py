# config.py
# Configuration file for SNMP GET Request project

# Target configuration
TARGET_IP = 'localhost'


PORT = 161
COMMUNITY_STRING = 'public'

# OIDs to query
# 1.3.6.1.2.1.1.5.0: SNMPv2-MIB::sysName.0
OID_SYS_NAME = '1.3.6.1.2.1.1.5.0'

# 1.3.6.1.2.1.1.3.0: SNMPv2-MIB::sysUpTime.0
OID_SYS_UPTIME = '1.3.6.1.2.1.1.3.0'
