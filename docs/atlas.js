const tabs = document.querySelector(".atlas-tabs");
const buttons = [...tabs.querySelectorAll("button")];
const panels = buttons.map((button) => document.getElementById(button.getAttribute("aria-controls")));

function showView(index) {
  buttons.forEach((button, i) => {
    button.setAttribute("aria-selected", i === index);
    button.tabIndex = i === index ? 0 : -1;
    panels[i].hidden = i !== index;
  });
}

buttons.forEach((button, index) => {
  const panel = panels[index];
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", button.id);
  panel.tabIndex = 0;
  button.addEventListener("click", () => showView(index));
  button.addEventListener("keydown", (e) => {
    const positions = {
      ArrowLeft: (index + buttons.length - 1) % buttons.length,
      ArrowRight: (index + 1) % buttons.length,
      Home: 0,
      End: buttons.length - 1,
    };
    const next = positions[e.key];
    if (next === undefined) return;
    e.preventDefault();
    showView(next);
    buttons[next].focus();
  });
});
showView(0);
tabs.hidden = false;

// With scripting off, both frames remain visible one above the other.
const slider = document.querySelector(".revision input");
const [before, after] = slider.parentElement.querySelectorAll("span");
function compare() {
  const split = slider.valueAsNumber;
  slider.parentElement.style.setProperty("--split", split + "%");
  before.hidden = split < 25;
  after.hidden = split > 75;
}
slider.parentElement.classList.add("is-live");
compare();
slider.addEventListener("input", compare);
slider.hidden = false;
