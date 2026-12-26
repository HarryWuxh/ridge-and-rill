const feedback = document.querySelector(".feedback");
for (const prompt of document.querySelectorAll(".prompt")) {
  const copy = document.createElement("button");
  const label = "Copy prompt · 复制指令";
  copy.type = "button";
  copy.title = label;
  copy.setAttribute("aria-label", label);
  const code = prompt.querySelector("code");
  let timer;
  copy.addEventListener("click", async () => {
    clearTimeout(timer);
    try {
      await navigator.clipboard.writeText(code.textContent);
      copy.classList.add("copied");
      feedback.textContent = "Copied · 已复制";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      feedback.textContent = "Text selected. Copy manually · 已选中，请手动复制";
    }
    timer = setTimeout(() => {
      copy.classList.remove("copied");
      feedback.textContent = "";
    }, 2200);
  });
  prompt.append(copy);
}
