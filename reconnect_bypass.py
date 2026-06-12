import ctypes
import winreg
import os
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QGroupBox, QPushButton, QLabel
)
from PyQt5.QtCore import Qt

SW_HIDE = 0
ERROR_SUCCESS = 0

STATUS_ACTIVE = "Status: Active"
STATUS_DISABLED = "Status: Disabled"
STATUS_UNKNOWN = "Status: Unknown"

INFO_TEXT = (
    " Getting kicked by team? Wanna Grief teammate?\n\n"
    " Go ahead! Enable it!\n\n\n\n"
    " You should be able to reconnect for about ~2minutes,\n\n"
    " as many times as you like!"
)

POWERSHELL_BLOCK_FILENAME = "FILE_ENABLE.dat"
POWERSHELL_UNLOCK_FILENAME = "FILE_DISABLE.dat"
POWERSHELL_EXIT_FILENAME = "FILE_EXIT.dat"
POWERSHELL_RULENAME = "7XnIUxGt4Tw13Lzm"
POWERSHELL_WINDOWTITLE = "z0tPP1Gfyo49xlZK"

BACKUP_STEAM_PATH = "C:\\Program Files (x86)\\Steam\\steam.exe"
STEAM_EXE_REG_NAME = "SteamExe"

full_steam_path = ""
temp_bridge_path = ""
bypass_status_enabled = -1


def get_steam_path():
    global full_steam_path
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Valve\Steam",
            0,
            winreg.KEY_QUERY_VALUE
        )
        try:
            value, _ = winreg.QueryValueEx(key, STEAM_EXE_REG_NAME)
            full_steam_path = value.replace("/", "\\")
        finally:
            winreg.CloseKey(key)
    except WindowsError:
        full_steam_path = BACKUP_STEAM_PATH


def get_bridge_path():
    global temp_bridge_path
    temp_bridge_path = full_steam_path
    for suffix in ["\\steam.exe", "\\Steam.exe"]:
        if temp_bridge_path.lower().endswith(suffix.lower()):
            temp_bridge_path = temp_bridge_path[:-len(suffix)]
            break


def init_powershell_script():
    shell32 = ctypes.windll.shell32
    shell32.ShellExecuteW.argtypes = [
        ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_wchar_p,
        ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_int
    ]
    shell32.ShellExecuteW.restype = ctypes.c_void_p

    powershell_script = (
        f'Get-Process -Name "powershell" -ErrorAction SilentlyContinue '
        f'| Where-Object {{ $_.MainWindowTitle -eq \'{POWERSHELL_WINDOWTITLE}\' }} '
        f'| Stop-Process -Force; '
        f'Start-Sleep -Milliseconds 500;'
        f'$host.UI.RawUI.WindowTitle = \'{POWERSHELL_WINDOWTITLE}\'; '
        f'while ([bool](Get-Process -Name "cs2" -ErrorAction SilentlyContinue)) {{ '
        f'if (Test-Path -Path \'{temp_bridge_path}\\{POWERSHELL_BLOCK_FILENAME}\') {{ '
        f'Start-Sleep -Milliseconds 500; '
        f'Remove-Item -Path \'{temp_bridge_path}\\{POWERSHELL_BLOCK_FILENAME}\' -Force; '
        f'Remove-NetFirewallRule -DisplayName \'{POWERSHELL_RULENAME}\'; '
        f'New-NetFirewallRule -DisplayName \'{POWERSHELL_RULENAME}\' '
        f'-Direction Outbound -Action Block -Program \'{full_steam_path}\'; }} '
        f'if (Test-Path -Path \'{temp_bridge_path}\\{POWERSHELL_UNLOCK_FILENAME}\') {{ '
        f'Start-Sleep -Milliseconds 500; '
        f'Remove-Item -Path \'{temp_bridge_path}\\{POWERSHELL_UNLOCK_FILENAME}\' -Force; '
        f'Remove-NetFirewallRule -DisplayName \'{POWERSHELL_RULENAME}\'; }} '
        f'if (Test-Path -Path \'{temp_bridge_path}\\{POWERSHELL_EXIT_FILENAME}\') {{ '
        f'Start-Sleep -Milliseconds 500; '
        f'Remove-Item -Path \'{temp_bridge_path}\\{POWERSHELL_EXIT_FILENAME}\' -Force; '
        f'Remove-NetFirewallRule -DisplayName \'{POWERSHELL_RULENAME}\'; break; }} '
        f'Start-Sleep -Milliseconds 500; }} '
        f'Remove-NetFirewallRule -DisplayName \'{POWERSHELL_RULENAME}\';'
    )

    powershell_script = powershell_script.replace(
        "c:\\program files (x86)", "C:\\PROGRA~2"
    )
    powershell_script = powershell_script.replace(
        "C:\\Program Files (x86)", "C:\\PROGRA~2"
    )

    command = (
        f'-ExecutionPolicy Bypass -WindowStyle Hidden '
        f'-Command "{powershell_script}"'
    )

    try:
        result = shell32.ShellExecuteW(
            None, "runas", "powershell.exe", command, None, SW_HIDE
        )
        if ctypes.c_void_p(result).value > 32:
            print("[+] Launched successfully")
            return True
        else:
            print("[-] Please relaunch with admin rights")
            return False
    except Exception as e:
        print(f"[-] Something went wrong: {e}")
        return False


