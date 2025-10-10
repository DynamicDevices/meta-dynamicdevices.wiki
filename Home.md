# Dynamic Devices Edge Computing - Engineer's Guide

**🎯 Get productive in 30 minutes** | **🔧 Task-focused workflows** | **📋 Concise technical references**

This wiki provides **engineer-focused documentation** for Dynamic Devices Edge Computing platforms. Content is organized by **what you need to accomplish**, not by board type.

---

## 🚀 **Quick Start** *(New engineers start here)*

**⏱️ 30 minutes to working system**

| Guide | Time | Purpose |
|-------|------|---------|
| [[Quick-Start-01-Board-Setup-Checklist|01-Board-Setup-Checklist]] | 5 min | Power on, validate hardware |
| [[Quick-Start-02-First-Boot-Validation|02-First-Boot-Validation]] | 10 min | Login, test basic functionality |
| [[Quick-Start-03-Development-Environment-Setup|03-Development-Environment-Setup]] | 15 min | Tools, SSH, build environment |

**✅ Success criteria:** SSH access, network connectivity, build environment ready

---

## 💻 **Development Workflows** *(Daily engineering tasks)*

**⏱️ 5-30 minutes per task**

| Workflow | Frequency | Purpose |
|----------|-----------|---------|
| [[Development-Workflows-Building-and-Flashing|Building-and-Flashing]] | Daily | Core development cycle |
| [[Development-Workflows-Board-Programming-With-Foundries-Builds|Board-Programming-with-Foundries-Builds]] | Daily | Use pre-built images |
| [[Testing-And-Validation]] | Per feature | Validate functionality |
| [[Development-Workflows-Debugging-and-Troubleshooting|Debugging-and-Troubleshooting]] | As needed | Fix problems fast |
| [[Development-Workflows-Boot-Profiling-Guide|Boot-Profiling-Guide]] | Optimization | Performance tuning |
| [[Development-Workflows-Recipe-Development-Guide|Recipe-Development-Guide]] | As needed | Create/modify Yocto recipes |
| [[Development-Workflows-Build-Monitoring-Guide|Build-Monitoring-Guide]] | As needed | Monitor builds, debug failures |

**🎯 Focus:** Get things done efficiently with minimal friction

---

## 🔧 **Hardware Reference** *(Technical specifications)*

**⏱️ 2-5 minutes lookup time**

### Board-Specific Quick References
| Board | SoC | Key Features | Pinout Guide |
|-------|-----|--------------|--------------|
| **Edge AI** | i.MX8MM | Audio, USB Audio Gadget, Sensors, Radar | [[Hardware-Reference-Edge-AI-Pinout-And-Interfaces|Edge-AI-Pinout-and-Interfaces]] |
| **Edge EInk** | i.MX93 | E-Ink, Low Power, Security | [[Hardware-Reference-Edge-EInk-Pinout-And-Interfaces|Edge-EInk-Pinout-and-Interfaces]] |

### Detailed Hardware Specs
- [[Hardware-Reference-Edge-AI-Board|Edge-AI-Board]] - Complete hardware documentation
- [[Hardware-Reference-Edge-EInk-Board|Edge-EInk-Board]] - Complete hardware documentation  
- [[Development-Setup-Serial-Port-Configuration]] - LPUART setup and troubleshooting
- [[Edge-EV-Board]] - Clean energy management
- [[Edge-GW-Board]] - Communications gateway

**🎯 Focus:** Find the pin, spec, or interface you need immediately

---

## 🔌 **Feature Guides** *(Functionality deep-dives)*

**⏱️ 15-60 minutes per feature**

| Feature | Boards | Guide |
|---------|--------|-------|
| **Audio System** | Edge AI | [[Feature-Guides-Audio-Development|Audio-Development]] |
| **USB Audio Integration** | Edge AI | [[Feature-Guides-USB-Audio-Integration]] |
| **Wireless** | All | [[Feature-Guides-Wireless-Configuration|Wireless-Configuration]] |
| **IW612 WiFi/BT** | Edge AI | [[Hardware-Fixes-IW612-Power-Management-Fix]] |
| **E-Ink Display** | Edge EInk | [[Hardware-Testing-EInk-Display-Testing]] |
| **Security** | Edge EInk | [[Feature-Guides-Security-And-Encryption|Security-and-Encryption]] |
| **Power Management** | Edge EInk | [[Edge-EInk-Power-Management]] |

### Integration Guides
- [[Feature-Guides-WiFi-BLE-Onboarding-Improv]] - WiFi setup via Bluetooth
- [[Security-Edge-Board-Security-Guide]] - Security implementation

### Power Optimization Guides
- [[Development-Workflows-Power-Analysis-Tools-Guide|Power Analysis Tools Guide]] - Comprehensive power analysis for DEV_MODE builds
- [[Development-Workflows-Power-Analysis-Quick-Reference|Power Analysis Quick Reference]] - Essential commands and workflow

