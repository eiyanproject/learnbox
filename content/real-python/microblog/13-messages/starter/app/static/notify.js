// Keeps the number of unread messages in the menu up to date.
// base.html loads this file for people who are logged in.
const badge = document.getElementById("unread");

async function update() {
  try {
    const response = await fetch(badge.dataset.url);
    if (!response.ok) return;
    const { unread } = await response.json();
    badge.textContent = unread || "";
  } catch {
    // The app is not answering. The next round tries again.
  }
}

if (badge) setInterval(update, 10_000);
