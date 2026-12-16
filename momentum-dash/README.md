# Momentum Dash replica

![Screenshot of the new-tab page](screenshot.jpg)

## Purpose

A Chrome extension that replaces the new-tab page with a calm personal dashboard, inspired by the Momentum Dash extension. Every new tab shows:

- a photo of a mountain lake (Almsee, Austria) in the background,
- the current time and date,
- a greeting with your name ("Good morning / afternoon / evening"),
- **today's main focus**, which you can tick off when it is done,
- **intentions for today**, short notes on how you want to spend the day (e.g. "be patient"),
- a **task tracker** (bottom right) to add, tick off and delete tasks,
- a **notes scratchpad** (bottom right) for quick thoughts,
- **quick links** (top left) to your favourite websites,
- a **focus timer** (top right) with 25-minute focus and 5-minute break sessions (Pomodoro technique),
- a search bar (Google) and a quote of the day.

The design is kept clean and simple on purpose: one centred column, with small widgets in the corners and panels that only open when you need them.

## Data collection

Not applicable: the extension does not collect data from external sources. Everything shown is either typed in by the user or part of the extension itself:

- the time and date come from the computer's clock,
- the quotes are a short fixed list in `app.js` (one per day),
- the background photo (`background.jpg`) was downloaded once from Wikimedia Commons and is stored in this folder, so no internet connection is needed to show it (see the credit below).

The search bar only sends your search to Google when you press Enter, like a normal Google search.

## Data persistence

- **What:** your name, today's focus (and whether it is done), today's intentions, your task list, your notes, your quick links, the state of the focus timer and which side panel is open.
- **Where:** in the browser's `localStorage` of the extension, on your own computer. Nothing is sent to a server.
- **Why:** the data must still be there when you open a new tab or restart Chrome. `localStorage` is built into the browser and needs no extra permission or setup.
- Focus and intentions are stored together with today's date. On a new day they start empty again, while tasks, notes and links are kept until you delete them.
- The timer saves the time at which the session ends, not a counter. This way it keeps running correctly when you close the tab or open a new one.
- If several new tabs are open, they stay in sync: when one tab changes the data, the others update automatically (browser `storage` event).

## User interaction

1. Open a new tab. The first time, type your name and press Enter. Click your name later to change it.
2. Type your **main focus for today** and press Enter. Tick the checkbox when it is done, or click **clear** to set a new one.
3. Under **Intentions for today**, type an intention and press Enter. Click **×** to remove it.
4. Click **Tasks** (bottom right) to open the task tracker. Type a task and press Enter, tick it off when done, **×** deletes it and **Clear completed** removes all finished tasks. The number on the button shows the open tasks.
5. Click **Notes** (bottom right) to open the scratchpad. Everything you type is saved automatically. Only one of Notes and Tasks is open at a time.
6. Click **Links** (top left), enter a name and an address (e.g. `github.com`) and click **Add link**. Click a link to open it, **×** removes it. Only normal web addresses (http/https) are accepted.
7. Use the **focus timer** (top right): **Start** / **Pause**, **Reset**, and **Break** / **Focus** to switch the mode. While it runs, the remaining time is also shown in the tab title. When a session ends, a short tone plays and the timer switches to the other mode.
8. Use the search bar at the top to search Google.

## Setup

No dependencies, build step or configuration needed. It is plain HTML, CSS and JavaScript.

1. Open Chrome and go to `chrome://extensions`.
2. Switch on **Developer mode** (top right).
3. Click **Load unpacked** and select the `momentum-dash` folder.
4. Open a new tab.

To try it without installing, you can also open `index.html` directly in a browser (data is then saved for that page only).

To use another photo as background, replace `background.jpg` (and update the credit line in `index.html` and this README).

## Learning

In this project I learned how to build a Chrome extension which I have never done before. It was interesting to think about which tools and features might be helpful for me and how I can use my browser, which I use on a daily basis, in a more organised and effective way. The development and implementation of the extension were simple to follow. Some challenges that I faced were finding a background photo that's legal to publish (licences, credit line), the browser using an old cached app.js after changes (reloading the extension), and keeping the timer correct across tabs by saving the end time instead of a counter.

## Limitations and assistance

- Data is stored only in this browser on this computer. It is not synced between devices and is lost if the browser data is cleared.
- No weather, calendar or email widgets: they would need location access or a login to Google, which goes beyond this simple version.
- The quotes are a small fixed list and the background is always the same photo.
- The timer lengths (25 / 5 minutes) are fixed in `app.js` and cannot be changed on the page. The end-of-session tone only plays if a new-tab page is open at that moment.
- Tested in Chrome as an unpacked extension (Developer mode). It was not tested in other browsers.
- **Background photo:** "[Almsee Nordbucht](https://commons.wikimedia.org/wiki/File:Almsee_Nordbucht-4224.jpg)" by Isiwal, Wikimedia Commons, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: resized to 1920 × 1280 px (Wikimedia's own resized version). The resized photo in this repository is shared under the same licence. A credit line is also shown at the bottom left of the page.
- **Assistance:** the code and this README were written with help from Claude Code (Anthropic's AI coding assistant).