**🎯 Focus:** Complete implementation guides for specific functionality

---

## 📚 **Advanced Topics** *(Complex customization)*

**⏱️ 1-4 hours per topic**

| Topic | Purpose | Guide |
|-------|---------|-------|
| **CI/CD Setup** | Automated builds | [[Advanced-Topics-Ci-Cd-Setup-Guide|CI-CD-Setup-Guide]] |
| **CM33 Firmware** | Cortex-M33 development | [[Advanced-Topics-Cm33-Firmware-Guide|CM33-Firmware-Guide]] |
| **Private Builds** | Custom repositories | [[Building-With-Private-Repositories]] |

**🎯 Focus:** Advanced customization and production deployment

---

## 🛠️ **Development Tools & Setup**

### Essential Tools
- **Build System:** [[Development-Setup-Yocto-SDK-Installation]]
- **Board Programming:** [[Development-Workflows-Board-Flashing-Guide|Flashing Guide]]
- **Build Management:** [[Development-Workflows-Production-Development-Builds|Production vs Development]]
- **Power Analysis:** [[Development-Workflows-Power-Analysis-Tools-Guide|Power Analysis Tools Guide]]
- **Quick Reference:** [[Development-Workflows-Power-Analysis-Quick-Reference|Power Analysis Quick Reference]]

### Private Repository Support
- [[Private-Repository-Builds]] - SSH key setup
- [[Building-With-Private-Repositories]] - Complete guide

---

## 🆘 **Support & Troubleshooting**

### Quick Help
- **Boot Issues:** [[Development-Workflows-Debugging-and-Troubleshooting|Debugging-and-Troubleshooting]]
- **Hardware Issues:** [[Hardware-Reference-Troubleshooting]]
- **Serial Port Issues:** [[Development-Setup-Serial-Port-Configuration]]
- **Registration Issues:** [[Troubleshooting-Foundries-Registration|Troubleshooting Registration]]
- **Performance Issues:** [[Development-Workflows-Boot-Profiling-Guide|Boot-Profiling-Guide]]

### Contact Support
- **Email:** info@dynamicdevices.co.uk
- **GitHub Issues:** [Technical problems with reproducible steps](https://github.com/DynamicDevices/meta-dynamicdevices/issues)
- **Documentation:** This wiki for self-service solutions

---

## 📋 **Engineer's Workflow Checklist**

### New Project Setup (First Time)
- [ ] Complete [[Quick-Start-01-Board-Setup-Checklist|Quick-Start]] guides (30 minutes)
- [ ] Read hardware reference for your board (10 minutes)  
- [ ] Set up [[Quick-Start-03-Development-Environment-Setup|development environment]] (15 minutes)
- [ ] Test [[Development-Workflows-Building-and-Flashing|build and flash]] workflow (30 minutes)

### Daily Development Cycle
- [ ] Make code changes
- [ ] [[Development-Workflows-Building-and-Flashing|Build and flash]] (5-15 minutes)
- [ ] [[Testing-And-Validation|Test and validate]] (5-10 minutes)
- [ ] [[Development-Workflows-Debugging-and-Troubleshooting|Debug issues]] if needed

### Feature Integration
- [ ] Check [[Feature-Guides-Audio-Development|Feature-Guides]] for your specific needs
- [ ] Follow integration guide step-by-step
- [ ] Validate with [[Testing-And-Validation|testing procedures]]

---

## 🎯 **Quick Navigation by Task**

| I want to... | Go to... |
|---------------|----------|
| **Get my board working** | [[Quick-Start-01-Board-Setup-Checklist|Quick-Start]] |
| **Build and program** | [[Development-Workflows-Building-and-Flashing|Building-and-Flashing]] |
| **Find a GPIO pin** | [[Hardware-Reference-Edge-EInk-Board|Hardware-Reference]] |
| **Add audio support** | [[Feature-Guides-Audio-Development|Audio-Development]] |
| **Fix boot problems** | [[Development-Workflows-Debugging-and-Troubleshooting|Debugging-and-Troubleshooting]] |
| **Set up WiFi** | [[Feature-Guides-Wireless-Configuration|Wireless-Configuration]] |
| **Optimize performance** | [[Development-Workflows-Boot-Profiling-Guide|Boot-Profiling-Guide]] |
| **Deploy to production** | [[Advanced-Topics-Ci-Cd-Setup-Guide|Advanced-Topics]] |

---

**💡 Pro Tip:** Bookmark the [[Hardware-Reference-Edge-EInk-Board|Hardware-Reference]] and [[Development-Workflows-Building-and-Flashing|Development-Workflows]] sections - you'll use them daily!