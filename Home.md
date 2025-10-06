# Dynamic Devices Edge Computing - Engineer's Guide

**🎯 Get productive in 30 minutes** | **🔧 Task-focused workflows** | **📋 Concise technical references**

This wiki provides **engineer-focused documentation** for Dynamic Devices Edge Computing platforms. Content is organized by **what you need to accomplish**, not by board type.

---

## 🚀 **Quick Start** *(New engineers start here)*

**⏱️ 30 minutes to working system**

| Guide | Time | Purpose |
|-------|------|---------|
| [01-Board-Setup-Checklist](Quick-Start-01-Board-Setup-Checklist) | 5 min | Power on, validate hardware |
| [02-First-Boot-Validation](Quick-Start-02-First-Boot-Validation) | 10 min | Login, test basic functionality |
| [03-Development-Environment-Setup](Quick-Start-03-Development-Environment-Setup) | 15 min | Tools, SSH, build environment |

**✅ Success criteria:** SSH access, network connectivity, build environment ready

---

## 💻 **Development Workflows** *(Daily engineering tasks)*

**⏱️ 5-30 minutes per task**

| Workflow | Frequency | Purpose |
|----------|-----------|---------|
| [Building-and-Flashing](Development-Workflows-Building-and-Flashing) | Daily | Core development cycle |
| [Board-Programming-with-Foundries-Builds](Development-Workflows-Board-Programming-with-Foundries-Builds) | Daily | Use pre-built images |
| [Testing-and-Validation](Testing-and-Validation) | Per feature | Validate functionality |
| [Debugging-and-Troubleshooting](Development-Workflows-Debugging-and-Troubleshooting) | As needed | Fix problems fast |
| [Boot-Profiling-Guide](Development-Workflows-Boot-Profiling-Guide) | Optimization | Performance tuning |
| [Recipe-Development-Guide](Development-Workflows-Recipe-Development-Guide) | As needed | Create/modify Yocto recipes |
| [Build-Monitoring-Guide](Development-Workflows-Build-Monitoring-Guide) | As needed | Monitor builds, debug failures |

**🎯 Focus:** Get things done efficiently with minimal friction

---

## 🔧 **Hardware Reference** *(Technical specifications)*

**⏱️ 2-5 minutes lookup time**

### Board-Specific Quick References
| Board | SoC | Key Features | Pinout Guide |
|-------|-----|--------------|--------------|
| **Edge AI** | i.MX8MM | Audio, USB Audio Gadget, Sensors, Radar | [Edge-AI-Pinout-and-Interfaces](Hardware-Reference-Edge-AI-Pinout-and-Interfaces) |
| **Edge EInk** | i.MX93 | E-Ink, Low Power, Security | [Edge-EInk-Pinout-and-Interfaces](Hardware-Reference-Edge-EInk-Pinout-and-Interfaces) |

### Detailed Hardware Specs
- [Edge-AI-Board](Hardware-Reference-Edge-AI-Board) - Complete hardware documentation
- [Edge-EInk-Board](Hardware-Reference-Edge-EInk-Board) - Complete hardware documentation  
- [Serial-Port-Configuration](Serial-Port-Configuration.md) - LPUART setup and troubleshooting
- [Edge-EV-Board](Edge-EV-Board.md) - Clean energy management
- [Edge-GW-Board](Edge-GW-Board.md) - Communications gateway

**🎯 Focus:** Find the pin, spec, or interface you need immediately

---

## 🔌 **Feature Guides** *(Functionality deep-dives)*

**⏱️ 15-60 minutes per feature**

| Feature | Boards | Guide |
|---------|--------|-------|
| **Audio System** | Edge AI | [Audio-Development](Feature-Guides-Audio-Development) |
| **USB Audio Integration** | Edge AI | [USB-Audio-Integration](USB-Audio-Integration.md) |
| **Wireless** | All | [Wireless-Configuration](Feature-Guides-Wireless-Configuration) |
| **IW612 WiFi/BT** | Edge AI | [IW612-Power-Management-Fix](IW612-Power-Management-Fix.md) |
| **E-Ink Display** | Edge EInk | [E-Ink-Display-Testing](E-Ink-Display-Testing.md) |
| **Security** | Edge EInk | [Security-and-Encryption](Feature-Guides-Security-and-Encryption) |
| **Power Management** | Edge EInk | [Edge-EInk-Power-Management](Edge-EInk-Power-Management.md) |

### Integration Guides
- [Onboarding-to-WiFi-with-BLE-Serial-using-Improv](Onboarding-to-WiFi-with-BLE-Serial-using-Improv.md) - WiFi setup via Bluetooth
- [Securing-Edge-Boards](Securing-Edge-Boards.md) - Security implementation

