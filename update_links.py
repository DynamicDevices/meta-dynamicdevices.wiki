#!/usr/bin/env python3
import re

# Read the file
with open('Home.md', 'r') as f:
    content = f.read()

# Define replacements for flattened structure
replacements = {
    # Quick Start
    'Quick-Start/01-Board-Setup-Checklist.md': 'Quick-Start-01-Board-Setup-Checklist',
    'Quick-Start/02-First-Boot-Validation.md': 'Quick-Start-02-First-Boot-Validation', 
    'Quick-Start/03-Development-Environment-Setup.md': 'Quick-Start-03-Development-Environment-Setup',
    
    # Development Workflows
    'Development-Workflows/Building-and-Flashing.md': 'Development-Workflows-Building-and-Flashing',
    'Development-Workflows/Board-Programming-with-Foundries-Builds.md': 'Development-Workflows-Board-Programming-with-Foundries-Builds',
    'Development-Workflows/Testing-and-Validation.md': 'Testing-and-Validation',
    'Development-Workflows/Debugging-and-Troubleshooting.md': 'Development-Workflows-Debugging-and-Troubleshooting',
    'Development-Workflows/Boot-Profiling-Guide.md': 'Development-Workflows-Boot-Profiling-Guide',
    'Development-Workflows/Power-Analysis-Tools-Guide.md': 'Development-Workflows-Power-Analysis-Tools-Guide',
    'Development-Workflows/Power-Analysis-Quick-Reference.md': 'Development-Workflows-Power-Analysis-Quick-Reference',
    
    # Hardware Reference
    'Hardware-Reference/Edge-AI-Pinout-and-Interfaces.md': 'Hardware-Reference-Edge-AI-Pinout-and-Interfaces',
    'Hardware-Reference/Edge-AI-Board.md': 'Hardware-Reference-Edge-AI-Board',
    'Hardware-Reference/Edge-EInk-Board.md': 'Hardware-Reference-Edge-EInk-Board',
    'Hardware-Reference/Edge-EInk-Pinout-and-Interfaces.md': 'Hardware-Reference-Edge-EInk-Pinout-and-Interfaces',
    
    # Feature Guides
    'Feature-Guides/Audio-Development.md': 'Feature-Guides-Audio-Development',
    'Feature-Guides/Security-and-Encryption.md': 'Feature-Guides-Security-and-Encryption',
    'Feature-Guides/Wireless-Configuration.md': 'Feature-Guides-Wireless-Configuration',
    
    # Advanced Topics
    'Advanced-Topics/CI-CD-Setup-Guide.md': 'Advanced-Topics-CI-CD-Setup-Guide',
    'Advanced-Topics/CM33-Firmware-Guide.md': 'Advanced-Topics-CM33-Firmware-Guide',
}

# Apply replacements
for old_path, new_path in replacements.items():
    content = content.replace(old_path, new_path)

# Write back
with open('Home.md', 'w') as f:
    f.write(content)

print("Updated Home.md with flattened links")
