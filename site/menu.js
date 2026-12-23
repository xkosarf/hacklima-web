// Po výbere odkazu zatvorí mobilné menu. Otváranie a zatváranie inak rieši prehliadač (popover).
const menu = document.getElementById("menu");
menu.addEventListener("click", (e) => {
  if (e.target.closest("a") && menu.matches(":popover-open")) menu.hidePopover();
});
