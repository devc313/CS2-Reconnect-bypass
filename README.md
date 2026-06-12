# Reconnect Bypass

> **CS2 reconnect bypass tool** — Blocks Steam outbound connection via Windows Firewall while CS2 is running so you can reconnect after being kicked without penalty.

---

## 🇬🇧 English

### What is this?

A tool that works with CS2. When you get **kicked** from a competitive match, the game normally prevents you from reconnecting. This tool **blocks Steam's internet access** via a Windows Firewall rule, tricking the game into letting you reconnect.

### How it works

1. Reads your Steam installation path from the Windows Registry
2. Launches a hidden PowerShell script (as Administrator) that:
   - Monitors the `cs2.exe` process
   - Creates/removes a **Windows Firewall rule** that blocks Steam's outbound traffic
   - Communicates via **action files** (`FILE_ENABLE.dat`, `FILE_DISABLE.dat`, `FILE_EXIT.dat`)
3. A GUI lets you **Enable** (block Steam) or **Disable** (unblock Steam)
4. Closing the window automatically stops the background script

### Requirements

- Windows 10 / 11
- **Option A (pre-built exe):** Nothing — just download and run
- **Option B (from source):** Python 3.8+, PyQt5

### Installation

#### Option A — Pre-built executable (no Python needed)

```
Just run: dist\ReconnectBypass.exe
```

Or double-click `start.bat`.

#### Option B — From source

```batch
# 1. Install dependencies
install.bat

# 2. Run
start.bat
```

#### Option C — Build your own executable

```batch
# Run the build script (requires Python + PyInstaller)
build.bat
```

This creates `dist\ReconnectBypass.exe`.

Manually:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name "ReconnectBypass" reconnect_bypass.py
```

### Usage

1. Run `start.bat` (UAC prompt will appear — click **Yes**)
2. Click **Enable** before or after getting kicked
3. Reconnect to the match (~2 minute window)
4. Click **Disable** to restore Steam connection

### Notes

- This tool needs **Administrator privileges** because it modifies Windows Firewall rules
- The PowerShell process runs in the background with a randomized window title
- All firewall rules are cleaned up when the tool closes

---

## 🇹🇷 Türkçe

### Bu nedir?

CS2 ile çalışan bir araç. **Rekabetçi maçtan atıldığınızda** (`kicked`), oyun normalde tekrar bağlanmanızı engeller. Bu araç, bir **Windows Firewall kuralı** ile Steam'in internet erişimini keserek oyunu tekrar bağlanmanıza izin vermeye zorlar.

### Nasıl çalışır?

1. Steam kurulum yolunuzu Windows Registry'den okur
2. Gizli bir PowerShell scripti başlatır (Yönetici olarak):
   - `cs2.exe` sürecini izler
   - Steam'in giden trafiğini engelleyen bir **Windows Firewall kuralı** oluşturur/kaldırır
   - **Action file**'lar ile iletişim kurar (`FILE_ENABLE.dat`, `FILE_DISABLE.dat`, `FILE_EXIT.dat`)
3. Arayüzden **Enable** (Steam'i bloke et) veya **Disable** (bloğu kaldır) yapabilirsiniz
4. Pencere kapanınca arka plan scripti otomatik temizlenir

### Gereksinimler

- Windows 10 / 11
- **A Seçeneği (hazır exe):** Hiçbir şey gerekmez — indir ve çalıştır
- **B Seçeneği (kaynak kod):** Python 3.8+, PyQt5

### Kurulum

#### A Seçeneği — Hazır çalıştırılabilir dosya (Python gerekmez)

```
Direkt çalıştır: dist\ReconnectBypass.exe
```

Ya da `start.bat`'a çift tıklayın.

#### B Seçeneği — Kaynak koddan

```batch
# 1. Bağımlılıkları kur
install.bat

# 2. Çalıştır
start.bat
```

#### C Seçeneği — Kendi exe'ni derle

```batch
# Derleme scriptini çalıştır (Python + PyInstaller gerekir)
build.bat
```

Bu komut `dist\ReconnectBypass.exe` dosyasını oluşturur.

Manuel:

```bash
pip install pyinstaller
pyinstaller --onefile --noconsole --name "ReconnectBypass" reconnect_bypass.py
```

### Kullanım

1. `start.bat` dosyasını çalıştırın (UAC onayı çıkacak — **Evet** deyin)
2. Maçtan atılmadan önce veya sonra **Enable** tuşuna basın
3. Maça tekrar bağlanın (~2 dakika süreniz var)
4. **Disable** tuşuna basarak Steam bağlantısını geri getirin

### Notlar

- Windows Firewall kurallarını değiştirdiği için **Yönetici yetkisi** gerektirir
- PowerShell süreci rastgele bir pencere başlığıyla arka planda çalışır
- Tüm firewall kuralları araç kapanırken temizlenir

---

## Files / Dosyalar

| File | Description |
|---|---|
| `reconnect_bypass.py` | Main application / Ana uygulama |
| `install.bat` | Installs PyQt5 dependency / Bağımlılıkları kurar |
| `start.bat` | Launches the application / Uygulamayı başlatır |
| `build.bat` | Builds standalone exe / Exe derler |
| `dist\ReconnectBypass.exe` | Pre-built executable / Hazır çalıştırılabilir |
| `README.md` | This file / Bu dosya |

## Disclaimer

> This tool is for **educational purposes only**. Using it may violate the game's Terms of Service. Use at your own risk. The author is not responsible for any bans or penalties.
>
> Bu araç **yalnızca eğitim amaçlıdır**. Kullanımı oyunun Kullanım Koşulları'nı ihlal edebilir. Kendi sorumluluğunuzda kullanın. Yazar herhangi bir yasaklama veya cezadan sorumlu değildir.
