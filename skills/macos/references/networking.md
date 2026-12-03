# macOS networking

Start with the destination and affected app. Determine whether the failure is
at the interface, route, DNS resolver, proxy, TLS, or application layer. Compare
the same destination on the affected network and VPN state. Capture the service
order, route and active policy before proposing a change.

## Interfaces, routes and ports

- Use `networksetup -listnetworkserviceorder` to map service names to devices.
  `ifconfig "$interface"` shows interface state. For a known destination IP,
  `route -n get "$address"` shows the selected route. A working default route
  alone cannot establish the route to a VPN-only destination.
- For a local service, use `lsof -nP -iTCP:"$port" -sTCP:LISTEN` and check
  whether it listens on loopback, one address or all interfaces. Visibility
  may depend on the observing account. Test with the client's hostname, port
  and protocol. For TLS, compare the app's trust store and proxy settings
  before proposing a certificate or trust change.
- For intermittent Wi-Fi, observe the incident at the affected location and
  compare with Ethernet or another access point if available. Wireless
  Diagnostics inspects Wi-Fi and produces a local archive. Keep the archive
  local unless a specific transfer is authorized. [Apple Wireless Diagnostics](https://support.apple.com/en-ie/guide/mac-help/mchlf4de377f/27/mac/27)

## DNS, proxies and VPNs

- Inspect `scutil --dns` for effective resolvers, search domains and scoped
  configuration. `dscacheutil -q host -a name "$host"` tests the system host
  lookup and can return cached results. Use `dig` for a DNS query to a
  particular server. An app may use its own DNS, DoH or cache. Compare the
  app's result and, for split DNS, check hosts inside and outside the VPN's
  domain. [Apple DNS settings](https://support.apple.com/guide/mac-help/change-dns-settings-on-mac-mh14127/mac)
- Inspect `scutil --proxy` and the affected app's settings. System proxy
  settings can include an automatic configuration file and exceptions. Check
  whether the VPN or a managed profile supplies the routes, resolver, filter,
  or proxy before editing the physical network service. [Apple proxy settings](https://support.apple.com/en-ie/guide/mac-help/mchlp2591/27/mac/27)

For an authorized change, save the previous settings from the affected service
and verify remote access or local recovery before changing the active route,
VPN or firewall. Repeat the original app request and verify any relevant
internal and external names after the network reconnects.
