## Edge EInk Board

**Board Type:** imx93-jaguar-eink  
**Platform:** NXP i.MX93  
**Description:** Low-power e-ink display controller with advanced power management

# Overview

The Edge EInk board is designed for ultra-low power e-ink display applications. It features advanced suspend/resume functionality, selective wake-on-LAN capabilities, and optimized power management for battery-powered deployments.

# Hardware Features

## Processor
- **NXP i.MX93** dual-core Arm Cortex-A55 + Cortex-M33
- **Low power design** optimized for always-on applications
- **Hardware security** with built-in cryptographic acceleration

## Connectivity
- **WiFi 6 + Bluetooth 5.4 + 802.15.4** via ublox MAYA W2 module (NXP IW612 chipset)
- **Selective wake-on-LAN** with magic packet filtering
- **Bluetooth Low Energy** for device pairing and control
- **LTE cellular modem** support via USB interface

## Power Management
- **Advanced suspend/resume** with sub-second wake times
- **Magic packet wake** for remote system management
- **GPIO-based wake sources** for external triggers
- **Dynamic power scaling** based on workload
- **MCXC143VFM power controller** for external radio power management

## Hardware Pin Mapping

### WiFi SDIO Interface (USDHC2)
| Function | i.MX93 Pin | GPIO | Signal |
|----------|------------|------|--------|
| SDIO Clock | MX93_PAD_SD2_CLK | - | SD2_CLK |
| SDIO Command | MX93_PAD_SD2_CMD | - | SD2_CMD |
| SDIO Data[0-3] | MX93_PAD_SD2_DATA[0-3] | - | SD2_DATA[0-3] |
| SDIO Interrupt | MX93_PAD_ENET2_RD1 | GPIO4_IO25 | SD2_INT |
| WLAN Reset | MX93_PAD_ENET2_RD2 | GPIO4_IO26 | WLAN_RST (Active-Low) |

### Bluetooth UART Interface (LPUART5)
| Function | i.MX93 Pin | Signal | Notes |
|----------|------------|--------|-------|
| BT UART RX | MX93_PAD_DAP_TDO_TRACESWO | LPUART5_TX | Output from i.MX93 |
| BT UART TX | MX93_PAD_DAP_TDI | LPUART5_RX | Input to i.MX93 |
| BT UART CTS | MX93_PAD_DAP_TCLK_SWCLK | LPUART5_CTS_B | Output from i.MX93 |
| BT UART RTS | MX93_PAD_DAP_TMS_SWDIO | LPUART5_RTS_B | Input to i.MX93 |
| BT Reset | MX93_PAD_ENET2_RD0 | GPIO4_IO24 | BT_RST (Active-Low) |

### 802.15.4 SPI Interface (LPSPI3) - Removed in Production
| Function | i.MX93 Pin | Signal | Notes |
|----------|------------|--------|-------|
| SPI Chip Select | MX93_PAD_GPIO_IO08 | LPSPI3_PCS0 | SPI3_SS0 |
| SPI Clock | MX93_PAD_GPIO_IO11 | LPSPI3_SCK | SPI3_SCLK |
| SPI MISO | MX93_PAD_GPIO_IO10 | LPSPI3_SOUT | SPI3_MISO |
| SPI MOSI | MX93_PAD_GPIO_IO09 | LPSPI3_SIN | SPI3_MOSI |
| ZigBee Interrupt | MX93_PAD_ENET2_RD3 | GPIO4_IO27 | ZB_INT |

**Note:** ZigBee/802.15.4 functionality has been removed from the production boards to simplify the design and reduce power consumption.

# Power Management

## Suspend/Resume Functionality

The Edge EInk board implements sophisticated power management designed for e-ink applications:

### Suspend Modes
The board supports multiple suspend modes:
- **s2idle (freeze)** - CPU suspended, devices remain powered
- **mem (deep sleep)** - Maximum power savings with selective wake sources

### Automatic Suspend
```bash
# Suspend the system
sudo systemctl suspend
```

### Wake Sources
The board can wake from:
- **Magic packets** (Wake-on-LAN)
- **USB activity** (when enabled)
- **GPIO interrupts** (external triggers)
- **RTC alarms** (scheduled wake)

## Wake-on-LAN Configuration

### Magic Packet Wake
The board supports selective WiFi wake using WoWLAN (Wake-on-WLAN):

```bash
# Check current WoWLAN status
iw phy mwiphy0 wowlan show

# Enable magic packet wake (automatic on suspend)
sudo systemctl suspend
```

