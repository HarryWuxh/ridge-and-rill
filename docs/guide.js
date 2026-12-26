const feedback = document.querySelector(".feedback");
let feedbackTimer;
let previousCopy;
for (const prompt of document.querySelectorAll(".prompt")) {
  const copy = document.createElement("button");
  const label = document.documentElement.lang === "zh-CN" ? "复制指令" : "Copy prompt";
  copy.type = "button";
  copy.title = label;
  copy.setAttribute("aria-label", label);
  const code = prompt.querySelector("code");
  copy.addEventListener("click", async () => {
    clearTimeout(feedbackTimer);
    previousCopy?.classList.remove("copied");
    previousCopy = copy;
    try {
      await navigator.clipboard.writeText(code.textContent);
      copy.classList.add("copied");
      feedback.textContent = document.documentElement.lang === "zh-CN" ? "已复制" : "Copied";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(code);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      feedback.textContent = document.documentElement.lang === "zh-CN" ? "文字已选中，请手动复制" : "Text selected. Copy manually.";
    }
    feedbackTimer = setTimeout(() => {
      copy.classList.remove("copied");
      feedback.textContent = "";
    }, 2200);
  });
  prompt.append(copy);
}
