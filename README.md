# SNMP GetRequest Implementation

This project is a beginner-friendly implementation of an SNMP GET request using Python and the `pysnmp` library. It retrieves the **System Name** and **System Uptime** from a local (or remote) SNMP agent.

## Features
- Modular design with a dedicated configuration file (`config.py`).
- Asynchronous SNMP GET request using the modern PySNMP 7.x API.
- Error handling for connection failures (e.g., timeout) and invalid OIDs.
- Formatted, clean terminal output.

## Prerequisites

1. **Python 3.8+**
2. **Local SNMP Agent (`snmpd`)** running and configured to accept requests with your community string.

## Installation

1. Navigate to the project directory.
2. It's recommended to create a virtual environment:
   ```bash
   python -m venv venv
   
   # On Windows:
   .\venv\Scripts\activate
   
   # On Linux/macOS:
   source venv/bin/activate
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Starting an SNMP Agent (snmpd)

### On Linux (Ubuntu/Debian)
1. Install snmpd: `sudo apt-get install snmpd`
2. Edit `/etc/snmp/snmpd.conf` to configure your community string (e.g., `rocommunity public`).
3. Restart the service: `sudo systemctl restart snmpd`

### On Windows
You can enable the SNMP Service via "Turn Windows features on or off" -> "Simple Network Management Protocol (SNMP)", or by installing an agent like [Net-SNMP for Windows](http://www.net-snmp.org/download.html). Ensure the community string is set to `public` (or match it in `config.py`).

## How to Run the Program

1. Open `config.py` and modify the `TARGET_IP`, `PORT`, and `COMMUNITY_STRING` if necessary. By default, it targets `localhost:161` with the community string `public`.
2. Run the main script:
   ```bash
   python snmp_get.py
   ```

## Sample Output

**Success Example:**
```text
--- Initiating SNMP GET Request ---
Target: localhost:161
Community: public
-----------------------------------
[+] Request Successful! Results:

  * System Name: My-Linux-Server
  * System Uptime: 1450200

-----------------------------------
```

**Timeout Example (Agent not running):**
```text
--- Initiating SNMP GET Request ---
Target: localhost:161
Community: public
-----------------------------------
[!] Error Indication (Connection issue): No SNMP response received before timeout
```
