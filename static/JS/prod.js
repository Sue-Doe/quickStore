function buildLandingPage() {
    const prodXHR = new XMLHttpRequest();
    prodXHR.open("GET", "/product/");

    prodXHR.onload = function () {
        if (prodXHR.status === 200) {
            productPage(JSON.parse(prodXHR.responseText));
        }
    };
    prodXHR.send();

    const cartButton = document.getElementById("cart")
    cartButton.addEventListener(("click"), () => {
        window.location.href = "/cart"
    });

    const loginButton = document.getElementById("loginBtn")

    loginButton.addEventListener(("click"), () => {
        window.location.href = "/login"
    });

}

function productPage(productList) {
    const container = document.getElementById("products");
    container.innerHTML = "";

    const card = document.createElement("div");

    card.className = "product_row";

    for (const prod of productList) {
        const item = document.createElement("div");
        item.className = "product_column";
        item.id = prod.product_id;

        item.innerHTML = `
        <img src =" ${prod.product_path}" />
        <h1 class = "product_name">${prod.product_name}</h1>
        <h2>$${prod.product_price}</h2>
        `;
        item.addEventListener("click", () => {
            window.location.href = `/product/id=${prod.product_id}`;
        });
        card.appendChild(item);
    }
    container.appendChild(card);
}
buildLandingPage();
