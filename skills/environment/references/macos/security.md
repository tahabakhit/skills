# macOS security and privacy

Capture the exact operation, error, path and responsible app in the affected
account. File permissions, app privacy grants, the app sandbox, system integrity
controls and device management act at different layers. Start at the layer
that denied the original operation.

## File access and privacy

- For a file access failure, use `ls -lde "$path" "$parent"` for ownership,
  mode and ACLs and `ls -ldO "$path" "$parent"` for flags. A directory's
  permissions can block access to a child. Compare an app's error with an
  equivalent check from its actual context. A successful Terminal test only
  establishes Terminal's access.
- For protected files, camera, microphone, Accessibility, Input Monitoring
  or Screen Recording, identify the app responsible for the request. The
  launching app, script interpreter and helper can have different identities.
  Inspect the specific category in System Settings → Privacy & Security.
  When attribution is unclear, correlate the time of the failure with local
  `com.apple.TCC` log events. Apple's PPPC guide gives an `AttributionChain`
  predicate for that investigation. Use the relevant user or management
  approval for the exact app and permission. [Apple privacy policy and attribution guide](https://support.apple.com/guide/deployment/privacy-preferences-policy-control-payload-dep38df53c2a/web)
- If the permission is managed, inspect enrollment with
  `profiles status -type enrollment` and look for the owning policy in
  System Settings. Use `codesign -dr - "$app"` to inspect its designated
  requirement when matching a managed rule. Hand policy changes to the
  management owner. [Apple device-management payloads](https://support.apple.com/guide/deployment/payload-list-for-mac-dep01d95140c/1)

## App launch and system extensions

- Establish provenance and the exact blocked app or installer. For an app,
  `codesign --verify --strict --verbose=2 "$app"` checks the signature.
  On macOS 14 and later, `syspolicy_check distribution "$app"` checks
  distribution requirements and can help explain a Gatekeeper failure.
  On older releases, consult the installed `spctl` manual for app assessment.
  Signature validity, notarization and the launch decision establish different
  facts. A fresh vendor build and the system's normal approval path preserve
  the trust checks. [Apple signature and assessment guidance](https://developer.apple.com/library/archive/technotes/tn2206/) · [Apple trusted execution diagnostics](https://developer.apple.com/forums/thread/706442)
- For a missing driver, network filter or security extension, inspect
  `systemextensionsctl list` and the relevant System Settings pane. Match the
  extension to its host app, vendor, approval state and applicable management
  policy. Use the vendor's update or removal procedure. Verify the original
  operation after any required relaunch or restart.
