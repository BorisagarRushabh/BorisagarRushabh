<!-- ═══════════════════════════════ HEADER ═══════════════════════════════ -->

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:0f2027,100:00ffcc&height=230&section=header&text=RUSHABH%20BORISAGAR&fontSize=44&fontColor=00FFCC&animation=fadeIn&desc=Offensive%20Security%20%E2%80%A2%20Web%20%E2%80%A2%20Android%20%E2%80%A2%20iOS&descAlignY=63&descSize=17" alt="Rushabh Borisagar — Offensive Security" />
</p>

<p align="center">
  <a href="https://github.com/BorisagarRushabh">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=19&duration=2400&pause=900&color=00FFCC&center=true&vCenter=true&width=680&lines=%24+whoami;offensive+security+researcher;web+%C2%B7+android+%C2%B7+ios+%E2%80%94+manual+first%2C+tools+second;I+build+the+tools+I+wish+existed.;%24+exit+0" alt="typing banner" />
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/rushabh-borisagar-9b734426a/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://github.com/BorisagarRushabh?tab=repositories"><img src="https://img.shields.io/badge/Repos-Explore-181717?style=for-the-badge&logo=github&logoColor=00FFCC" alt="Repositories"></a>
  <img src="https://komarev.com/ghpvc/?username=BorisagarRushabh&label=PROFILE%20VIEWS&color=00ffcc&style=for-the-badge&labelColor=0d1117" alt="Profile views">
</p>

---

### `[0x00]` $ cat ~/profile

```yaml
name:      Rushabh Borisagar
role:      Offensive Security Researcher — aspiring Red Teamer
attack:    Web applications · Android · iOS
approach:  Read the protocol, understand the system, then break it
ships:     Open-source security tooling (see 0x02)
rules:     Authorized scope only · responsible disclosure
```

---

### `[0x01]` $ ./methodology --visual

```mermaid
%%{init: {'theme':'dark','themeVariables':{'primaryColor':'#0d1117','primaryTextColor':'#00ffcc','primaryBorderColor':'#00ffcc','lineColor':'#00ffcc','secondaryColor':'#0f2027','tertiaryColor':'#161b22','fontFamily':'Fira Code'}}}%%
flowchart LR
    A[🔍 Recon] --> B[🧭 Map the attack surface]
    B --> C[🧪 Hypothesis & manual testing]
    C --> D[💥 Exploit & prove impact]
    D --> E[📝 Report & help fix]
    E -.->|responsible disclosure| A
```

---

### `[0x02]` $ ls ~/tools --featured

<table>
<tr>
<td>

#### 📱 [iCast](https://github.com/BorisagarRushabh/iCast) — mirror & control iPhone / iPad from any desktop

<a href="https://github.com/BorisagarRushabh/iCast/releases/latest"><img src="https://img.shields.io/github/v/release/BorisagarRushabh/iCast?style=flat-square&color=00ffcc&labelColor=0d1117&label=release" alt="release"></a>
<img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" alt="Go">
<img src="https://img.shields.io/badge/Objective--C-0d1117?style=flat-square&logo=apple&logoColor=white" alt="Objective-C">
<img src="https://img.shields.io/badge/Windows%20%C2%B7%20macOS%20%C2%B7%20Linux-0d1117?style=flat-square" alt="platforms">

Live screen and full mouse/keyboard control of an iOS device over USB — built for mobile app
security testing without carrying the phone around.

- **Jailbroken devices:** a self-deleting on-device server captures the display, hardware-encodes
  H.264 and injects real touch events — 60 fps, nothing installed, no respring
- **Stock devices:** auto-detects the iOS version and switches to the right backend
- **Built with an attacker's eye:** SSH host-key pinning, per-session tokens, private upload
  folders, checksum-verified installers — the project was red-teamed before release
- One-line install on Windows, macOS and Linux

```sh
curl -fsSL https://raw.githubusercontent.com/BorisagarRushabh/iCast/main/install.sh | bash
```

</td>
</tr>
</table>

