# Windows

## Tasks and services

For a scheduled task, match both task path and name. Compare the registered
`Actions` and `Principal` from `Get-ScheduledTask` with the failed run in
Task Scheduler history. A successful trigger does not prove the action wrote
its output. Inspect arguments locally; they may contain credentials.

If a backup works in Explorer but fails overnight, separate two questions:

1. **Does the drive exist in that logon?** [Drive mappings belong to a logon session](https://learn.microsoft.com/en-us/windows/win32/services/services-and-redirected-drives),
   even for the same username. Identify the UNC destination behind the letter.
2. **Can the task authenticate there?** Check the [principal's logon type](https://learn.microsoft.com/en-us/windows/win32/taskschd/principal-logontype).
   S4U has no network or encrypted-file access. A UNC path alone cannot fix
   that. An interactive-token task instead needs the user logged on. Verify
   the expected artifact under the intended logon conditions.

For a service, match `Win32_Service` properties `StartName` and `PathName`
with the failing process. A running service in [session 0](https://learn.microsoft.com/en-us/windows/win32/services/interactive-services)
does not prove its tray app started in the user's desktop.

## Apps and sessions

For a missing Store app, check [Get-AppxPackage](https://learn.microsoft.com/en-us/powershell/module/appx/get-appxpackage)
in the affected profile. A match under another administrator's profile is
not evidence of registration for this user. For missing audio or displays,
compare the local console with Remote Desktop and its device redirection
before changing host drivers.

## Proxy and WSL

If a browser succeeds but a service fails, identify the service's HTTP stack.
For WinHTTP, compare `netsh winhttp show proxy` with the application's own
[automatic proxy discovery](https://learn.microsoft.com/en-us/windows/win32/winhttp/winhttp-autoproxy-support).
The static proxy alone may not describe the request.

For [WSL networking](https://learn.microsoft.com/en-us/windows/wsl/networking),
identify the client side, listener address and active networking mode. With
WSL 2 NAT, Windows can normally reach a Linux listener via localhost, but a
Linux client reaching Windows needs the host address and a listener accepting
that address. Mirrored mode supports `127.0.0.1` in both directions. Check
this distinction before widening a bind address or firewall rule.

## Boot recovery

Before firmware or boot changes on a protected volume, confirm the owner can
retrieve the matching [BitLocker recovery material](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/recovery-overview)
from another device. Keep the key out of chat and logs. For a managed device,
confirm the organization's recovery process before proceeding.
