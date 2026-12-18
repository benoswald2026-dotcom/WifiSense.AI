# Surface server setup: Windows + Ubuntu (WSL)

Dec 16, 2026 · @ben

The Surface Laptop 7 has a Snapdragon (ARM) chip, so Ubuntu runs inside Windows through WSL instead of being installed on the drive. Windows stays as is; Ollama runs on Windows; your project code runs in Ubuntu. No USB, partitioning or Secure Boot changes.

## Part 1: Keep the Surface on and findable

- [x] **Back to normal boot.** If you changed it, set UEFI Security, Secure Boot to **Microsoft only**, unplug the USB and restart into Windows.
- [x] **Never sleep when plugged in.** Settings, System, Power & battery, Screen and sleep: set *When plugged in, put my device to sleep after* to **Never**.
- [x] **Lid closed does nothing.** Control Panel, Power Options, *Choose what closing the lid does*: Plugged in = **Do nothing**. Save.
- [x] **Home Wi-Fi is Private.** Settings, Network & internet, Wi-Fi, your network: Network profile type = **Private**.
- [ ] **Fixed address.** Do later, before programming the ESP32 with the Surface’s address. Reserve an IP for the Surface in your router, so its address never changes. Steps below.

### Fixed address, step by step (do later)

Your router hands out addresses automatically and can give the Surface a different one after a restart. A reservation tells the router to always give the Surface the same one, so the ThinkPad and ESP32 always know where to find it.

1. **Stop Windows from changing its hardware ID.** Settings, Network & internet, Wi-Fi, your network’s properties: set **Random hardware addresses** to **Off**. Then turn Wi-Fi off and on. (The router recognizes the Surface by this ID, its MAC address.)
2. **Note the Surface’s details.** PowerShell: `ipconfig /all`. Under Wireless LAN adapter Wi-Fi, write down the **IPv4 Address** (e.g. 192.168.1.23), the **Physical Address** (MAC, e.g. A4-C3-F0-12-34-56) and the **Default Gateway** (the router, e.g. 192.168.1.1).
3. **Open the router’s settings.** Either your internet provider’s app (Xfinity, Verizon, Eero, Google Home, Nest Wifi, etc.) or a browser at the Default Gateway address. The login is usually on a sticker on the router.
4. **Find the reservation setting.** Names vary: DHCP Reservation, Address Reservation, Reserved IP or Static IP. Often it’s under LAN, DHCP, or in the Connected Devices list by tapping the Surface.
5. **Reserve it.** Pick the Surface (match the MAC from step 2) and keep its current IPv4 address. Save.
6. **Check.** Restart the Surface, run `ipconfig` again, and confirm the IPv4 Address is the same. Use this address everywhere the plan says 192.168.1.50.

No router access (someone else’s network, campus Wi-Fi)? Skip this and check `ipconfig` whenever the connection stops working; the address may simply have changed.

## Part 2: Ollama on Windows

Ollama has a native Windows on ARM version, so the model runs at full speed outside Ubuntu.

- [x] Download and install **Ollama for Windows** from ollama.com.
- [x] Open **PowerShell** and download the model, then test it (type `/bye` to quit):

```
ollama pull qwen2.5:7b
ollama run qwen2.5:7b
```

- [x] **Let other devices reach it.** Start menu, search *environment variables*, open *Edit environment variables for your account*. Under User variables click New: name `OLLAMA_HOST`, value `0.0.0.0`. Then quit Ollama from the system tray (bottom-right icons) and open it again.
- [x] **Open the firewall** for your home network. PowerShell **as administrator**:

```
New-NetFirewallRule -DisplayName "Ollama" -Direction Inbound -LocalPort 11434 -Protocol TCP -Action Allow -Profile Private
```

If 7B feels slow, use `qwen2.5:3b` instead.

## Part 3: Ubuntu in WSL

- [x] **Install Ubuntu.** PowerShell as administrator, then restart when it finishes:

```
wsl --install -d Ubuntu-24.04
```

- [x] Open **Ubuntu** from the Start menu. Create a username (`ben`) and a password you write down.
- [x] Update it:

```
sudo apt update && sudo apt upgrade -y
```

- [ ] **Share Windows’ network address (mirrored mode).** In Notepad, save a file named `.wslconfig` in `C:\Users\<your Windows user>\` containing the two lines below (Save as type: All files). Then run `wsl --shutdown` in PowerShell and reopen Ubuntu.

```
[wsl2]
networkingMode=mirrored
```

- [ ] **Let the ThinkPad reach your FastAPI app** on port 8000. PowerShell as administrator:

```
New-NetFirewallHyperVRule -Name "WSL-8000" -DisplayName "WSL FastAPI 8000" -Direction Inbound -VMCreatorId '{40E0AC32-46A5-438A-A0B2-2B479E8F2E90}' -Protocol TCP -LocalPorts 8000
```

- [ ] **Check Ubuntu can see Ollama.** In Ubuntu, this should list your model:

```
curl http://localhost:11434/api/tags
```

- [ ] **Set up the project folder and Python:**

```
sudo apt install -y python3-pip python3-venv
mkdir ~/wifisense && cd ~/wifisense
python3 -m venv .venv && source .venv/bin/activate
pip install ollama fastapi uvicorn
```

## Part 4: Test from the ThinkPad

- [ ] On the Surface, find its address: PowerShell, `ipconfig`, the **IPv4 Address** under Wireless LAN (for example 192.168.1.50).
- [ ] On the ThinkPad, in PowerShell (use the Surface’s address). A list of models back means it works:

```
curl.exe http://192.168.1.50:11434/api/tags
```

- [ ] Optional, to control Ubuntu from the ThinkPad: in Ubuntu run `sudo apt install -y openssh-server`, add the same Hyper-V firewall rule with port 22, then from the ThinkPad `ssh ben@192.168.1.50`.

## Notes

- **Keeping it running:** WSL stops when no Ubuntu window or program is running. While the server is in use, leave the Ubuntu window open (minimized is fine) with your FastAPI app running.
- **STIG:** the DISA-STIG profile is meant for a standalone Ubuntu Server, not WSL. If you want it later, run Ubuntu Server 24.04 (ARM64) in a Hyper-V virtual machine on the Surface.
- **What changed from the first plan:** no USB, no wiping, no dual boot. The Snapdragon chip can’t start the regular Ubuntu installer, and installing Ubuntu directly on this Surface is still experimental.
