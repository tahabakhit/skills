# macOS desktop and login sessions

Reproduce in the affected GUI account. Check whether the same action works in
another app, in another user account where available, or with a single device
connected. Check display settings, login helpers, and privacy permissions in
the session where the app runs.

## Preferences and background items

- Start with the app's settings, System Settings, or its vendor-supported CLI.
  For a known preference domain and key, inspect `defaults read "$domain" "$key"`
  and `defaults read-type "$domain" "$key"`. Record the prior type and whether
  the key existed. A stored preference may be superseded by device management,
  an app container, or the app's runtime defaults. Use the app's normal quit
  and relaunch cycle if the app caches the setting or writes it on exit.
- Find app and background entries in System Settings → General → Login Items
  (the pane name can vary by release). Check the publisher and information
  shown for the entry. A login item, a registered background helper, and a
  runnable launchd job each provide different evidence. For further local
  inspection, `sfltool dumpbtm` shows registration details. Scope or redact
  that output before reporting it. Follow the app or management owner for
  changes. Use [administration](administration.md) for a known launchd label.
  [Apple deployment guide](https://support.apple.com/en-mn/guide/deployment/depdca572563/1/web/1.0)

## Displays, peripherals and audio

- In Displays and System Information, distinguish a display that the Mac
  cannot see from one seen at the wrong mode. Use
  `system_profiler SPDisplaysDataType` for the detected mode when helpful.
  Check cable, adapter, dock, port, model display limits and refresh rate
  together. Compare a direct connection before changing settings. Check
  accessory approval when the Mac shows a prompt. [Apple display troubleshooting](https://support.apple.com/en-us/102501)
- Check whether the device appears in System Information before changing
  app settings. If it is present, narrow to the app's device selection and the
  applicable privacy permission. Use [security and privacy](security.md) for
  input monitoring, accessibility, camera, microphone, or screen recording.
- For audio, compare the app's input and output with System Settings → Sound.
  Use Audio MIDI Setup to check the selected device, stream format, channel
  layout, or aggregate device clock. Establish whether the issue occurs in
  one app before resetting any audio service. [Audio MIDI Setup](https://support.apple.com/en-asia/guide/audio-midi-setup/ams1010/3.6/mac/27)

## Sleep and wake

Distinguish display sleep, system sleep, skipped sleep, and an unexpected wake.
Inspect `pmset -g assertions` during a missed sleep and correlate `pmset -g log`
locally with the incident time. Look for the responsible process, a connected
device, or network wake settings. Check Battery, Energy, and Lock Screen in
the appropriate power state. For an authorized change, repeat the same
lid, power and peripheral conditions before attributing a fix. [Apple sleep troubleshooting](https://support.apple.com/en-ie/guide/mac-help/mchlp2995/27/mac)