### Remote Wake Commands
From any device on the network:
```bash
# Wake the board using magic packet
wakeonlan 22:ba:36:5c:ae:c5

# Or using etherwake
etherwake 22:ba:36:5c:ae:c5
```

**Note:** The MAC address shown is an example - use `ip addr show wlan0` to get the actual MAC address.

## Power Optimization

### WiFi Power Management
- **Selective wake filtering** - Only magic packets wake the device
- **No broadcast wake** - Network scans and DHCP don't trigger wake
- **Automatic power save** - WiFi enters low-power mode during suspend

### GPIO Configuration
Correct GPIO mappings for i.MX93:
- **WiFi Power GPIO:** 634 (GPIO4_26)
- **Bluetooth Power GPIO:** 632 (GPIO4_24)  
- **WiFi Wake GPIO:** 633 (GPIO4_25)

# Networking

## WiFi Setup

### View Current Status
```bash
# Check WiFi interface
ip addr show wlan0

# Check connection status  
nmcli device status
```

### Connect to Network
```bash
# Add WiFi connection
nmcli con add type wifi con-name "MyNetwork" ssid "MySSID" \
    wifi-sec.key-mgmt wpa-psk wifi-sec.psk "MyPassword"

# Connect
nmcli con up "MyNetwork"
```

### WiFi Firmware Information
```bash
# Check IW612 firmware version
cat /proc/mwlan/adapter0/wlan0/info | grep version
```

## Bluetooth

### Basic Commands
```bash
# Check Bluetooth status
hciconfig -a

# Enable Bluetooth and scan
bluetoothctl power on
bluetoothctl scan on
```

**Note:** Bluetooth uses LPUART4 with DAP pin mapping on the i.MX93 platform.

# Development & Testing

## Local WiFi Testing

For development, you can set up local WiFi credentials without committing them to git:

1. Copy the template:
```bash
cp recipes-support/default-network-manager/default-network-manager/wifi-config.local.example \
   recipes-support/default-network-manager/default-network-manager/wifi-config.local
```

2. Edit the local config:
```bash
# Edit wifi-config.local with your network credentials
WIFI_SSID="YourNetwork"
WIFI_PASSWORD="YourPassword"
```

3. Rebuild the image - the credentials will be included but not committed to git.

## Suspend/Resume Testing

### Test Sequence
```bash
# 1. Suspend the device
ssh fio@192.168.0.90 "sudo systemctl suspend"

# 2. Wait for suspend (5-10 seconds)
sleep 10

# 3. Verify device is suspended
ping -c 1 192.168.0.90 || echo "Device suspended"

# 4. Wake with magic packet
wakeonlan 22:ba:36:5c:ae:c5

# 5. Wait for wake (5-10 seconds)  
sleep 10

# 6. Verify device is awake
ping -c 2 192.168.0.90 && echo "Wake successful!"
```

### Power Management Logs
```bash
# Check suspend/resume logs
sudo journalctl -u eink-suspend.service -f

# Check WoWLAN setup logs
sudo tail -f /var/log/setup-wowlan.log
```

# Troubleshooting

## Suspend Issues
- **Immediate resume:** Check for active wake sources with `cat /sys/power/wakeup_count`
- **Failed suspend:** Review kernel logs with `dmesg | grep -i suspend`
- **GPIO errors:** Verify correct GPIO numbers for i.MX93 platform

## Wake Issues  
- **Magic packet not working:** Verify WoWLAN is enabled with `iw phy mwiphy0 wowlan show`
- **Wrong MAC address:** Check actual WiFi MAC with `ip addr show wlan0`
- **Network issues:** Ensure magic packet sender is on same network

## Bluetooth Issues
- **UART not found:** Verify LPUART4 device tree configuration
- **Invalid BD Address:** Check UART communication and pin mapping
- **Failed initialization:** Review GPIO power control and reset timing

# Image Building

## Machine Configuration
```bash
# Set machine type for Edge EInk board
export MACHINE=imx93-jaguar-eink

# Build factory image
kas build kas/lmp-dynamicdevices.yml
```

## Key Recipes
- **eink-power-management** - Power management and WoWLAN configuration
- **default-network-manager** - Local WiFi testing infrastructure  
- **lmp-device-tree** - Board-specific device tree configuration

# Hardware Revisions

## Supported Versions
- **Hardware Rev 1.0+** - All power management features supported
- **LPUART4 mapping** - Uses DAP pins for Bluetooth UART communication
- **IW612 WiFi module** - Tri-radio with WoWLAN support

For the latest hardware specifications and schematics, contact Dynamic Devices support.
