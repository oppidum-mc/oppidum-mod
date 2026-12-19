# Discord bot: Privacy Policy

*Last updated: December 19, 2026*

This policy explains what the Oppidum bot on Discord (the "bot") stores, and why. It covers the bot only, not the
Oppidum mod, which sends nothing to the bot. For the mod, see the
[Privacy section of its README](https://github.com/oppidum-mc/oppidum-mod#privacy).

## What the bot is for

The bot keeps the posts of the server's `#bug-report` and `#suggestions` forums in step with the issues of the mod's
public tracker on GitHub. It also shows pages of this wiki with the `/wiki` command.

## What it stores

To know which post goes with which issue, the bot keeps a small database with:

- the IDs of the server, and of the forum posts and messages it handles;
- the numbers of the matching GitHub issues and comments;
- a fingerprint of each message sent to GitHub, to notice when it is edited or deleted, but not the message itself;
- the text that a moderator writes when sending a post or a message to GitHub (a title, a summary), which is published
  on GitHub anyway.

The bot does not store who wrote a message, nor what they wrote: no user names, no user IDs, no profile data, no
message text. It does not record who uses its commands. Nothing is sold or shared, and there are no analytics, no tracking
and no advertising.

## What it sends to GitHub

- Nothing is sent on its own: only a moderator can send a post or a message to GitHub.
- The bot never writes who sent a message. It also removes what could name or reach a member: mentions, names typed
  after `@`, links to Discord profiles and files, and user names in the folder paths of pasted logs. A name written in
  plain words cannot be told apart from the rest of the text, and stays.
- GitHub is public: anyone can read the issue. It links to the message on Discord, where the members of the server can
  see its author.
- When you edit a message that was sent, its copy on GitHub is updated, but GitHub keeps the earlier version in the
  comment's history. When you delete the message, its copy on GitHub is deleted too.

## What it posts on Discord

An issue opened on GitHub gets a post in the matching forum. The bot does not copy who opened the issue, and masks
GitHub user names in the text it copies.

## Why

Only to keep the Discord posts and the GitHub issues in sync, and never post the same issue twice after a restart.

Discord and GitHub handle your data under their own privacy policies.

## Deletion

To have something removed, such as a message sent to GitHub, ask the moderators on the
[Oppidum Discord server](https://discord.gg/d3N2bKPhEV). Deleting your message on Discord also deletes its copy on
GitHub.

## Changes

This policy may change. The date at the top of this page shows its last update.
