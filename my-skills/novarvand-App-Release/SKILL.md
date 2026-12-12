---
name: novarvand-App-Release
description: "نوآروند، اپلیکیشن، انتشار: آماده‌سازی و انتشار در گوگل‌پلی، اپ‌استور، مایکروسافت‌استور و کافه‌بازار یا مایکت؛ امضا، نسخه، حریم خصوصی، عکس‌های فروشگاه، قوانین و به‌روزرسانی. Release half of the Novarvand app line: checks policy on the current store pages, builds the signed file, prepares the listing, and lets the owner press publish. Triggers: انتشار اپ، گذاشتن در گوگل پلی، اپ استور، کافه بازار، امضای اپ، رد شدن اپ، عکس فروشگاه؛ publish app, Google Play, App Store, store listing, app rejected, signing, release. Not for building the app (novarvand-App-Capacitor, novarvand-App-Native)."
---

# Novarvand - App - Release

The owner opens accounts, pays fees, signs in, accepts agreements and presses the final button. This skill prepares everything else.

## Show first (Persian, one line)
«نوآروند، اپ: ۱ ساخت `novarvand-App-Capacitor` یا `novarvand-App-Native` ← ۲ انتشار (الان)»

## Step 1 - Which stores, and are they open to the owner?
Ask: countries, free or paid, accounts already open, children or health or money content. Fees, target version, testing rules and country limits change often: read the store's **current official page** and give the link and date; never from memory. If an account cannot be opened or paid from the owner's country, say so early and offer the legal choices (a local store, PWA, direct file); do not suggest false details or a borrowed account.

## Step 2 - Policy check before the build

| Job | Skill |
|---|---|
| Google Play policies | `play-policy-insights` |
| Capacitor build and upload | `capacitor-app-store` |
| Expo build and upload | `eas-app-stores` |
| Screenshots | `app-store-screenshots` |
| Title, words, description | `aso` |
| Android edge-to-edge screen | `edge-to-edge` |

Usual reasons to be refused: only a wrapped site, crash at first open, no test account for reviewers, no account deletion, privacy answers that do not match the app and its libraries, permission without a use, payment for digital goods outside the allowed way, empty or copied pictures. List the app's libraries and what data each one collects, and fill privacy forms from that list.

## Step 3 - Build
1. Version name for people, build number always higher.
2. Release build, debug off, test addresses removed, no secret in the package.
3. Signing key: the owner creates and keeps it, with two backups outside the project. Never in git, never in chat. Losing it can stop updates.
4. Install the **release file** on a clean phone and walk the main path again: shrinking breaks things that worked in debug.

## Step 4 - Listing (`release/`)
Name, short and long text in Persian and English, icon, pictures from the real app in the sizes asked **now**, category, age rating answers, privacy policy address, support contact, what is new, note for the reviewer. Local stores need their own pictures and Persian text.

## Step 5 - Go out in steps
Internal test → small group → part of the users → everyone. Before each step show what will be sent and where, and ask. Watch crashes and reviews for the first 48 hours. An app cannot be taken back from a phone, so prepare the next build before the full release, and keep the server able to serve the old version.

Refused: quote the rule number, fix the cause, answer politely with facts. Report: files, version, what was checked, what waits for the owner.