### Power Optimization Guides
- [Power Analysis Tools Guide](Development-Workflows-Power-Analysis-Tools-Guide) - Comprehensive power analysis for DEV_MODE builds
- [Power Analysis Quick Reference](Development-Workflows-Power-Analysis-Quick-Reference) - Essential commands and workflow

**🎯 Focus:** Complete implementation guides for specific functionality

---

## 📚 **Advanced Topics** *(Complex customization)*

**⏱️ 1-4 hours per topic**

| Topic | Purpose | Guide |
|-------|---------|-------|
| **CI/CD Setup** | Automated builds | [CI-CD-Setup-Guide](Advanced-Topics-CI-CD-Setup-Guide) |
| **CM33 Firmware** | Cortex-M33 development | [CM33-Firmware-Guide](Advanced-Topics-CM33-Firmware-Guide) |
| **Private Builds** | Custom repositories | [Building-with-Private-Repositories](Building-with-Private-Repositories.md) |

**🎯 Focus:** Advanced customization and production deployment

---

## 🛠️ **Development Tools & Setup**

### Essential Tools
- **Build System:** [Yocto SDK Installation](Yocto-SDK-Installation.md)
- **Board Programming:** [Flashing Guide](Flashing-an-Edge-board-with-a-Yocto-Embedded-Linux-image.md)
- **Build Management:** [Production vs Development](Moving-between-Production-and-Development-builds.md)
- **Power Analysis:** [Power Analysis Tools Guide](Development-Workflows-Power-Analysis-Tools-Guide)
- **Quick Reference:** [Power Analysis Quick Reference](Development-Workflows-Power-Analysis-Quick-Reference)

### Private Repository Support
- [Private-Repository-Builds](Private-Repository-Builds.md) - SSH key setup
- [Building-with-Private-Repositories](Building-with-Private-Repositories.md) - Complete guide

---

## 🆘 **Support & Troubleshooting**

### Quick Help
- **Boot Issues:** [Debugging-and-Troubleshooting](Development-Workflows-Debugging-and-Troubleshooting)
- **Hardware Issues:** [Hardware-Troubleshooting](Hardware-Troubleshooting.md)
- **Serial Port Issues:** [Serial-Port-Configuration](Serial-Port-Configuration.md)
- **Registration Issues:** [Troubleshooting Registration](Troubleshooting:-(Re‐)registering-with-Foundries.io.md)
- **Performance Issues:** [Boot-Profiling-Guide](Development-Workflows-Boot-Profiling-Guide)

### Contact Support
- **Email:** info@dynamicdevices.co.uk
- **GitHub Issues:** [Technical problems with reproducible steps](https://github.com/DynamicDevices/meta-dynamicdevices/issues)
- **Documentation:** This wiki for self-service solutions

---

## 📋 **Engineer's Workflow Checklist**

### New Project Setup (First Time)
- [ ] Complete [Quick-Start](Quick-Start/) guides (30 minutes)
- [ ] Read hardware reference for your board (10 minutes)  
- [ ] Set up [development environment](Quick-Start-03-Development-Environment-Setup) (15 minutes)
- [ ] Test [build and flash](Development-Workflows-Building-and-Flashing) workflow (30 minutes)

### Daily Development Cycle
- [ ] Make code changes
- [ ] [Build and flash](Development-Workflows-Building-and-Flashing) (5-15 minutes)
- [ ] [Test and validate](Testing-and-Validation) (5-10 minutes)
- [ ] [Debug issues](Development-Workflows-Debugging-and-Troubleshooting) if needed

### Feature Integration
- [ ] Check [Feature-Guides](Feature-Guides/) for your specific needs
- [ ] Follow integration guide step-by-step
- [ ] Validate with [testing procedures](Testing-and-Validation)

---

## 🎯 **Quick Navigation by Task**

| I want to... | Go to... |
|---------------|----------|
| **Get my board working** | [Quick-Start](Quick-Start/) |
| **Build and program** | [Building-and-Flashing](Development-Workflows-Building-and-Flashing) |
| **Find a GPIO pin** | [Hardware-Reference](Hardware-Reference/) |
| **Add audio support** | [Audio-Development](Feature-Guides-Audio-Development) |
| **Fix boot problems** | [Debugging-and-Troubleshooting](Development-Workflows-Debugging-and-Troubleshooting) |
| **Set up WiFi** | [Wireless-Configuration](Feature-Guides-Wireless-Configuration) |
| **Optimize performance** | [Boot-Profiling-Guide](Development-Workflows-Boot-Profiling-Guide) |
| **Deploy to production** | [Advanced-Topics](Advanced-Topics/) |

---

**💡 Pro Tip:** Bookmark the [Hardware-Reference](Hardware-Reference/) and [Development-Workflows](Development-Workflows/) sections - you'll use them daily!