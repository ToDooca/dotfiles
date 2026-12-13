# Dotfiles

Qtile + zsh + Alacritty dotfiles for one Arch desktop and one laptop, both on `master`.
The live `~/.config` entries are symlinks into this repo, so edits apply immediately and branch
checkouts change the running desktop.

## Git: never commit or push without permission

- Never run `git commit` or `git push` (or anything that rewrites or publishes history: amend, rebase,
  reset, force-push, branch or tag deletion) unless the user explicitly asks for it in the current request.
- Permission for one commit or push does not carry over to later changes; each one needs a new go-ahead.
- Otherwise leave changes uncommitted and tell the user what changed, so they can commit and push
  themselves or ask you to.

## Keep context.md current

- Update `.claude/context.md` in the same edit as any change a future session needs to know about: new
  features or keys, user preferences, things tried and rejected or declined, and each machine's status.
  Don't leave it for the end of the session; the user often closes the terminal mid-session.
- This covers editing the file only. Committing and pushing it still follows the git rule above.

Full history, decisions and open items: @.claude/context.md