def create_action_file(filename):
    try:
        filepath = os.path.join(temp_bridge_path, filename)
        with open(filepath, 'w'):
            pass
        return True
    except Exception as e:
        print(f"[-] Failed to create action file: {e}")
        return False


def block_steam_out_connection(status_label):
    global bypass_status_enabled
    if create_action_file(POWERSHELL_BLOCK_FILENAME):
        status_label.setText(STATUS_ACTIVE)
        status_label.setStyleSheet("color: #3fb950; font-weight: 700; background: transparent;")
        bypass_status_enabled = True


def unlock_steam_out_connection(status_label):
    global bypass_status_enabled
    if create_action_file(POWERSHELL_UNLOCK_FILENAME):
        status_label.setText(STATUS_DISABLED)
        status_label.setStyleSheet("color: #e94560; font-weight: 700; background: transparent;")
        bypass_status_enabled = False


class ReconnectBypassWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.status_label = QLabel(STATUS_UNKNOWN)
        self.status_label.setStyleSheet("color: #8b949e; font-weight: 700; background: transparent;")
        self.status_label.setAlignment(Qt.AlignCenter)
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Reconnect Bypass")
        self.setFixedSize(520, 280)

        self.setStyleSheet("""
            QMainWindow {
                background-color: #0d1117;
            }
            QGroupBox {
                background-color: #161b22;
                border: 1px solid #30363d;
                border-radius: 8px;
                margin-top: 16px;
                padding: 16px 12px 12px 12px;
                font-weight: 600;
                font-size: 13px;
                color: #c9d1d9;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 8px;
                color: #58a6ff;
            }
            QPushButton {
                background-color: #21262d;
                border: 1px solid #30363d;
                border-radius: 6px;
                padding: 9px 20px;
                color: #c9d1d9;
                font-weight: 600;
                font-size: 13px;
                min-height: 26px;
            }
            QPushButton:hover {
                background-color: #30363d;
                border-color: #58a6ff;
            }
            QPushButton:pressed {
                background-color: #0d1117;
            }
            QLabel {
                color: #c9d1d9;
                background: transparent;
            }
        """)

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(12)

        left_layout = QVBoxLayout()
        left_layout.setSpacing(10)

        controller_group = QGroupBox("Controller")
        controller_layout = QVBoxLayout()
        controller_layout.setSpacing(8)

        btn_enable = QPushButton("Enable")
        btn_disable = QPushButton("Disable")

        controller_layout.addWidget(btn_enable)
        controller_layout.addWidget(btn_disable)
        controller_group.setLayout(controller_layout)
        left_layout.addWidget(controller_group)

        status_group = QGroupBox("Status Information")
        status_layout = QVBoxLayout()
        status_layout.addWidget(self.status_label)
        status_group.setLayout(status_layout)
        left_layout.addWidget(status_group)

        main_layout.addLayout(left_layout)

        info_group = QGroupBox("When should I turn it on?")
        info_layout = QVBoxLayout()
        info_label = QLabel(INFO_TEXT)
        info_label.setStyleSheet("color: #8b949e; font-weight: 400; font-size: 12px; background: transparent;")
        info_label.setWordWrap(True)
        info_layout.addWidget(info_label)
        info_group.setLayout(info_layout)
        main_layout.addWidget(info_group)

        btn_enable.clicked.connect(
            lambda: block_steam_out_connection(self.status_label)
        )
        btn_disable.clicked.connect(
            lambda: unlock_steam_out_connection(self.status_label)
        )

    def closeEvent(self, event):
        if temp_bridge_path:
            create_action_file(POWERSHELL_EXIT_FILENAME)
        event.accept()


def main():
    get_steam_path()
    get_bridge_path()
    init_powershell_script()

    app = QApplication(sys.argv)
    window = ReconnectBypassWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