| Project | What it does | Stack |
|---|---|---|
| 🛡️ [**BreachAlert**](https://github.com/BorisagarRushabh/BreachAlert) | Data-breach monitoring and alerting | JavaScript |
| 🔎 [**VulnScan Lite**](https://github.com/BorisagarRushabh/VulnScan_Lite) | Passive web scanner: headers, cookies, TLS, CMS fingerprinting | React · Flask |
| 🧱 [**WAF**](https://github.com/BorisagarRushabh/WAF) | Rule-based web application firewall blocking SQLi, XSS and command injection | Python · Flask |

<details>
<summary><b>🧪 In the lab (not public yet)</b></summary>
<br>

- **Android pentesting range** — SSL-pinning bypass with Frida, rooted-emulator traffic
  interception (Burp + Magisk), APK reverse-engineering workflows
- **Jarvis, offensive edition** — voice-driven assistant growing into a recon co-pilot
  (Nmap module in progress)

</details>

---

### `[0x03]` $ cat arsenal.txt

<table>
<tr>
<td width="33%" valign="top">

**🌐 Web**
- SQLi — manual & logic-based
- XSS — reflected · stored · DOM
- Command injection
- Auth & session flaws
- Business-logic abuse

</td>
<td width="33%" valign="top">

**📱 Android**
- SSL pinning bypass
- Dynamic instrumentation
- Traffic interception
- Static analysis & RE (JADX)

</td>
<td width="33%" valign="top">

**🍎 iOS**
- Jailbroken device testing
- usbmux / lockdown protocols
- Private-API screen capture & HID
- On-device tooling (Theos)

</td>
</tr>
</table>

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,go,js,bash,linux,kali,flask,react,git&theme=dark" alt="skills" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Burp%20Suite-FF6633?style=flat-square&logo=burpsuite&logoColor=white" alt="Burp Suite">
  <img src="https://img.shields.io/badge/Frida-EF6456?style=flat-square" alt="Frida">
  <img src="https://img.shields.io/badge/Objection-0d1117?style=flat-square" alt="Objection">
  <img src="https://img.shields.io/badge/JADX-0d1117?style=flat-square" alt="JADX">
  <img src="https://img.shields.io/badge/Nmap-0E83CD?style=flat-square" alt="Nmap">
  <img src="https://img.shields.io/badge/Wireshark-1679A7?style=flat-square&logo=wireshark&logoColor=white" alt="Wireshark">
  <img src="https://img.shields.io/badge/Metasploit-2596CD?style=flat-square&logo=metasploit&logoColor=white" alt="Metasploit">
</p>

---

### `[0x04]` $ tail -f bug_bounty.log

<p>
  <img src="https://img.shields.io/badge/HackerOne-hunting-FF0000?style=flat-square&logo=hackerone&logoColor=white" alt="HackerOne">
  <img src="https://img.shields.io/badge/Bugcrowd-hunting-F26822?style=flat-square&logo=bugcrowd&logoColor=white" alt="Bugcrowd">
  <img src="https://img.shields.io/badge/Intigriti-hunting-020079?style=flat-square" alt="Intigriti">
</p>

Hunting real targets for the logic flaws and chained bugs that scanners miss.

---

### `[0x05]` $ cat roadmap.todo

- [x] Ship an open-source offensive tool end to end — **[iCast](https://github.com/BorisagarRushabh/iCast)**
- [ ] Publish write-ups for disclosed findings
- [ ] Release the Android pentesting lab
- [ ] High-impact bug bounty reports
- [ ] Red Team / Offensive Security Engineering

---

### `[0x06]` $ ./stats --live

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=BorisagarRushabh&show_icons=true&hide_border=true&bg_color=0d1117&title_color=00ffcc&icon_color=00ffcc&text_color=c9d1d9&hide=contribs" alt="GitHub stats" />
  <img height="165" src="https://streak-stats.demolab.com/?user=BorisagarRushabh&hide_border=true&background=0d1117&ring=00ffcc&fire=00ffcc&currStreakLabel=00ffcc&sideLabels=c9d1d9&currStreakNum=ffffff&sideNums=ffffff&dates=8b949e" alt="Contribution streak" />
</p>

---

<p align="center">
  <sub>⚠️ All testing is performed within authorized scope — bug bounty programs, personal labs and CTFs.</sub>
</p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:00ffcc,100:0d1117&height=100&section=footer" alt="" />
</p>
