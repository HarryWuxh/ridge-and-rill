const zh = document.documentElement.lang === "zh-CN";
const feedback = document.querySelector(".feedback");

for (const button of document.querySelectorAll(".cmd button")) {
  const prompt = button.previousElementSibling;
  const original = button.dataset.text;
  const icon = button.querySelector("img");
  let timer;
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(prompt.textContent);
      button.dataset.text = zh ? "已复制" : "Copied";
      icon.src = "lucide/icons/check.svg";
    } catch {
      const range = document.createRange();
      range.selectNodeContents(prompt);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      button.dataset.text = zh ? "已选中，请手动复制" : "Selected. Copy manually.";
    }
    feedback.textContent = button.dataset.text;
    button.classList.add("done");
    clearTimeout(timer);
    timer = setTimeout(() => {
      icon.src = "lucide/icons/copy.svg";
      button.dataset.text = original;
      button.classList.remove("done");
    }, 2100);
  });
}
