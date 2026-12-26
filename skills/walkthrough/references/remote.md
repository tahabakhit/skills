# Separate the terminal from the browser

Name the machine running commands and the device opening the dashboard.
SSH and remote desktops can expose different users, keychains and browser
sessions. Verify the target identity again after signing in.

The template prints public HTTPS links. SSH or `--remote` suppresses local
browser launch. Use `--remote` explicitly through multiplexers or forwarding
when detection is unreliable. Prefer a provider's device flow when available.
Keep one-time codes and private links in the trusted local UI, not chat,
logs or QR codes. Poll only with a deadline and a clear cancellation path.

Use `--plain` or `NO_COLOR` for unstyled output. Preview with `--plan`
without a terminal. For interaction, reconnect with a terminal rather than
piping answers to confirmations. Never ask the user to paste credentials
into an agent-controlled session.

For public choices, `choose REGION "Region" east west` uses Gum when
available and a numbered Bash menu otherwise. Dismissal cancels. With
`--qr`, `open_url` also renders the public URL locally if qrencode is
installed. No external QR service, installer or private link is needed.
