# crow-windows

Automated collection of BitLocker encryption status and security event logs from a Windows host for compliance/audit/asset discovery purposes.

## Features

* Collects BitLocker status for all local volumes (drive letter, encryption state, method).
* Collects Security Event Logs for login events (success/failure, event messages).
* Outputs results as structured JSON in the `output/` directory.
* Designed to be run as Administrator (needed for full data access).

## Quick Start

###  Requirements

* Windows 11
* Python 3.8+
* Administrator privileges (for security logs and BitLocker)


###  Usage

1. Open Command Prompt or PowerShell as **Administrator**.

2. Change directory to your Windows Crow folder:

   ```powershell
   cd path\to\windows
   ```

3. Run the script:

   ```powershell
   python main.py
   ```

###  Output

Results are written as JSON files to the `output/` directory:

* `output/bitlocker.json`
* `output/eventlog.json`

## Output Examples

**bitlocker.json**

```json
[
  {
    "hostname": "XXXX6022",
    "volume": "C:",
    "status": "Fully Decrypted",
    "encrypted": false,
    "encryption_method": "None"
  }
]
```

**eventlog.json**

```json
[
  {
    "hostname": "XXXX6022",
    "timestamp": "/Date(1754575813284)/",
    "event_id": 4624,
    "event_type": "login",
    "message": "An account was successfully logged on.\r\n\r\nSubject:\r\n\tSecurity ID:\t\tS-1-5-18\r\n\tAccount Name:\t\tJIACHENGQI6022$\r\n\tAccount Domain:\t\tWORKGROUP\r\n\tLogon ID:\t\t0x3E7\r\n\r\nLogon Information:\r\n\tLogon Type:\t\t5\r\n\tRestricted Admin Mode:\t-\r\n\tRemote Credential Guard:\t-\r\n\tVirtual Account:\t\tNo\r\n\tElevated Token:\t\tYes\r\n\r\nImpersonation Level:\t\tImpersonation\r\n\r\nNew Logon:\r\n\tSecurity ID:\t\tS-1-5-18\r\n\tAccount Name:\t\tSYSTEM\r\n\tAccount Domain:\t\tNT AUTHORITY\r\n\tLogon ID:\t\t0x3E7\r\n\tLinked Logon ID:\t\t0x0\r\n\tNetwork Account Name:\t-\r\n\tNetwork Account Domain:\t-\r\n\tLogon GUID:\t\t{00000000-0000-0000-0000-000000000000}\r\n\r\nProcess Information:\r\n\tProcess ID:\t\t0x374\r\n\tProcess Name:\t\tC:\\Windows\\System32\\services.exe\r\n\r\nNetwork Information:\r\n\tWorkstation Name:\t-\r\n\tSource Network Address:\t-\r\n\tSource Port:\t\t-\r\n\r\nDetailed Authentication Information:\r\n\tLogon Process:\t\tAdvapi  \r\n\tAuthentication Package:\tNegotiate\r\n\tTransited Services:\t-\r\n\tPackage Name (NTLM only):\t-\r\n\tKey Length:\t\t0\r\n\r\nThis event is generated when a logon session is created. It is generated on the computer that was accessed.\r\n\r\nThe subject fields indicate the account on the local system which requested the logon. This is most commonly a service such as the Server service, or a local process such as Winlogon.exe or Services.exe.\r\n\r\nThe logon type field indicates the kind of logon that occurred. The most common types are 2 (interactive) and 3 (network).\r\n\r\nThe New Logon fields indicate the account for whom the new logon was created, i.e. the account that was logged on.\r\n\r\nThe network fields indicate where a remote logon request originated. Workstation name is not always available and may be left blank in some cases.\r\n\r\nThe impersonation level field indicates the extent to which a process in the logon session can impersonate.\r\n\r\nThe authentication information fields provide detailed information about this specific logon request.\r\n\t- Logon GUID is a unique identifier that can be used to correlate this event with a KDC event.\r\n\t- Transited services indicate which intermediate services have participated in this logon request.\r\n\t- Package name indicates which sub-protocol was used among the NTLM protocols.\r\n\t- Key length indicates the length of the generated session key. This will be 0 if no session key was requested."
  },
  ...
]
```

