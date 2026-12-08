function calc() {
  const x = document.querySelector("#x").value;
  const y = document.querySelector("#y").value;
  const sum = x + y;
  document.querySelector("#sum").value = sum;
}

document.querySelector("#calcForm").addEventListener("input", calc);
