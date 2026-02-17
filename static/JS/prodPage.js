document.addEventListener("DOMContentLoaded", () => {
    addToCart();
})

function addToCart() {
    const cart = document.getElementById("btn");

    cart.addEventListener("click", () => {
        console.log("ddd")
    });
}