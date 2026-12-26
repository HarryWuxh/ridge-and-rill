const zh = document.documentElement.lang === "zh-CN";
const feedback = document.querySelector(".feedback");

for (const button of document.querySelectorAll(".cmd button, button[data-copy-target]")) {
  const prompt = button.dataset.copyTarget
    ? document.getElementById(button.dataset.copyTarget)
    : button.previousElementSibling;
  const label = button.querySelector("span");
  const original = label?.textContent ?? button.dataset.text;
  function show(message) {
    if (label) label.textContent = message;
    else button.dataset.text = message;
  }
  const icon = button.querySelector("img");
  let timer;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      show(zh ? "已复制" : "Copied!");
      icon.src = "lucide/icons/check.svg";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(prompt);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      prompt.scrollIntoView({ block: "center" });
      show(zh ? "已选中，请复制" : "Select & copy");
    }
    feedback.textContent = label?.textContent ?? button.dataset.text;
    button.classList.add("done");
    clearTimeout(timer);
    timer = setTimeout(() => {
      icon.src = "lucide/icons/copy.svg";
      show(original);
      button.classList.remove("done");
    }, 2100);
  });
}
