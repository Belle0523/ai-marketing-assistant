async function generateText() {
  console.log("有按到按鈕");
  const productName = document.getElementById("productName").value;
  const features = document.getElementById("features").value;
  const style = document.getElementById("style").value;

  try {
    const response = await fetch("http://127.0.0.1:5000/generate", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        productName,
        features,
        style
      })
    });

    console.log("API已送出");

    const data = await response.json();

    document.getElementById("result").innerHTML = `
      <p>${data.result}</p>
    `;

  } catch (error) {
    console.error("錯誤:", error);
  }
}
function copyText() {
  const text = document.getElementById("result").innerText;

  navigator.clipboard.writeText(text)
    .then(() => {
      alert("已複製到剪貼簿！");
    })
    .catch(err => {
      console.error("複製失敗:", err);
    });
}