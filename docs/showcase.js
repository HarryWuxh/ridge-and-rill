// Keep all camera pairs visible when scripts are unavailable.
const views = document.querySelector(".looks");
function selectView(button) {
  for (const item of views.children) {
    const selected = item === button;
    document.getElementById(item.getAttribute("aria-controls")).hidden = !selected;
    item.setAttribute("aria-pressed", String(selected));
  }
}
for (const button of views.children) {
  button.addEventListener("click", () => selectView(button));
}
selectView(views.firstElementChild);
views.hidden = false;

const zh = document.documentElement.lang === "zh-CN";
// Fixed exercise: three eight-block openings and four shared one-block piers.
const controls = document.querySelector(".controls fieldset");
const elevation = document.getElementById("elevation");
const show = (id, text) => {
  document.getElementById(id).textContent = text;
};

function drawBays() {
  const length = Number(controls.querySelector(":checked").value);
  const spare = length - 28;
  const margin = Math.floor(spare / 2);
  const conflict = spare % 2 !== 0;
  const piers = [0, 9, 18, 27].map((x) => x + margin);
  const cells = document.createDocumentFragment();
  // Draw the front face only. The three stepped shoulders mirror across the bay.
  for (let row = 0; row < 9; row++) {
    for (let x = 0; x < length; x++) {
      const tile = document.createElement("span");
      const nearest = Math.min(...piers.map((pier) => Math.abs(pier - x)));
      if (x < margin || x >= margin + 28) {
        tile.className = conflict ? "unpaired" : "margin";
      } else if (!nearest) {
        tile.className = "pier";
        if (row === 8) tile.textContent = x;
      } else if (row + nearest <= 4) {
        tile.className = row + nearest === 4 ? "soffit" : "stone";
      }
      cells.append(tile);
    }
  }
  elevation.style.setProperty("--columns", length);
  elevation.replaceChildren(cells);
  show("measure", length + (zh ? " 格" : " blocks"));
  show("sum", "4 + 3 × 8" + (spare ? " + " + spare : "") + " = " + length);
  if (conflict) {
    show("verdict", zh ? "无法对称" : "No equal fit");
    show(
      "result",
      zh
        ? "红色一列无法平分。改用 28 或 30 格；若接受净宽降到七格，两端就能各留两格。"
        : "The red column has no partner. Use 28 or 30, or accept seven-wide openings with two spare blocks at each end.",
    );
  } else {
    show("verdict", zh ? "三跨等宽" : "Equal spans");
    show(
      "result",
      zh
        ? "从零起算，柱位在 " +
            piers.join("、") +
            "。三跨各空八格，" +
            (margin ? "两端各留一格。" : "端部没有余量。")
        : "Pier positions from zero: " +
            piers.join(", ") +
            ". " +
            (margin ? "Reserve one block at each end." : "Eight clear blocks between each pair."),
    );
  }
}

controls.hidden = false;
controls.addEventListener("change", drawBays);
drawBays();
